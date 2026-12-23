"""Read-only preflight for Pri Dev Tech's default delivery formats."""
import argparse
from fractions import Fraction
import json
import os
from pathlib import Path
import re
import struct
import subprocess


def require(condition, message):
    if not condition:
        raise ValueError(message)


def check_sidecars(path, size, duration):
    image = path.parent / "Covers" / (path.stem + ".png")
    with image.open("rb") as source:
        header = source.read(24)
    require(header.startswith(b"\x89PNG\r\n\x1a\n") and len(header) == 24
            and struct.unpack(">II", header[16:]) == size, "invalid cover header or size")
    srt = path.parent / "Captions" / (path.stem + ".srt")
    blocks = re.split(r"\n[ \t]*\n+", srt.read_text(encoding="utf-8-sig").strip())
    previous = 0
    stamp = r"(\d{2,}):([0-5]\d):([0-5]\d),(\d{3})"
    for i, block in enumerate(blocks, 1):
        lines = block.splitlines()
        require(len(lines) >= 3 and lines[0].isdigit() and any(x.strip() for x in lines[2:]),
                f"empty or malformed cue {i}")
        match = re.fullmatch(stamp + " --> " + stamp, lines[1].strip())
        require(match, f"bad timecode in cue {i}")
        parts = list(map(int, match.groups()))
        start, end = [((h*60+m)*60+s)*1000+ms for h,m,s,ms in (parts[:4], parts[4:])]
        require(previous <= start < end <= duration*1000+1, f"overlap or range error in cue {i}")
        require(end-start >= 399, f"cue {i} flashes too quickly")
        previous = end
    return len(blocks)


def check(path, shorts):
    cmd = [os.getenv("FFPROBE", "ffprobe"), "-v", "error", "-of", "json",
           "-show_streams", "-show_format", str(path.resolve())]
    result = subprocess.run(cmd, capture_output=True, text=True, timeout=60)
    require(result.returncode == 0, result.stderr.strip() or "probe failed")
    info = json.loads(result.stdout)
    duration = float(info["format"]["duration"])
    streams = {s["codec_type"]: s for s in info["streams"]}
    v, a = streams["video"], streams["audio"]
    size = (2160, 3840) if shorts else (3840, 2160)
    require((v["width"], v["height"]) == size, f"expected {size}")
    require(v["codec_name"] == "h264" and Fraction(v["avg_frame_rate"]) == 30, "expected H.264 30 fps")
    require(a["codec_name"] == "aac" and a["sample_rate"] == "48000" and a["channels"] == 2,
            "expected stereo AAC 48 kHz")
    require(abs(float(v["duration"])-float(a["duration"])) < .08, "A/V duration mismatch")
    require(duration > 0, "empty export")
    extra = f", {check_sidecars(path, size, duration)} cues" if shorts else ""
    print(f"PASS {path.name} {duration:.2f}s{extra}")


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("mode", choices=["master", "shorts"])
    p.add_argument("path", type=Path, help="one MP4 or folder of final MP4s")
    p.add_argument("--count", type=int, help="expected number of videos")
    args = p.parse_args()
    paths = sorted(args.path.glob("*.mp4")) if args.path.is_dir() else [args.path]
    if not paths or args.count is not None and len(paths) != args.count:
        p.error(f"found {len(paths)} MP4 files, check path and expected count")
    failures = 0
    for path in paths:
        try:
            check(path, args.mode == "shorts")
        except (OSError, ValueError, KeyError, ZeroDivisionError, subprocess.TimeoutExpired) as error:
            print(f"FAIL {path.name} — {error}")
            failures += 1
    return int(bool(failures))


if __name__ == "__main__":
    raise SystemExit(main())
