"""TC-PLY-003（緩衝 HUD）與 TC-PLY-011（載體音訊靜音）。

載入 stego 後，於 30～1000 ms 之間多次擷取視窗畫面（PNG 存在 out_dir，已被 .gitignore 排除），
並記錄緩衝列是否可見與其文字；開播後 4 s、8 s 檢查載體音訊（video_audio_output）音量是否為 0。

判定：
  PLY-003  解碼期間至少一次取樣時緩衝列可見且有標題文字 → PASS
  PLY-011  兩次檢查時都在播放隱藏音軌，且載體音量為 0 → PASS

用法：python src/test/verify/gui_hud_mute_probe.py <stego.mp4> <out_dir> > <log>
"""
import os
import sys
import time

from _common import print_header

from PySide6.QtCore import QTimer
from PySide6.QtWidgets import QApplication
import player_app


def main():
    stego, out = os.path.abspath(sys.argv[1]), sys.argv[2]
    print_header(__file__, sys.argv)
    os.makedirs(out, exist_ok=True)
    app = QApplication(sys.argv)
    p = player_app.MultiTrackPlayer(None)
    p.resize(1120, 680)
    p.show()
    t0 = [0.0]
    hud, mute = [], []

    def load():
        t0[0] = time.time()
        p.load_new_video_file(stego)

    def grab(ms):
        path = os.path.join(out, f"hud_{ms:04d}ms.png")
        p.grab().save(path)
        visible = p.buffer_strip.isVisible()
        hud.append(visible and bool(p.lbl_buffer_title.text()))
        print(f"[HUD] +{ms:4d} ms visible={visible} title={p.lbl_buffer_title.text()!r} "
              f"status={p.lbl_buffer_status.text()!r} png={os.path.basename(path)}", flush=True)

    def check():
        src = os.path.basename(p.audio_player.source().toLocalFile())
        playing = p.audio_player.playbackState().name
        vol = p.video_audio_output.volume()
        mute.append(bool(src) and playing == "PlayingState" and vol == 0.0)
        print(f"[MUTE] t={time.time() - t0[0]:.1f}s track={p.current_lang} source={src} {playing} "
              f"carrier_volume={vol:.2f} stego_volume={p.audio_output.volume():.2f}", flush=True)

    def finish():
        print(f"[RESULT] PLY-003 {'PASS' if any(hud) else 'FAIL'}  (buffer strip shown while decoding)")
        print(f"[RESULT] PLY-011 {'PASS' if mute and all(mute) else 'FAIL'}  (carrier muted while a hidden track plays)")
        app.quit()

    QTimer.singleShot(1500, load)
    for ms in (30, 100, 200, 350, 600, 1000):
        QTimer.singleShot(1500 + ms, lambda ms=ms: grab(ms))
    QTimer.singleShot(5500, check)
    QTimer.singleShot(9500, check)
    QTimer.singleShot(10000, finish)
    app.exec()


if __name__ == "__main__":
    main()
