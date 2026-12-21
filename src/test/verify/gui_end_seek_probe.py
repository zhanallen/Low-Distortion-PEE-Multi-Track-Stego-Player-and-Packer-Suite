"""DEF-013 重現：影片播完（EndOfMedia）後把進度條拖回 10 s 再按播放，影片是否恢復前進。

以 MultiTrackPlayer 的實際處理函式模擬 GUI 操作：
  load_new_video_file → on_slider_seek_requested(28500)（播放中拖到片尾前）→ 等待播完
  → on_slider_seek_requested(10000)（已停止時拖回）→ toggle_play()（按播放）
之後每 0.5 s 取樣影片與音訊的位置、播放狀態與 MediaStatus。

判定：按下播放後 4 s 內影片位置前進 ≥ 1500 ms 為 PASS；否則 FAIL（影片卡住）。
另列出同期間音訊前進量，影片卡住而音訊前進即代表影音脫節。

用法：python src/test/verify/gui_end_seek_probe.py <stego.mp4> > <log>
"""
import os
import sys
import time

from _common import print_header

from PySide6.QtCore import QTimer
from PySide6.QtWidgets import QApplication
import player_app


def main():
    stego = os.path.abspath(sys.argv[1])
    print_header(__file__, sys.argv)
    app = QApplication(sys.argv)
    p = player_app.MultiTrackPlayer(None)
    p.show()
    t0 = time.time()
    rows = []

    def st(label):
        v, a = p.video_player, p.audio_player
        rows.append((label, v.position(), a.position()))
        print(f"{label:34s} t={time.time() - t0:5.1f} "
              f"video={v.position():6d} {v.playbackState().name:13s} {v.mediaStatus().name:15s} "
              f"audio={a.position():6d} {a.playbackState().name:13s} {a.mediaStatus().name:15s} "
              f"user_playing={int(p.is_user_playing)}", flush=True)

    steps = [
        (1.0, lambda: p.load_new_video_file(stego), "load"),
        (8.0, lambda: p.on_slider_seek_requested(28500), "seek 28.5 s while playing"),
        (12.0, lambda: None, "after end of media"),
        (12.5, lambda: p.on_slider_seek_requested(10000), "seek 10 s after end (paused)"),
        (13.5, p.toggle_play, "press play"),
    ]
    steps += [(13.5 + k * 0.5, lambda: None, f"  +{k * 0.5:.1f} s") for k in range(1, 9)]

    for sec, fn, label in steps:
        QTimer.singleShot(int(sec * 1000), lambda fn=fn, label=label: (fn(), st(label)))

    def finish():
        play = next(r for r in rows if r[0] == "press play")
        last = rows[-1]
        dv, da = last[1] - play[1], last[2] - play[2]
        print(f"[Q] after pressing play: video advanced {dv} ms, audio advanced {da} ms in 4.0 s")
        print(f"[RESULT] {'PASS' if dv >= 1500 else 'FAIL'}  (video must advance >= 1500 ms)")
        app.quit()

    QTimer.singleShot(18000, finish)
    app.exec()


if __name__ == "__main__":
    main()
