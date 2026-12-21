"""由 gui_handoff_probe.py 的 log 計算 REQ-PRF-007～010 指標；多份 log 時取中位數並依 SRS 門檻判定。

指標定義（SYSTEM_TEST_PLAN 3.5、TEST_CASES_SPECIFICATION 第 5 章）：
  PRF-007 首次發聲：load_start → 音訊播放器處於 Playing 且位置首次前進的取樣時間（ms）。門檻 ≤ 5000 ms。
  PRF-008 影音位置差：音訊開始前進後、影音皆為 Playing 的取樣中 |audio_pos - video_pos| 的最大值（ms）。
          切換前後 300 ms 內的取樣不計（播放器剛換來源時 position() 尚未更新）。門檻 ≤ 450 ms。
  PRF-009 GUI 單次阻塞：load_start 之後，20 ms 取樣計時器相鄰兩次觸發的最大間隔減去 20 ms（主執行緒無法處理事件的時間）。
          門檻 ≤ 200 ms。load_start 之前（程式啟動、視窗第一次繪製）的最大停頓另列為 startup，不列入判定；
          含探針截圖時間點的取樣間隔（grabWindow 由探針造成，約 150 ms）也不列入。
  PRF-010 音軌接力：切換瞬間新舊音訊位置差 |new - old|（正值為跳過、負值為重複），
          （舊位置取切換前最後一個 Playing 取樣，因 chunk0 播完後 position() 不可信），
          以及 Δ(A−V)：切換後 [+0.3, +1.3] s 與切換前 0.5 s 的平均 (audio − video) 之差
          （跳過為正；靜音、晚出聲或重複為負）。兩者絕對值皆須 ≤ 100 ms。
          未發生切換（handoff never happened）判為不通過。

用法：python src/test/verify/summarize_probe.py <gui_probe_log.txt> [...更多 log]
"""
import re
import sys
import statistics

sys.stdout.reconfigure(encoding="utf-8")

THRESH = {"PRF-007": 5000, "PRF-008": 450, "PRF-009": 200, "PRF-010": 100}
TICK_MS = 20
HANDOFF_GUARD_MS = 300

RE_EVENT = re.compile(r"^\s+([\d.]+) (\w+) (\{.*\})\s*$")
RE_HANDOFF = re.compile(r"'old_audio': (-?\d+), 'new_audio': (-?\d+)")
# 新版探針另記接力後新播放器的實際位置；舊 log 沒有此欄位時退回 new_audio
RE_NEW_AFTER = re.compile(r"'new_audio_after': (-?\d+)")


def parse(path):
    events, samples, shots, section = [], [], [], None
    with open(path, encoding="utf-8", errors="replace") as f:
        for line in f:
            if line.startswith("[N]"):
                section = "N"
                continue
            if line.startswith("[O]"):
                section = "O"
                continue
            if line.startswith("[P]"):
                section = "P"
                continue
            if line.startswith("[Q]"):
                section = None
                continue
            if section == "P":
                tok = line.split()
                if len(tok) == 2 and tok[1].endswith(".png"):
                    shots.append(float(tok[0]))
                continue
            if section == "N":
                m = RE_EVENT.match(line)
                if m:
                    events.append((float(m.group(1)), m.group(2), m.group(3)))
            elif section == "O":
                tok = line.split()
                # t vpos vstate apos astate adur [src] chunk0 buffering next_ready；src 可能為空
                if len(tok) < 9 or not re.fullmatch(r"[\d.]+", tok[0]):
                    continue
                try:
                    samples.append(dict(t=float(tok[0]), v=int(tok[1]), vs=tok[2], a=int(tok[3]), as_=tok[4],
                                        c0=int(tok[-3]), buf=int(tok[-2])))
                except ValueError:
                    continue
    return events, samples, shots


