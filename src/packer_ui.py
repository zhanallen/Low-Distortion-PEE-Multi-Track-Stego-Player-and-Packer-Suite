"""Warm Retro Pixel Tactile UI pieces for StegoPacker.

Shares the StegoPlayer design tokens (RETRO_PIXEL), pixel fonts, icons, and sharp
Windows chrome from `player_ui_theme`, and adds packer-only QSS plus a handful of
zero-overhead QPainter widgets (carrier drop zone, capacity meter,
streaming toggle card, and track-card delegate).

Deliberately does not import `player_ui_widgets`, which pulls in QtMultimedia and
would bloat the StegoPacker bundle for no benefit.
"""
from PySide6.QtCore import Qt, Signal, QRect, QSize
from PySide6.QtGui import QColor, QFont, QFontMetrics, QPainter, QPen
from PySide6.QtWidgets import QAbstractButton, QListWidget, QStyle, QStyledItemDelegate, QWidget

from player_ui_theme import RETRO_PIXEL, build_player_stylesheet

# Item data roles for PayloadTrackDelegate (Qt.UserRole keeps the absolute path)
ROLE_TRACK_SIZE = Qt.ItemDataRole.UserRole + 1

_SAGE_FILL = "#A4BC98"
_SAGE_FILL_HOVER = "#B0C6A4"
_SAGE_FILL_DRAG = "#93AF85"


def _font(family: str, px: int, bold: bool = True, spacing: float = 0.0) -> QFont:
    f = QFont(family)
    f.setPixelSize(px)
    f.setBold(bold)
    if spacing:
        f.setLetterSpacing(QFont.SpacingType.AbsoluteSpacing, spacing)
    return f


def format_mb(n_bytes: int) -> str:
    return f"{n_bytes / (1024 * 1024):.2f} MB"


def build_packer_stylesheet(
    t: dict = RETRO_PIXEL,
    font_family: str = "Cubic 11",
    display_family: str = "Pixelify Sans",
) -> str:
    """Player QSS (title bar, caption buttons, scrollbars, dialogs) + packer-only rules."""
    display_stack = f'"{display_family}", "{font_family}", "Consolas", monospace'
    base = build_player_stylesheet(t, font_family, display_family)
    return base + f"""
    /* ── StegoPacker Body ─────────────────────────────────────────── */
    QFrame#PackerPage {{
        background-color: {t["bg_cream"]};
    }}
    QLabel#SectionTitle {{
        color: {t["ink"]};
        font-size: 15px;
    }}
    QLabel#PayloadInfoLabel {{
        color: {t["ink_soft"]};
        font-size: 13px;
    }}
    QLabel#PayloadInfoLabel[state="ok"] {{
        color: {t["ink"]};
    }}
    QLabel#PayloadInfoLabel[state="error"] {{
        color: {t["close_hover"]};
    }}

    QLineEdit#PathField {{
        background-color: {t["bg_sand"]};
        color: {t["ink"]};
        border: 1.5px solid {t["ink"]};
        border-radius: 0px;
        padding: 6px 8px;
        font-size: 13px;
        selection-background-color: {t["terracotta"]};
        selection-color: {t["on_dark"]};
    }}
    QListWidget#AudioList {{
        background-color: {t["bg_sand"]};
        border: 1.5px solid {t["ink"]};
        border-radius: 0px;
        outline: none;
        padding: 6px 4px 6px 8px;
    }}

    /* Tactile tool buttons with hard pixel bevel */
    QPushButton#ToolBtn, QPushButton#ToolBtnPrimary {{
        background-color: {t["bg_cream"]};
        color: {t["ink"]};
        border: 1.5px solid {t["ink"]};
        border-right: 3px solid {t["ink"]};
        border-bottom: 3px solid {t["ink"]};
        border-radius: 0px;
        padding: 6px 12px;
        font-size: 13px;
    }}
    QPushButton#ToolBtnPrimary {{
        background-color: {t["sage"]};
    }}
    QPushButton#ToolBtn:hover {{
        background-color: {t["bg_sand"]};
    }}
    QPushButton#ToolBtnPrimary:hover {{
        background-color: {t["sage_hover"]};
    }}
    QPushButton#ToolBtn:pressed, QPushButton#ToolBtnPrimary:pressed {{
        background-color: {t["bg_sand_pressed"]};
        border-right: 1.5px solid {t["ink"]};
        border-bottom: 1.5px solid {t["ink"]};
    }}
    QPushButton#ToolBtn:disabled, QPushButton#ToolBtnPrimary:disabled {{
        background-color: {t["bg_sand"]};
        color: {t["ink_muted"]};
        border-color: {t["ink_dash"]};
    }}

    /* ── Bottom Packaging Dock ────────────────────────────────────── */
    QFrame#PackerDock {{
        background-color: {t["bg_sand"]};
        border-top: 2px solid {t["ink"]};
    }}
    QLabel#DockTitle {{
        color: {t["ink"]};
        font-size: 14px;
    }}
    QLabel#StatusLabel {{
        color: {t["ink_soft"]};
        font-size: 13px;
    }}
    QProgressBar#PackProgressBar {{
        background-color: {t["bg_cream"]};
        border: 1.5px solid {t["ink"]};
        border-radius: 0px;
        padding: 2px;
    }}
    QProgressBar#PackProgressBar::chunk {{
        background-color: {t["terracotta"]};
        width: 8px;
        margin: 0px 1px;
    }}
    QPushButton#StartButton {{
        font-family: {display_stack};
        background-color: {t["terracotta"]};
        color: {t["on_dark"]};
        border: 1.5px solid {t["ink"]};
        border-right: 4px solid {t["ink"]};
        border-bottom: 4px solid {t["ink"]};
        border-radius: 0px;
        padding: 8px 22px;
        font-size: 16px;
        letter-spacing: 1px;
    }}
    QPushButton#StartButton:hover {{
        background-color: {t["terracotta_hover"]};
    }}
    QPushButton#StartButton:pressed {{
        background-color: {t["terracotta_pressed"]};
        border-right: 1.5px solid {t["ink"]};
        border-bottom: 1.5px solid {t["ink"]};
    }}
    QPushButton#StartButton:disabled {{
        background-color: {t["bg_sand_pressed"]};
        color: {t["ink_muted"]};
        border-color: {t["ink_dash"]};
    }}
    QLabel#StatusBadge[state="busy"] {{
        background-color: {t["bg_cream"]};
        color: {t["terracotta"]};
    }}
    QLabel#StatusBadge[state="error"] {{
        background-color: {t["close_hover"]};
        color: {t["on_dark"]};
    }}
    """


