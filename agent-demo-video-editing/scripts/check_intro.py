"""Compare the protected clip timings of two local Filmora 14 projects, read only."""

import argparse
from collections import Counter
import json
from pathlib import Path
from urllib.parse import unquote
from zipfile import BadZipFile, ZipFile

TICKS = 10_000_000


def snapshot(project, boundary):
    with ZipFile(project) as archive:
        info = json.loads(archive.read("ProjectFolder/project_info.json"))
        if not str(info["project_editor_modify_version"]).startswith("14."):
            raise ValueError("expected a Filmora 14 project")
        timeline_id = info["timeline_mediaId"]
        timeline = json.loads(archive.read(
            f"ProjectFolder/Medias/{timeline_id}/timeline.wesproj"
        ))
    if len(timeline["timelineInfos"]) != 1:
        raise ValueError("expected one timeline")
    duration = info["project_timeline_duration"]
    if not 0 < boundary < duration:
        raise ValueError("the intro must end inside the project")
    settings = (duration, info["project_timeline_framerate"],
                info["project_timeline_resolution"], info["project_sample_rate"])
    clips = Counter()
    files = set()
    for lane, track in enumerate(timeline["timelineInfos"][0]["trackInfos"]):
        kind = track["trackType"]
        for clip in track["clipList"]:
            name = clip.get("filename", "")
            if kind not in (1, 2) or not name.startswith("file:/"):
                raise ValueError(f"unsupported track or media on track {lane}")
            # Filmora on macOS stores absolute paths as file://Volumes/... or file:///...
            path = Path("/" + name[len("file:"):].lstrip("/"))
            if not path.is_file():
                path = Path(unquote(str(path)))
            if not path.is_file():
                raise ValueError(f"unavailable local file on track {lane}: {path.name}")
            files.add(path)
            start, end = clip["tlBegin"], clip["tlEnd"]
            if not 0 <= start < end <= duration:
                raise ValueError(f"invalid timeline interval for {path.name}")
            if kind == 1 and end <= boundary:
                continue
            clips[(kind, lane, start, end, path, clip["inPoint"], clip["outPoint"],
                   clip.get("streamId"), track.get("mute", False))] += 1
    if not any(k[0] == 1 for k in clips):
        raise ValueError("no video found after the intro")
    return settings, clips, len(files)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("original", type=Path)
    parser.add_argument("revision", type=Path)
    parser.add_argument("--intro-end", type=float, required=True, metavar="SECONDS")
    args = parser.parse_args()
    try:
        boundary = round(args.intro_end * TICKS)
        old, before, _ = snapshot(args.original, boundary)
        new, after, count = snapshot(args.revision, boundary)
    except (BadZipFile, OSError, KeyError, TypeError, ValueError, OverflowError) as exc:
        parser.error(f"cannot check these projects ({exc}). Inspect in Filmora.")
    if old != new:
        raise SystemExit(f"Project settings changed from {old} to {new}")
    if before != after:
        for label, delta in (("Removed", before - after), ("Added", after - before)):
            for clip in list(delta)[:5]:
                _, lane, start, end, path = clip[:5]
                print(f"{label} on track {lane} at {start/TICKS:g}–{end/TICKS:g}s: {path.name}")
        raise SystemExit("Audio or post-intro video changed. Check the edit in Filmora.")
    audio = sum(n for k, n in after.items() if k[0] == 2)
    print(f"{new[0]/TICKS:g}s, {count} local files. Timing matches for {audio} audio "
          f"and {sum(after.values()) - audio} post-intro video clips.")


if __name__ == "__main__":
    main()