def metrics(path):
    events, samples, shots = parse(path)
    load = next((t for t, n, _ in events if n == "load_start"), None)
    handoff = next(((t, kw) for t, n, kw in events if n == "handoff"), None)
    r = {"log": path, "samples": len(samples)}

    # PRF-007
    first_adv = None
    for prev, s in zip(samples, samples[1:]):
        if s["as_"] == "Play" and s["a"] > prev["a"] and s["a"] > 0:
            first_adv = s["t"]
            break
    r["PRF-007"] = (first_adv - load) if (first_adv is not None and load is not None) else None
    c0 = next((t for t, n, _ in events if n == "chunk0_received"), None)
    r["chunk0_after_load"] = (c0 - load) if (c0 is not None and load is not None) else None

    # PRF-008
    ht = handoff[0] if handoff else None
    diffs = [abs(s["a"] - s["v"]) for s in samples
             if first_adv is not None and s["t"] >= first_adv and s["vs"] == "Play" and s["as_"] == "Play"
             and (ht is None or abs(s["t"] - ht) > HANDOFF_GUARD_MS)]
    r["PRF-008"] = max(diffs) if diffs else None

    # PRF-009：自 load_start 起計（REQ-PLY-002 為載入與背景解碼期間的阻塞）；啟動階段另列供參考
    # 停頓結束點在 load_start 之後者計入；探針截圖（grabWindow 會卡主執行緒）所在的取樣間隔排除
    def shot_inside(a, b):
        return any(a["t"] < t <= b["t"] for t in shots)
    pairs = [(a, b) for a, b in zip(samples, samples[1:])
             if (load is None or b["t"] > load) and not shot_inside(a, b)]
    gaps = [b["t"] - a["t"] for a, b in pairs]
    worst = max(gaps) if gaps else None
    r["PRF-009"] = (worst - TICK_MS) if worst is not None else None
    r["PRF-009_at"] = pairs[gaps.index(worst)][0]["t"] if gaps else None
    pre = [b["t"] - a["t"] for a, b in zip(samples, samples[1:]) if load is not None and b["t"] <= load]
    r["startup_stall"] = (max(pre) - TICK_MS) if pre else None

    # PRF-010
    if handoff:
        m = RE_HANDOFF.search(handoff[1])
        # chunk0 播放器到 EndOfMedia 後 position() 會跳到不可信的值（DEFECT_LOG DEF-001 附註，例：30,171 ms），
        # 故舊位置取切換前最後一個 Playing 取樣；若切換當下舊播放器仍在播放且數值合理，採用切換事件的值。
        last_play = next((s["a"] for s in reversed(samples) if s["t"] < ht and s["as_"] == "Play"), None)
        old = int(m.group(1)) if m else None
        if old is not None and last_play is not None and old > last_play + 200:
            old = last_play
        m_after = RE_NEW_AFTER.search(handoff[1])
        new = int(m_after.group(1)) if m_after else (int(m.group(2)) if m else None)
        jump = new - old if (new is not None and old is not None) else None
        r["PRF-010_old_pos"] = old
        # 靜音／重複／跳過的淨效果：切換前 500 ms 與切換後 [+300, +1300] ms 的平均 (audio − video) 差之變化。
        # 跳過 → 上升；靜音（新音軌晚出聲）或重複 → 下降。用平均而非單點極值，因為兩個播放器的位置
        # 各自每 40～80 ms 才更新，單點 (audio − video) 有 ±50 ms 鋸齒雜訊；探針截圖造成的停頓也不影響平均。
        def mean_av(lo, hi):
            d = [s["a"] - s["v"] for s in samples if lo <= s["t"] < hi and s["vs"] == "Play" and s["as_"] == "Play"]
            return sum(d) / len(d) if d else None
        pre, post = mean_av(ht - 500, ht), mean_av(ht + 300, ht + 1300)
        shift = (post - pre) if (pre is not None and post is not None) else None
        r["PRF-010_av_shift"] = shift
        r["PRF-010_jump"] = jump
        r["PRF-010"] = max(abs(jump) if jump is not None else float("inf"),
                           abs(shift) if shift is not None else float("inf"))
    else:
        r["PRF-010_jump"] = r["PRF-010_av_shift"] = None
        r["PRF-010"] = None
    r["video_paused_ms"] = (lambda p: p[-1]["t"] - p[0]["t"] if p else 0.0)([s for s in samples if s["buf"]])
    return r


def fmt(x):
    return "—" if x is None else f"{x:.0f}"


def main():
    paths = sys.argv[1:]
    if not paths:
        sys.exit(__doc__)
    rows = [metrics(p) for p in paths]
    keys = ["PRF-007", "PRF-008", "PRF-009", "PRF-010"]
    print("run | chunk0(ms) | PRF-007 首次發聲 | PRF-008 影音差 | PRF-009 阻塞 (at) | PRF-010 跳躍 / Δ(A−V) | 啟動停頓 | 影片等待 chunk1 | log")
    for i, r in enumerate(rows, 1):
        print(f"{i:3d} | {fmt(r['chunk0_after_load']):>10} | {fmt(r['PRF-007']):>15} | {fmt(r['PRF-008']):>13} | "
              f"{fmt(r['PRF-009']):>6} ({fmt(r['PRF-009_at'])}) | {fmt(r['PRF-010_jump']):>6} / {fmt(r['PRF-010_av_shift']):<6} | "
              f"startup {fmt(r['startup_stall']):>4} | "
              f"{fmt(r['video_paused_ms']):>8} | {r['log']}")
    print()
    print("項目 | 門檻 | 中位數 | 判定（中位數） | 未取得數值的次數")
    for k in keys:
        vals = [r[k] for r in rows if r[k] is not None]
        missing = len(rows) - len(vals)
        med = statistics.median(vals) if vals else None
        ok = med is not None and med <= THRESH[k] and missing == 0
        print(f"{k} | ≤ {THRESH[k]} ms | {fmt(med)} ms | {'PASS' if ok else 'FAIL'} | {missing}")


if __name__ == "__main__":
    main()