class CarrierDropZone(QWidget):
    """Double-framed sage drop zone for the carrier video (click to browse, or drop)."""

    clicked = Signal()

    def __init__(self, pixel_font: str, display_font: str, parent=None):
        super().__init__(parent)
        self._pixel_font = pixel_font
        self._display_font = display_font
        self._hovered = False
        self._drag_active = False
        self._filename = ""
        self._detail = ""
        self.setMinimumHeight(140)
        self.setCursor(Qt.CursorShape.PointingHandCursor)
        self.setFocusPolicy(Qt.FocusPolicy.NoFocus)

    def set_carrier(self, filename: str, detail: str = "") -> None:
        self._filename = filename
        self._detail = detail
        self.update()

    def set_detail(self, detail: str) -> None:
        if detail != self._detail:
            self._detail = detail
            self.update()

    def set_drag_state(self, active: bool) -> None:
        if active != self._drag_active:
            self._drag_active = active
            self.update()

    def enterEvent(self, event):
        self._hovered = True
        self.update()
        super().enterEvent(event)

    def leaveEvent(self, event):
        self._hovered = False
        self.update()
        super().leaveEvent(event)

    def changeEvent(self, event):
        super().changeEvent(event)
        self.update()

    def mouseReleaseEvent(self, event):
        if (event.button() == Qt.MouseButton.LeftButton and self.isEnabled()
                and self.rect().contains(event.position().toPoint())):
            self.clicked.emit()
            event.accept()
            return
        super().mouseReleaseEvent(event)

    def paintEvent(self, event):
        p = QPainter(self)
        p.setRenderHint(QPainter.RenderHint.Antialiasing, False)
        ink = QColor(RETRO_PIXEL["ink"])
        cream = QColor(RETRO_PIXEL["bg_cream"])
        terra = QColor(RETRO_PIXEL["terracotta"])

        outer = self.rect().adjusted(1, 1, -2, -2)
        p.fillRect(outer, cream)
        p.setPen(QPen(ink, 2))
        p.drawRect(outer)

        inner = outer.adjusted(7, 7, -7, -7)
        if not self.isEnabled():
            fill = QColor(RETRO_PIXEL["bg_sand"])
        elif self._drag_active:
            fill = QColor(_SAGE_FILL_DRAG)
        elif self._hovered:
            fill = QColor(_SAGE_FILL_HOVER)
        else:
            fill = QColor(_SAGE_FILL)
        p.fillRect(inner, fill)
        p.setPen(QPen(ink, 2))
        p.drawRect(inner)

        cx = inner.center().x()
        text_w = inner.width() - 32
        px = 5

        if self._filename and not self._drag_active:
            # Loaded: pixel film reel + filename + detail line
            icon_w, icon_h = 11 * px, 8 * px
            fx = cx - icon_w // 2
            fy = inner.top() + max(18, (inner.height() - icon_h - 70) // 2)
            p.fillRect(fx, fy, icon_w, icon_h, ink)
            for row in (1, 3, 5):
                p.fillRect(fx + px, fy + row * px, px, px, cream)
                p.fillRect(fx + 9 * px, fy + row * px, px, px, cream)
            p.fillRect(fx + 3 * px, fy + 2 * px, 5 * px, 4 * px, terra)

            name_y = fy + icon_h + 12
            name_font = _font(self._pixel_font, 18)
            p.setFont(name_font)
            p.setPen(ink)
            elided = QFontMetrics(name_font).elidedText(self._filename, Qt.TextElideMode.ElideMiddle, text_w)
            p.drawText(QRect(inner.left() + 16, name_y, text_w, 26), Qt.AlignmentFlag.AlignCenter, elided)

            sub_font = _font(self._display_font, 12, spacing=1.0)
            p.setFont(sub_font)
            p.setPen(QColor(RETRO_PIXEL["ink_soft"]))
            detail = self._detail or "CARRIER LOADED"
            p.drawText(QRect(inner.left() + 16, name_y + 30, text_w, 20), Qt.AlignmentFlag.AlignCenter, detail)
        else:
            # Empty / drag: pixel download arrow + terracotta tray + prompt
            icon_top = inner.top() + max(16, (inner.height() - 120) // 2)
            arrow = [(-1, 0), (0, 0), (-1, 1), (0, 1), (-1, 2), (0, 2),
                     (-3, 3), (-2, 3), (-1, 3), (0, 3), (1, 3), (2, 3),
                     (-2, 4), (-1, 4), (0, 4), (1, 4), (-1, 5), (0, 5)]
            for gx, gy in arrow:
                p.fillRect(cx + gx * px, icon_top + gy * px, px, px, ink)
            tray_y = icon_top + 7 * px + 2
            tray = [(-4, 0), (3, 0), (-4, 1), (3, 1)] + [(x, 2) for x in range(-4, 4)]
            for gx, gy in tray:
                p.fillRect(cx + gx * px, tray_y + gy * px, px, px, terra)

            main_y = tray_y + 3 * px + 14
            p.setFont(_font(self._pixel_font, 20))
            p.setPen(ink)
            prompt = "放開以載入載體影片" if self._drag_active else "點擊或拖曳以載入載體影片"
            p.drawText(QRect(inner.left() + 16, main_y, text_w, 28), Qt.AlignmentFlag.AlignCenter, prompt)

            p.setFont(_font(self._display_font, 12, spacing=1.2))
            p.drawText(QRect(inner.left() + 16, main_y + 32, text_w, 20), Qt.AlignmentFlag.AlignCenter,
                       "MP4 · WEBM · AVI · MKV ▼")
        p.end()


class StreamToggleCard(QAbstractButton):
    """Checkable option card with a mechanical sage/cream switch on the right."""

    def __init__(self, title: str, desc: str, pixel_font: str, parent=None):
        super().__init__(parent)
        self._title = title
        self._desc = desc
        self._pixel_font = pixel_font
        self.setCheckable(True)
        self.setMinimumHeight(56)
        self.setCursor(Qt.CursorShape.PointingHandCursor)
        self.setFocusPolicy(Qt.FocusPolicy.NoFocus)
        self.setToolTip(desc)

    def sizeHint(self):
        return QSize(300, 58)

    def paintEvent(self, event):
        p = QPainter(self)
        p.setRenderHint(QPainter.RenderHint.Antialiasing, False)
        ink = QColor(RETRO_PIXEL["ink"])
        r = self.rect().adjusted(0, 0, -1, -1)
        p.fillRect(r, QColor(RETRO_PIXEL["bg_cream"]))
        p.setPen(QPen(ink, 1.5))
        p.drawRect(r)

        # Switch
        sw_w, sw_h = 46, 22
        sw = QRect(r.right() - sw_w - 12, r.top() + (r.height() - sw_h) // 2, sw_w, sw_h)
        on = self.isChecked()
        p.fillRect(sw, QColor(RETRO_PIXEL["sage"] if on else RETRO_PIXEL["bg_sand"]))
        p.setPen(QPen(ink, 2))
        p.drawRect(sw.adjusted(0, 0, -1, -1))
        th = 14
        tx = sw.right() - th - 3 if on else sw.left() + 4
        p.fillRect(tx, sw.top() + (sw_h - th) // 2, th, th, ink)

        fg = ink if self.isEnabled() else QColor(RETRO_PIXEL["ink_muted"])
        text_w = max(20, sw.left() - r.left() - 24)
        title_font = _font(self._pixel_font, 14)
        p.setFont(title_font)
        p.setPen(fg)
        p.drawText(QRect(r.left() + 12, r.top() + 7, text_w, 22),
                   Qt.AlignmentFlag.AlignVCenter | Qt.AlignmentFlag.AlignLeft, self._title)
        desc_font = _font(self._pixel_font, 12)
        p.setFont(desc_font)
        p.setPen(QColor(RETRO_PIXEL["ink_muted"]))
        p.drawText(QRect(r.left() + 12, r.top() + 29, text_w, 20),
                   Qt.AlignmentFlag.AlignVCenter | Qt.AlignmentFlag.AlignLeft,
                   QFontMetrics(desc_font).elidedText(self._desc, Qt.TextElideMode.ElideRight, text_w))
        p.end()


class CapacityMeter(QWidget):
    """Segmented payload-vs-capacity meter: ink blocks while safe, terracotta on overflow."""

    def __init__(self, parent=None):
        super().__init__(parent)
        self._payload = 0
        self._capacity = 0
        self.setFixedHeight(22)
        self.setMinimumWidth(140)

    def set_values(self, payload: int, capacity: int) -> None:
        if (payload, capacity) != (self._payload, self._capacity):
            self._payload, self._capacity = payload, capacity
            self.update()

    def paintEvent(self, event):
        p = QPainter(self)
        p.setRenderHint(QPainter.RenderHint.Antialiasing, False)
        ink = QColor(RETRO_PIXEL["ink"])
        r = self.rect().adjusted(0, 0, -1, -1)
        p.fillRect(r, QColor(RETRO_PIXEL["bg_cream"]))
        p.setPen(QPen(ink, 2))
        p.drawRect(r)

        if self._capacity > 0:
            ratio = self._payload / self._capacity
        else:
            ratio = 1.0 if self._payload > 0 else 0.0
        overflow = ratio > 1.0
        ratio = min(1.0, ratio)

        inner_left, inner_top = r.left() + 4, r.top() + 4
        inner_w, inner_h = r.width() - 7, r.height() - 7
        fill_w = int(round(inner_w * ratio))
        color = QColor(RETRO_PIXEL["close_hover"] if overflow else RETRO_PIXEL["sage_pressed"])
        block, gap = 6, 2
        x = inner_left
        while x + block <= inner_left + fill_w:
            p.fillRect(x, inner_top, block, inner_h, color)
            x += block + gap
        rem = inner_left + fill_w - x
        if rem >= 2:
            p.fillRect(x, inner_top, rem, inner_h, color)
        p.end()


class PayloadTrackDelegate(QStyledItemDelegate):
    """Numbered retro track cards with a crisp file-size badge."""

    def __init__(self, pixel_font: str, display_font: str, parent=None):
        super().__init__(parent)
        self._pixel_font = pixel_font
        self._display_font = display_font

    def sizeHint(self, option, index):
        # Width 0: rows follow the viewport width (no horizontal scrollbar, badge never clipped)
        return QSize(0, 48)

    def paint(self, painter: QPainter, option, index):
        painter.save()
        painter.setRenderHint(QPainter.RenderHint.Antialiasing, False)
        name = index.data(Qt.ItemDataRole.DisplayRole) or ""
        size_bytes = index.data(ROLE_TRACK_SIZE) or 0
        selected = bool(option.state & QStyle.StateFlag.State_Selected)
        hovered = bool(option.state & QStyle.StateFlag.State_MouseOver)
        enabled = bool(option.state & QStyle.StateFlag.State_Enabled)
        ink = QColor(RETRO_PIXEL["ink"])

        card = option.rect.adjusted(0, 3, -4, -5)
        if selected:
            painter.fillRect(card.translated(2, 2), QColor(RETRO_PIXEL["terracotta_shadow"]))
            painter.fillRect(card, QColor(RETRO_PIXEL["ink_active"]))
            fg = QColor(RETRO_PIXEL["on_dark"])
        else:
            painter.fillRect(card, QColor(RETRO_PIXEL["bg_sand_hover"] if hovered and enabled else RETRO_PIXEL["bg_cream"]))
            fg = ink if enabled else QColor(RETRO_PIXEL["ink_muted"])
        painter.setPen(QPen(ink, 1.5))
        painter.drawRect(card.adjusted(0, 0, -1, -1))

        # Index chip
        num_font = _font(self._display_font, 12)
        num_rect = QRect(card.left() + 8, card.top() + (card.height() - 22) // 2, 28, 22)
        painter.fillRect(num_rect, QColor(RETRO_PIXEL["terracotta"] if not selected else RETRO_PIXEL["bg_cream"]))
        painter.setFont(num_font)
        painter.setPen(QColor(RETRO_PIXEL["on_dark"]) if not selected else ink)
        painter.drawText(num_rect, Qt.AlignmentFlag.AlignCenter, f"{index.row() + 1:02d}")

        # Size badge
        badge_text = format_mb(size_bytes)
        badge_font = _font(self._pixel_font, 12)
        bw = QFontMetrics(badge_font).horizontalAdvance(badge_text) + 14
        badge = QRect(card.right() - bw - 9, card.top() + (card.height() - 22) // 2, bw, 22)
        if selected:
            painter.fillRect(badge, QColor(RETRO_PIXEL["sage"]))
        else:
            painter.fillRect(badge, QColor(RETRO_PIXEL["bg_cream"]))
            painter.setPen(QPen(ink, 1.2))
            painter.drawRect(badge.adjusted(0, 0, -1, -1))
        painter.setFont(badge_font)
        painter.setPen(ink)
        painter.drawText(badge, Qt.AlignmentFlag.AlignCenter, badge_text)

        name_font = _font(self._pixel_font, 14)
        painter.setFont(name_font)
        painter.setPen(fg)
        left = num_rect.right() + 10
        name_rect = QRect(left, card.top(), max(20, badge.left() - left - 8), card.height())
        painter.drawText(name_rect, Qt.AlignmentFlag.AlignVCenter | Qt.AlignmentFlag.AlignLeft,
                         QFontMetrics(name_font).elidedText(name, Qt.TextElideMode.ElideMiddle, name_rect.width()))
        painter.restore()


class TrackListWidget(QListWidget):
    """Audio track list that paints a pixel empty-state hint when there are no tracks."""

    def __init__(self, pixel_font: str, display_font: str, parent=None):
        super().__init__(parent)
        self._pixel_font = pixel_font
        self._display_font = display_font
        self._drag_active = False
        self.setHorizontalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAlwaysOff)
        self.setResizeMode(QListWidget.ResizeMode.Adjust)
        self.setMinimumHeight(150)

    def set_drag_state(self, active: bool) -> None:
        if active != self._drag_active:
            self._drag_active = active
            self.viewport().update()

    def paintEvent(self, event):
        super().paintEvent(event)
        if self.count() and not self._drag_active:
            return
        p = QPainter(self.viewport())
        p.setRenderHint(QPainter.RenderHint.Antialiasing, False)
        r = self.viewport().rect().adjusted(4, 4, -6, -6)
        ink = QColor(RETRO_PIXEL["ink_dash"])
        if self._drag_active:
            p.fillRect(r, QColor(_SAGE_FILL))
            ink = QColor(RETRO_PIXEL["ink"])
        p.setPen(QPen(ink, 1.5, Qt.PenStyle.DashLine))
        p.drawRect(r)

        # Pixel note glyph
        px = 4
        cx, top = r.center().x(), r.center().y() - 46
        note = [(1, 0), (2, 0), (3, 0), (1, 1), (3, 1), (1, 2), (1, 3), (1, 4),
                (-1, 4), (0, 4), (-1, 5), (0, 5), (1, 5), (-1, 6), (0, 6)]
        for gx, gy in note:
            p.fillRect(cx + gx * px - 4, top + gy * px, px, px, QColor(RETRO_PIXEL["terracotta"]))

        p.setFont(_font(self._pixel_font, 15))
        p.setPen(QColor(RETRO_PIXEL["ink"]))
        msg = "放開以加入音軌" if self._drag_active else "尚未加入音軌"
        p.drawText(QRect(r.left(), top + 36, r.width(), 24), Qt.AlignmentFlag.AlignCenter, msg)
        p.setFont(_font(self._display_font, 11, spacing=1.0))
        p.setPen(QColor(RETRO_PIXEL["ink_muted"]))
        p.drawText(QRect(r.left(), top + 62, r.width(), 20), Qt.AlignmentFlag.AlignCenter,
                   "DROP  MP3 · M4A · WEBM  HERE")
        p.end()
