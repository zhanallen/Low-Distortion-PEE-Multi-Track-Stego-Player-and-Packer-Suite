"""REQ-PRF-007～010：重複執行 gui_handoff_probe.py N 次（預設 5，SYSTEM_TEST_PLAN 3.5），再以 summarize_probe.py 取中位數判定。

每次執行輸出到 <out_dir>/run_<k>/（gui_probe_log.txt 與截圖），彙整結果寫到 <out_dir>/summary.txt。
執行期間播放器視窗會出現並發出聲音；請勿操作滑鼠鍵盤，並固定電源模式（記錄於 summary.txt 開頭）。

用法：python src/test/verify/run_perf_probe.py <stego.mp4> <out_dir> [--runs 5] [--timeout 90] [--after-handoff 6] [--load-delay 1.5]
"""
import os
import sys
import argparse
import subprocess

from _common import print_header

HERE = os.path.dirname(os.path.abspath(__file__))


def power_scheme():
    try:
        return subprocess.run(["powercfg", "/getactivescheme"], capture_output=True, text=True,
                              encoding="mbcs", errors="replace").stdout.strip()
    except (OSError, LookupError):
        return "unknown"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("stego")
    ap.add_argument("out_dir")
    ap.add_argument("--runs", type=int, default=5)
    ap.add_argument("--timeout", type=float, default=90.0)
    ap.add_argument("--after-handoff", type=float, default=6.0)
    ap.add_argument("--load-delay", type=float, default=1.5)
    a = ap.parse_args()
    os.makedirs(a.out_dir, exist_ok=True)

    logs = []
    for k in range(1, a.runs + 1):
        run_dir = os.path.join(a.out_dir, f"run_{k}")
        os.makedirs(run_dir, exist_ok=True)
        log = os.path.join(run_dir, "gui_probe_log.txt")
        print(f"[run {k}/{a.runs}] -> {log}", file=sys.stderr, flush=True)
        with open(log, "w", encoding="utf-8") as f:
            rc = subprocess.run([sys.executable, os.path.join(HERE, "gui_handoff_probe.py"), a.stego, run_dir,
                                 "--timeout", str(a.timeout), "--after-handoff", str(a.after_handoff),
                                 "--load-delay", str(a.load_delay)],
                                stdout=f, stderr=subprocess.STDOUT).returncode
        print(f"[run {k}/{a.runs}] exit={rc}", file=sys.stderr, flush=True)
        logs.append(log)

    summary = os.path.join(a.out_dir, "summary.txt")
    with open(summary, "w", encoding="utf-8") as f:
        sys.stdout = f
        print_header(__file__, sys.argv)
        print(f"# power   : {power_scheme()}")
        print(f"# stego   : {a.stego}")
        f.flush()
        subprocess.run([sys.executable, os.path.join(HERE, "summarize_probe.py"), *logs], stdout=f,
                       stderr=subprocess.STDOUT)
        sys.stdout = sys.__stdout__
    with open(summary, encoding="utf-8") as f:
        print(f.read())


if __name__ == "__main__":
    main()
