import json
import subprocess
import sys
import tempfile
from pathlib import Path

SIGNAL_ROOT = Path(__file__).resolve().parent.parent
SCRIPTS = SIGNAL_ROOT / "scripts"


def run_tool(name: str, *args: str) -> dict | str:
    res = subprocess.run(
        [sys.executable, "-B", str(SCRIPTS / name), *args],
        capture_output=True,
        text=True,
        encoding="utf-8",
        check=True,
    )
    out = res.stdout.strip()
    if "--json" in args:
        return json.loads(out)
    return out


def main() -> None:
    # 1. hookscore.py (EN + ID)
    strong_id = run_tool("hookscore.py", "--hook", "97% robot gagal di tikungan karena 1 parameter PID ini, begini cara benerinnya", "--json")[0]
    weak = run_tool("hookscore.py", "--hook", "Halo guys welcome back today video amazing secret", "--json")[0]
    assert strong_id["verdict"] > weak["verdict"], (strong_id, weak)
    assert strong_id["formula"] == "The Statistic", strong_id

    # 2. title.py (EN + ID)
    clean_t = run_tool("title.py", "--title", "3 Line Follower PID Bugs That Kill Speed", "--thumb", "FIX THIS NOW", "--json")[0]
    dup_t = run_tool("title.py", "--title", "Amazing Ultimate Robot Tutorial For Everyone Who Wants To Build A Very Long Title", "--thumb", "AMAZING ROBOT TUTORIAL", "--json")[0]
    assert clean_t["score"] > dup_t["score"], (clean_t, dup_t)
    assert any(i[0] == "duplicate" for i in dup_t["issues"]), dup_t

    with tempfile.TemporaryDirectory() as td:
        tmp = Path(td)

        # 3. deadair.py + chapters.py
        srt = tmp / "sample.srt"
        srt.write_text(
            "1\n00:00:00,000 --> 00:00:12,000\nIni bagian pembuka tentang sistem robot line follower dan PID controller.\n\n"
            "2\n00:00:12,200 --> 00:00:13,000\neee anu\n\n"
            "3\n00:00:13,100 --> 00:00:25,000\nIni bagian pembuka tentang sistem robot line follower dan sensor array.\n\n"
            "4\n00:00:28,000 --> 00:00:45,000\nSekarang kita bahas kalibrasi sensor optik infrared dan threshold ADC.\n\n"
            "5\n00:00:46,000 --> 00:01:02,000\nKalibrasi otomatis menyimpan nilai minimum dan maksimum ke memori EEPROM.\n\n"
            "6\n00:01:05,000 --> 00:01:25,000\nTerakhir kita tuning konstanta proporsional integratif derivatif di lintasan.\n\n"
            "7\n00:01:26,000 --> 00:01:45,000\nHasil uji coba menunjukkan waktu tempuh turun drastis setelah tuning selesai.\n",
            encoding="utf-8",
        )
        edl = run_tool("deadair.py", str(srt), "--floor", "0.45", "--json")
        kinds = {c["kind"] for c in edl["cuts"]}
        assert {"FILLER", "DEAD", "REPEAT"}.issubset(kinds), edl

        ch = run_tool("chapters.py", str(srt), "--target", "4", "--json")
        assert ch["valid"] and len(ch["chapters"]) >= 3 and ch["chapters"][0]["start"] == 0, ch

        # 4. retention.py
        csv_p = tmp / "retention.csv"
        csv_p.write_text(
            "Position,Retention\n0,100\n10,88\n20,82\n30,78\n40,75\n50,62\n60,60\n70,58\n80,55\n90,52\n",
            encoding="utf-8",
        )
        ret = run_tool("retention.py", str(csv_p), "--duration", "100", "--transcript", str(srt), "--json")
        assert ret["hook_leak"] < 25 and len(ret["cliffs"]) >= 1 and ret["said"], ret

        # 5. swipe.py
        col_p = tmp / "collected.json"
        col_p.write_text(
            json.dumps([
                {"channel": "RoboLab", "title": "Intro", "views": 1000, "url": "u1", "duration": 300},
                {"channel": "RoboLab", "title": "Motor Test", "views": 1200, "url": "u2", "duration": 310},
                {"channel": "RoboLab", "title": "Wheel Setup", "views": 900, "url": "u3", "duration": 290},
                {"channel": "RoboLab", "title": "97% of Builders Fail This PID Tune", "views": 4800, "url": "u4", "duration": 420},
                {"channel": "TinyChan", "title": "Only 1 Video", "views": 99999, "url": "u5", "duration": 100},
            ]),
            encoding="utf-8",
        )
        sw = run_tool("swipe.py", str(col_p), "--min", "2.0", "--json")
        assert len(sw["outliers"]) == 1 and sw["outliers"][0]["multiple"] >= 4.0, sw
        assert len(sw["skipped_thin_channels"]) == 1, sw

    # 6. collect_channel.py CLI help & parser
    help_out = run_tool("collect_channel.py", "--help")
    assert "swipe.py" in help_out
    sys.path.insert(0, str(SCRIPTS))
    import collect_channel  # noqa: E402
    parsed = collect_channel.parse_ytdlp_lines(
        '{"id": "abc123", "channel": "RoboLab", "title": "Test Bot", "view_count": 4200, "duration": 180}\n'
    )
    assert len(parsed) == 1 and parsed[0]["views"] == 4200 and parsed[0]["url"].endswith("abc123"), parsed

    print("ALL SIGNAL CLI TESTS PASSED! (7 tools verified)")


if __name__ == "__main__":
    main()
