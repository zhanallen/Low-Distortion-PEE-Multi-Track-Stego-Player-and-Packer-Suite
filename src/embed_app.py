import os
import sys
from PySide6.QtWidgets import (
    QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
    QPushButton, QLineEdit, QLabel, QListWidgetItem, QProgressBar,
    QFileDialog, QMessageBox, QFrame, QSizePolicy, QAbstractItemView
)
from PySide6.QtCore import Qt, QThread, Signal, QTimer, QSize, QEvent
from PySide6.QtGui import QFont, QKeySequence, QShortcut

# Import unified Stego Facade core
from stego_facade import encode_video_multi, estimate_capacity, get_payload_size

# The packer ships with our Coltuc 2x2 low-distortion PEE only (2D HS selector removed from the UI)
STEGO_METHOD = "coltuc_pee"

# Warm Retro Pixel Tactile UI shared with StegoPlayer (0px sharp corners, pixel fonts, integrated chrome)
from player_ui_theme import (
    RETRO_PIXEL,
    enable_windows_integrated_chrome,
    handle_windows_native_event,
    load_display_font,
    load_pixel_font,
)
from player_ui_icons import get_icon
from packer_ui import (
    ROLE_TRACK_SIZE,
    CapacityMeter,
    CarrierDropZone,
    PayloadTrackDelegate,
    StreamToggleCard,
    TrackListWidget,
    build_packer_stylesheet,
    format_mb,
)

VIDEO_EXTS = (".mp4", ".webm", ".avi", ".mkv")
AUDIO_EXTS = (".mp3", ".m4a", ".webm")


def _set_dynamic_prop(widget, name: str, value) -> None:
    """Update a Qt dynamic property and re-polish only when the value changes."""
    if widget.property(name) != value:
        widget.setProperty(name, value)
        widget.style().unpolish(widget)
        widget.style().polish(widget)


class _RetroCloseButton(QPushButton):
    """Square cream close button that flips its X icon to cream on crimson hover."""

    def __init__(self, parent=None):
        super().__init__(parent)
        self.setObjectName("WinCloseBtn")
        self.setIcon(get_icon("win_close", 13, RETRO_PIXEL["ink"]))
        self.setIconSize(QSize(13, 13))
        self.setFocusPolicy(Qt.FocusPolicy.NoFocus)
        self.setToolTip("關閉")

    def enterEvent(self, event):
        self.setIcon(get_icon("win_close", 13, RETRO_PIXEL["on_dark"]))
        super().enterEvent(event)

    def leaveEvent(self, event):
        self.setIcon(get_icon("win_close", 13, RETRO_PIXEL["ink"]))
        super().leaveEvent(event)


class EmbeddingThread(QThread):
    progress_signal = Signal(int, int) # current_frame, total_frames
    finished_signal = Signal()
    error_signal = Signal(str)

    def __init__(self, video_path, audio_paths, output_path, method="coltuc_pee", chunked=True, initial_sec=6.0):
        super().__init__()
        self.video_path = video_path
        self.audio_paths = audio_paths
        self.output_path = output_path
        self.method = method
        self.chunked = chunked
        self.initial_sec = initial_sec

    def run(self):
        try:
            def progress_cb(current_frame, total_frames, current_bits, total_bits):
                self.progress_signal.emit(current_frame, total_frames)

            encode_video_multi(
                self.video_path,
                self.audio_paths,
                self.output_path,
                method=self.method,
                chunked=self.chunked,
                initial_sec=self.initial_sec,
                progress_callback=progress_cb
            )
            self.finished_signal.emit()
        except Exception as e:
            self.error_signal.emit(str(e))


