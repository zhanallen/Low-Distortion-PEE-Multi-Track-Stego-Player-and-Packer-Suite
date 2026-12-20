"""DEF-009 驗收素材：約 10 s 的零容量幀載體，分塊封裝後擺成三種降級情境。

載體為 synthetic shapes ×2 → black ×2 → shapes …（共 --frames 幀，24 fps）。black 幀容量為 0（DEF-006），
因此擷取會在 Manifest 與 Chunk 0 解出、播放器已開始播 chunk0 之後才失敗，正好觸發 DEF-009 的情境。
原本的 26 幀載體（verify_zero_capacity_frames.py）只有約 1.08 s，降級前影片就已播完，分辨不出「影片卡住」。

輸出（媒體檔被 .gitignore 排除，可由本腳本重現）：
  <out_dir>/clean/zero_cap_long_stego.mp4          同資料夾沒有外部音軌 → 原生載體音訊模式
  <out_dir>/ext/zero_cap_long_stego.mp4            同資料夾有 *_audio_xx.mp3 → 外部音軌降級
  <out_dir>/h264_lossy/h264_lossy.mp4              有損 H.264 轉碼 → 第 0 幀就失敗（對照組）

用法：python src/test/verify/gen_zero_cap_long.py <synthetic_dir> <audio.mp3> <out_dir> [--frames 240] > <log>
"""
import io
import os
import sys
import glob
import shutil
import argparse
import tempfile
import contextlib
import subprocess

from _common import FF, sha256, print_header
from verify_zero_capacity_frames import read_y4m
import pee_stego


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("synthetic_dir")
    ap.add_argument("audio")
    ap.add_argument("out_dir")
    ap.add_argument("--frames", type=int, default=240)
    a = ap.parse_args()
    print_header(__file__, sys.argv)

    header, fs = read_y4m(glob.glob(os.path.join(a.synthetic_dir, "synthetic_shapes_*.y4m"))[0])
    _, fb = read_y4m(glob.glob(os.path.join(a.synthetic_dir, "synthetic_black_*.y4m"))[0])
    seq = fs[:2] + fb[:2]
    while len(seq) < a.frames:
        seq += fs
    seq = seq[: a.frames]

    work = tempfile.mkdtemp(prefix="zero_cap_long_")
    try:
        carrier = os.path.join(work, "carrier.y4m")
        with open(carrier, "wb") as f:
            f.write(header)
            for fr in seq:
                f.write(b"FRAME\n" + fr)
        print(f"# carrier: {len(seq)} frames; 0-1 shapes, 2-3 black, 4-{len(seq) - 1} shapes; sha256={sha256(carrier)}")
        track = os.path.join(work, "clip_audio_xx.mp3")
        shutil.copyfile(a.audio, track)
        print(f"# audio  : {a.audio} sha256={sha256(track)} size={os.path.getsize(track)}")

        clean = os.path.join(a.out_dir, "clean")
        ext = os.path.join(a.out_dir, "ext")
        lossy = os.path.join(a.out_dir, "h264_lossy")
        for d in (clean, ext, lossy):
            shutil.rmtree(d, ignore_errors=True)
            os.makedirs(d)

        stego = os.path.join(clean, "zero_cap_long_stego.mp4")
        log = io.StringIO()
        with contextlib.redirect_stdout(log):
            pee_stego.encode_video_multi(carrier, [track], stego, chunked=True, initial_sec=3.0)
        print("[encode] " + log.getvalue().strip().splitlines()[-1])

        shutil.copyfile(stego, os.path.join(ext, "zero_cap_long_stego.mp4"))
        shutil.copyfile(track, os.path.join(ext, "zero_cap_long_stego_audio_xx.mp3"))
        subprocess.run([FF, "-v", "error", "-y", "-i", stego, "-c:v", "libx264", "-crf", "23", "-c:a", "copy",
                        os.path.join(lossy, "h264_lossy.mp4")], check=True)

        for d in (clean, ext, lossy):
            for name in sorted(os.listdir(d)):
                p = os.path.join(d, name)
                print(f"[out] {os.path.relpath(p, a.out_dir)}  size={os.path.getsize(p)}  sha256={sha256(p)}")
    finally:
        shutil.rmtree(work, ignore_errors=True)


if __name__ == "__main__":
    main()
