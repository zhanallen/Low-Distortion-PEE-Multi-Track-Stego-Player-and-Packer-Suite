"""TC-CNT-008：音軌語系 ID 解析（audio_chunker.parse_track_lang）對各種檔名樣式的結果。

預期值依下載器的命名（<標題>_audio_<語系>.mp3）與常見的手動命名推得；
「audio_<語系>.mp3」（無前綴）見 DEF-014。

用法：python src/test/verify/verify_track_lang_parse.py > <log>
"""
import sys

from _common import print_header
from audio_chunker import parse_track_lang

CASES = [
    ("Google Pixel 10 Moving on_audio_de-DE.mp3", "de-DE"),
    ("track_audio_en-US.mp3", "en-US"),
    ("clip_audio_xx.mp3", "xx"),
    ("video_audio_pt-BR.m4a", "pt-BR"),
    ("Title_With_Underscores_audio_ja.webm", "ja"),
    ("audio_de-DE.mp3", "de-DE"),
    ("AUDIO_ko.MP3", "ko"),
    ("de-DE.mp3", "de-DE"),
]


def main():
    print_header(__file__, sys.argv)
    fails = 0
    for name, want in CASES:
        got = parse_track_lang(name)
        ok = got == want
        fails += not ok
        print(f"{'PASS' if ok else 'FAIL'}  {name!r:48s} -> {got!r:24s} expected {want!r}")
    print(f"[RESULT] {'PASS' if not fails else 'FAIL'}  {len(CASES) - fails}/{len(CASES)} cases")


if __name__ == "__main__":
    main()