class StegoEmbedApp(QMainWindow):
    def __init__(self):
        super().__init__()
        self.pixel_font_family = load_pixel_font()
        self.display_font_family = load_display_font()
        self.setWindowTitle("LDPEE_STEGO_PACKER.EXE")
        self.resize(1000, 640)
        self.setMinimumSize(820, 540)
        self.setAcceptDrops(True)

        self.video_path = ""
        self.audio_paths = []
        self.output_path = ""
        self.estimated_capacity = 0
        self.total_payload_size = 0
        self.selected_method = STEGO_METHOD
        self.is_packaging = False
        self._titlebar_styled = False

        self.init_ui()
        self.apply_stylesheet()
        self._set_badge("就緒", "ready")
        QShortcut(QKeySequence("Ctrl+O"), self).activated.connect(self.browse_video)

    # ── UI Construction ────────────────────────────────────────────────────

    def init_ui(self):
        self.root_container = QWidget()
        self.root_container.setObjectName("RootContainer")
        root = QVBoxLayout(self.root_container)
        root.setContentsMargins(0, 0, 0, 0)
        root.setSpacing(0)

        self._build_title_bar()
        root.addWidget(self.title_bar)

        page = QFrame()
        page.setObjectName("PackerPage")
        page_layout = QVBoxLayout(page)
        page_layout.setContentsMargins(24, 20, 24, 20)
        page_layout.setSpacing(0)

        body = QHBoxLayout()
        body.setContentsMargins(0, 0, 0, 0)
        body.setSpacing(24)
        body.addLayout(self._build_left_column(), stretch=5)
        body.addLayout(self._build_right_column(), stretch=6)
        page_layout.addLayout(body, stretch=1)

        root.addWidget(page, stretch=1)
        root.addWidget(self._build_dock())
        self.setCentralWidget(self.root_container)

    def _build_title_bar(self):
        self.title_bar = QFrame()
        self.title_bar.setObjectName("TitleBar")
        self.title_bar.setFixedHeight(40)

        tb = QHBoxLayout(self.title_bar)
        tb.setContentsMargins(14, 0, 8, 0)
        tb.setSpacing(10)

        lbl_app = QLabel("LDPEE_STEGO_PACKER.EXE")
        lbl_app.setObjectName("TitleAppName")
        tb.addWidget(lbl_app, alignment=Qt.AlignmentFlag.AlignVCenter)

        self.lbl_badge = QLabel()
        self.lbl_badge.setObjectName("StatusBadge")
        self.lbl_badge.setFixedHeight(22)
        self.lbl_badge.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.lbl_badge.setSizePolicy(QSizePolicy.Policy.Maximum, QSizePolicy.Policy.Fixed)
        tb.addWidget(self.lbl_badge, alignment=Qt.AlignmentFlag.AlignVCenter)

        tb.addStretch(1)

        cap_box = QHBoxLayout()
        cap_box.setContentsMargins(2, 0, 0, 0)
        cap_box.setSpacing(6)

        self.btn_win_min = QPushButton()
        self.btn_win_min.setObjectName("WinMinBtn")
        self.btn_win_min.setIcon(get_icon("win_minimize", 13, RETRO_PIXEL["ink"]))
        self.btn_win_min.setIconSize(QSize(13, 13))
        self.btn_win_min.setFocusPolicy(Qt.FocusPolicy.NoFocus)
        self.btn_win_min.setToolTip("最小化")
        self.btn_win_min.clicked.connect(self.showMinimized)
        cap_box.addWidget(self.btn_win_min)

        self.btn_win_max = QPushButton()
        self.btn_win_max.setObjectName("WinMaxBtn")
        self.btn_win_max.setIcon(get_icon("win_maximize", 13, RETRO_PIXEL["ink"]))
        self.btn_win_max.setIconSize(QSize(13, 13))
        self.btn_win_max.setFocusPolicy(Qt.FocusPolicy.NoFocus)
        self.btn_win_max.setToolTip("最大化")
        self.btn_win_max.clicked.connect(self.toggle_maximize)
        cap_box.addWidget(self.btn_win_max)

        self.btn_win_close = _RetroCloseButton()
        self.btn_win_close.clicked.connect(self.close)
        cap_box.addWidget(self.btn_win_close)

        tb.addLayout(cap_box)
        self._caption_buttons = (self.btn_win_min, self.btn_win_max, self.btn_win_close)

    def _section_header(self, title: str, trailing: QWidget | None = None):
        row = QHBoxLayout()
        row.setContentsMargins(0, 0, 0, 0)
        row.setSpacing(8)
        lbl_title = QLabel(title)
        lbl_title.setObjectName("SectionTitle")
        row.addWidget(lbl_title, alignment=Qt.AlignmentFlag.AlignVCenter)
        row.addStretch(1)
        if trailing is not None:
            row.addWidget(trailing, alignment=Qt.AlignmentFlag.AlignVCenter)
        return row

    def _tool_button(self, text: str, icon: str, primary: bool = False) -> QPushButton:
        btn = QPushButton(f" {text}")
        btn.setObjectName("ToolBtnPrimary" if primary else "ToolBtn")
        btn.setIcon(get_icon(icon, 14, RETRO_PIXEL["ink"]))
        btn.setIconSize(QSize(14, 14))
        btn.setCursor(Qt.CursorShape.PointingHandCursor)
        btn.setFocusPolicy(Qt.FocusPolicy.NoFocus)
        return btn

    def _build_left_column(self):
        col = QVBoxLayout()
        col.setContentsMargins(0, 0, 0, 0)
        col.setSpacing(8)

        # Carrier video
        col.addLayout(self._section_header("載體影片"))
        self.drop_zone = CarrierDropZone(self.pixel_font_family, self.display_font_family)
        self.drop_zone.setToolTip("點擊選擇載體影片 (Ctrl+O)，或直接拖曳影片到這裡")
        self.drop_zone.clicked.connect(self.browse_video)
        col.addWidget(self.drop_zone, stretch=1)

        # Hidden path field kept for state/test compatibility; the drop zone shows the filename.
        self.video_edit = QLineEdit()
        self.video_edit.setReadOnly(True)
        self.video_edit.hide()

        col.addSpacing(12)

        # Output
        col.addLayout(self._section_header("輸出位置"))
        out_row = QHBoxLayout()
        out_row.setContentsMargins(0, 0, 0, 0)
        out_row.setSpacing(8)
        self.output_edit = QLineEdit()
        self.output_edit.setObjectName("PathField")
        self.output_edit.setPlaceholderText("選擇載體後自動產生 *_stego.mp4")
        self.output_edit.setReadOnly(True)
        out_row.addWidget(self.output_edit, stretch=1)
        self.btn_browse_output = self._tool_button("另存新檔", "save")
        self.btn_browse_output.clicked.connect(self.browse_output)
        out_row.addWidget(self.btn_browse_output)
        col.addLayout(out_row)
        return col

    def _build_right_column(self):
        col = QVBoxLayout()
        col.setContentsMargins(0, 0, 0, 0)
        col.setSpacing(8)

        # Audio tracks
        self.lbl_track_count = QLabel("0 TRACKS")
        self.lbl_track_count.setObjectName("TrackCountCaption")
        col.addLayout(self._section_header("隱藏音軌", self.lbl_track_count))

        self.audio_list = TrackListWidget(self.pixel_font_family, self.display_font_family)
        self.audio_list.setObjectName("AudioList")
        self.audio_list.setItemDelegate(PayloadTrackDelegate(self.pixel_font_family, self.display_font_family, self.audio_list))
        self.audio_list.setSelectionMode(QAbstractItemView.SelectionMode.ExtendedSelection)
        self.audio_list.setMouseTracking(True)
        self.audio_list.setVerticalScrollMode(QAbstractItemView.ScrollMode.ScrollPerPixel)
        self.audio_list.setFocusPolicy(Qt.FocusPolicy.NoFocus)
        self.audio_list.itemSelectionChanged.connect(self._update_track_buttons)
        col.addWidget(self.audio_list, stretch=1)

        btn_row = QHBoxLayout()
        btn_row.setContentsMargins(0, 2, 0, 0)
        btn_row.setSpacing(8)
        self.btn_add_audio = self._tool_button("加入音軌", "plus", primary=True)
        self.btn_add_audio.clicked.connect(self.add_audio_tracks)
        btn_row.addWidget(self.btn_add_audio)
        self.btn_remove_audio = self._tool_button("移除", "minus")
        self.btn_remove_audio.setToolTip("移除選取的音軌")
        self.btn_remove_audio.clicked.connect(self.remove_selected_tracks)
        btn_row.addWidget(self.btn_remove_audio)
        self.btn_clear_audio = self._tool_button("清空", "trash")
        self.btn_clear_audio.clicked.connect(self.clear_audio_tracks)
        btn_row.addWidget(self.btn_clear_audio)
        btn_row.addStretch(1)
        col.addLayout(btn_row)

        col.addSpacing(12)

        # Payload vs capacity
        self.lbl_payload_info = QLabel()
        self.lbl_payload_info.setObjectName("PayloadInfoLabel")
        col.addLayout(self._section_header("容量", self.lbl_payload_info))

        self.capacity_meter = CapacityMeter()
        col.addWidget(self.capacity_meter)

        col.addSpacing(12)

        self.chk_chunked = StreamToggleCard(
            "音訊串流切片封裝",
            "播放器 3 秒內緩衝開播，背景解碼中可隨意切換音軌",
            self.pixel_font_family,
        )
        self.chk_chunked.setChecked(True)
        self.chk_chunked.toggled.connect(lambda _: self.chk_chunked.update())
        col.addWidget(self.chk_chunked)

        self._update_track_buttons()
        self.update_capacity_matching()
        return col

    def _build_dock(self):
        dock = QFrame()
        dock.setObjectName("PackerDock")
        lay = QHBoxLayout(dock)
        lay.setContentsMargins(26, 12, 20, 12)
        lay.setSpacing(14)

        info = QVBoxLayout()
        info.setContentsMargins(0, 0, 0, 0)
        info.setSpacing(6)
        head = QHBoxLayout()
        head.setContentsMargins(0, 0, 0, 0)
        lbl_dock = QLabel("封裝進度")
        lbl_dock.setObjectName("DockTitle")
        head.addWidget(lbl_dock)
        head.addSpacing(10)
        self.lbl_status = QLabel("系統就緒")
        self.lbl_status.setObjectName("StatusLabel")
        head.addWidget(self.lbl_status, stretch=1)
        info.addLayout(head)

        self.progress_bar = QProgressBar()
        self.progress_bar.setObjectName("PackProgressBar")
        self.progress_bar.setRange(0, 100)
        self.progress_bar.setValue(0)
        self.progress_bar.setTextVisible(False)
        self.progress_bar.setFixedHeight(16)
        info.addWidget(self.progress_bar)
        lay.addLayout(info, stretch=1)

        self.btn_start = QPushButton("▶ START PACKING")
        self.btn_start.setObjectName("StartButton")
        self.btn_start.setCursor(Qt.CursorShape.PointingHandCursor)
        self.btn_start.setFocusPolicy(Qt.FocusPolicy.NoFocus)
        self.btn_start.setMinimumHeight(46)
        self.btn_start.setToolTip("以 Coltuc 2×2 低失真 PEE 開始封裝隱寫影片")
        self.btn_start.clicked.connect(self.start_embedding)
        lay.addWidget(self.btn_start, alignment=Qt.AlignmentFlag.AlignVCenter)
        return dock

    def apply_stylesheet(self):
        self.setStyleSheet(
            build_packer_stylesheet(RETRO_PIXEL, self.pixel_font_family, self.display_font_family)
        )

    # ── Window chrome ──────────────────────────────────────────────────────

    def showEvent(self, event):
        super().showEvent(event)
        if not self._titlebar_styled:
            self._titlebar_styled = True
            enable_windows_integrated_chrome(self)

    def nativeEvent(self, eventType, message):
        handled, result = handle_windows_native_event(
            self, getattr(self, "title_bar", None), eventType, message
        )
        if handled:
            return True, result
        return super().nativeEvent(eventType, message)

    def changeEvent(self, event):
        super().changeEvent(event)
        if event.type() == QEvent.Type.WindowStateChange and hasattr(self, "btn_win_max"):
            if self.isMaximized():
                self.btn_win_max.setIcon(get_icon("win_restore", 13, RETRO_PIXEL["ink"]))
                self.btn_win_max.setToolTip("還原")
            else:
                self.btn_win_max.setIcon(get_icon("win_maximize", 13, RETRO_PIXEL["ink"]))
                self.btn_win_max.setToolTip("最大化")

    def toggle_maximize(self):
        if self.isMaximized():
            self.showNormal()
        else:
            self.showMaximized()

    def _set_badge(self, text: str, state: str):
        self.lbl_badge.setText(text)
        _set_dynamic_prop(self.lbl_badge, "state", state)

    # ── Drag & drop ────────────────────────────────────────────────────────

    def _drop_target(self, pos, path: str) -> str | None:
        """Route a dropped file: 'video', 'audio' or None. WEBM goes to whichever zone it is over."""
        ext = os.path.splitext(path)[1].lower()
        is_video = ext in VIDEO_EXTS
        is_audio = ext in AUDIO_EXTS
        if is_video and is_audio:
            over_carrier = self.drop_zone.rect().contains(self.drop_zone.mapFrom(self, pos))
            return "video" if over_carrier else "audio"
        if is_video:
            return "video"
        if is_audio:
            return "audio"
        return None

    def _local_paths(self, mime):
        if not mime.hasUrls():
            return []
        return [u.toLocalFile() for u in mime.urls() if u.isLocalFile()]

    def _update_drag_highlight(self, pos, paths):
        targets = {self._drop_target(pos, p) for p in paths}
        self.drop_zone.set_drag_state("video" in targets)
        self.audio_list.set_drag_state("audio" in targets)
        return targets - {None}

    def _clear_drag_highlight(self):
        self.drop_zone.set_drag_state(False)
        self.audio_list.set_drag_state(False)

    def dragEnterEvent(self, event):
        paths = self._local_paths(event.mimeData())
        if not self.is_packaging and paths and self._update_drag_highlight(event.position().toPoint(), paths):
            event.acceptProposedAction()
            return
        event.ignore()

    def dragMoveEvent(self, event):
        paths = self._local_paths(event.mimeData())
        if not self.is_packaging and paths and self._update_drag_highlight(event.position().toPoint(), paths):
            event.acceptProposedAction()
            return
        event.ignore()

    def dragLeaveEvent(self, event):
        self._clear_drag_highlight()
        super().dragLeaveEvent(event)

    def dropEvent(self, event):
        self._clear_drag_highlight()
        if self.is_packaging:
            event.ignore()
            return
        pos = event.position().toPoint()
        videos, audios = [], []
        for p in self._local_paths(event.mimeData()):
            target = self._drop_target(pos, p)
            if target == "video":
                videos.append(p)
            elif target == "audio":
                audios.append(p)
        if videos:
            self.set_carrier_video(videos[0])
        if audios:
            self._append_audio_paths(audios)
        event.acceptProposedAction()

    # ── Carrier & capacity ─────────────────────────────────────────────────

    def browse_video(self):
        if self.is_packaging:
            return
        file_path, _ = QFileDialog.getOpenFileName(
            self, "Select Carrier Video File", "", "Video Files (*.mp4 *.webm *.avi *.mkv)"
        )
        if file_path:
            self.set_carrier_video(file_path)

    def set_carrier_video(self, file_path):
        self.video_path = file_path
        self.video_edit.setText(file_path)
        self.drop_zone.set_carrier(os.path.basename(file_path), "ESTIMATING CAPACITY…")

        # Reset default output file
        video_dir = os.path.dirname(file_path)
        base_name, _ = os.path.splitext(os.path.basename(file_path))
        self.output_path = os.path.join(video_dir, f"{base_name}_stego.mp4")
        self.output_edit.setText(self.output_path)
        self.output_edit.setCursorPosition(0)

        self.lbl_status.setText("估算載體容量中…")
        self._set_badge("估算容量中", "busy")
        # Disable start button during estimation
        self.btn_start.setEnabled(False)
        # Estimation samples ~15 frames; defer so the "estimating" state paints first
        QTimer.singleShot(100, self.estimate_capacity_async)

    def estimate_capacity_async(self):
        try:
            cap_bytes = estimate_capacity(self.video_path, method=self.selected_method)
            self.estimated_capacity = cap_bytes
            self.drop_zone.set_detail(f"CAPACITY ≈ {format_mb(cap_bytes)}")
            self.lbl_status.setText("系統就緒")
            self._set_badge("就緒", "ready")
        except Exception as e:
            self.estimated_capacity = 0
            self.drop_zone.set_detail("CAPACITY ESTIMATE FAILED")
            self.lbl_status.setText(f"容量估算失敗：{e}")
            self._set_badge("估算失敗", "error")
        finally:
            self.update_capacity_matching()
            self.btn_start.setEnabled(True)

    # ── Audio tracks ───────────────────────────────────────────────────────

    def add_audio_tracks(self):
        file_paths, _ = QFileDialog.getOpenFileNames(
            self, "Select Audio Tracks to Hide", "", "Audio Files (*.mp3 *.m4a *.webm)"
        )
        if file_paths:
            self._append_audio_paths(file_paths)

    def _append_audio_paths(self, file_paths):
        for fp in file_paths:
            if fp not in self.audio_paths:
                self.audio_paths.append(fp)
                item = QListWidgetItem(os.path.basename(fp))
                item.setData(Qt.ItemDataRole.UserRole, fp)
                item.setData(ROLE_TRACK_SIZE, get_payload_size(fp))
                item.setToolTip(fp)
                self.audio_list.addItem(item)
        self.calculate_payload_size()

    def remove_selected_tracks(self):
        rows = sorted((self.audio_list.row(i) for i in self.audio_list.selectedItems()), reverse=True)
        for row in rows:
            self.audio_list.takeItem(row)
            del self.audio_paths[row]
        self.calculate_payload_size()

    def clear_audio_tracks(self):
        self.audio_paths = []
        self.audio_list.clear()
        self.calculate_payload_size()

    def calculate_payload_size(self):
        # Estimate payload bytes including zlib compression (cached per list item)
        total = 0
        for row in range(self.audio_list.count()):
            total += self.audio_list.item(row).data(ROLE_TRACK_SIZE) or 0
        self.total_payload_size = total
        self.update_capacity_matching()

    def _update_track_buttons(self):
        n = self.audio_list.count()
        self.lbl_track_count.setText(f"{n} TRACK{'S' if n != 1 else ''}")
        idle = not self.is_packaging
        self.btn_remove_audio.setEnabled(idle and bool(self.audio_list.selectedItems()))
        self.btn_clear_audio.setEnabled(idle and n > 0)

    def update_capacity_matching(self):
        percent = 0.0
        if self.estimated_capacity > 0:
            percent = (self.total_payload_size / self.estimated_capacity) * 100

        self.capacity_meter.set_values(self.total_payload_size, self.estimated_capacity)
        mb = 1024 * 1024
        text = f"{self.total_payload_size / mb:.2f} / {self.estimated_capacity / mb:.2f} MB · {percent:.1f}%"

        if self.estimated_capacity == 0:
            state = ""
        elif self.total_payload_size <= self.estimated_capacity:
            state = "ok"
        else:
            state = "error"
            text += " 超出！"
        self.lbl_payload_info.setText(text)
        _set_dynamic_prop(self.lbl_payload_info, "state", state)
        self._update_track_buttons()

    # ── Output & packaging ─────────────────────────────────────────────────

    def browse_output(self):
        file_path, _ = QFileDialog.getSaveFileName(
            self, "Save Stego Video As", self.output_path, "MP4 Video (*.mp4)"
        )
        if file_path:
            self.output_path = file_path
            self.output_edit.setText(self.output_path)
            self.output_edit.setCursorPosition(0)

    def start_embedding(self):
        if not self.video_path:
            QMessageBox.warning(self, "Warning", "請先選擇載體影片。\n\nPlease select a carrier video first!")
            return

        if not self.audio_paths:
            QMessageBox.warning(self, "Warning", "請至少加入一條要藏入的音軌。\n\nPlease add at least one audio track to hide!")
            return

        if not self.output_path:
            QMessageBox.warning(self, "Warning", "請指定輸出檔案路徑。\n\nPlease specify an output file path!")
            return

        if self.total_payload_size > self.estimated_capacity:
            QMessageBox.critical(
                self, "Error",
                f"Audio payload ({self.total_payload_size / (1024*1024):.2f} MB) exceeds video carrier capacity ({self.estimated_capacity / (1024*1024):.2f} MB)!"
            )
            return

        # Disable all inputs during operation
        self.set_ui_enabled(False)
        self.progress_bar.setValue(0)
        self.lbl_status.setText("啟動封裝管線…")
        self._set_badge("封裝中 0%", "busy")

        # Start worker thread
        self.thread = EmbeddingThread(
            self.video_path,
            self.audio_paths,
            self.output_path,
            method=self.selected_method,
            chunked=self.chk_chunked.isChecked()
        )
        self.thread.progress_signal.connect(self.on_progress)
        self.thread.finished_signal.connect(self.on_finished)
        self.thread.error_signal.connect(self.on_error)
        self.thread.start()

    def set_ui_enabled(self, enabled):
        self.is_packaging = not enabled
        self.btn_start.setEnabled(enabled)
        self.btn_start.setText("▶ START PACKING" if enabled else "PACKING…")
        self.audio_list.setEnabled(enabled)
        self.drop_zone.setEnabled(enabled)
        self.chk_chunked.setEnabled(enabled)
        # Find all buttons and toggle them (window caption buttons stay usable)
        for child in self.findChildren(QPushButton):
            if child is not self.btn_start and child not in self._caption_buttons:
                child.setEnabled(enabled)
        self._update_track_buttons()

    def on_progress(self, current_frame, total_frames):
        if total_frames > 0:
            val = int((current_frame / total_frames) * 100)
            self.progress_bar.setValue(val)
            self.lbl_status.setText(f"封裝影格中… {current_frame} / {total_frames}（{val}%）")
            self._set_badge(f"封裝中 {val}%", "busy")

    def on_finished(self):
        self.progress_bar.setValue(100)
        self.lbl_status.setText(f"封裝完成 → {os.path.basename(self.output_path)}")
        self._set_badge("完成", "ready")
        QMessageBox.information(
            self, "Success",
            f"無損隱寫影片已成功產生！\nLossless stego video successfully generated!\n\n儲存位置：{self.output_path}"
        )
        self.set_ui_enabled(True)

    def on_error(self, err_msg):
        self.progress_bar.setValue(0)
        self.lbl_status.setText("封裝失敗")
        self._set_badge("錯誤", "error")
        QMessageBox.critical(self, "Stego Packaging Failed", f"封裝失敗 / Packaging failed:\n\n{err_msg}")
        self.set_ui_enabled(True)


def main():
    app = QApplication(sys.argv)
    pixel_font = load_pixel_font()
    load_display_font()
    app.setFont(QFont(pixel_font, 11, QFont.Weight.Bold))
    window = StegoEmbedApp()
    window.show()
    sys.exit(app.exec())


if __name__ == "__main__":
    main()
