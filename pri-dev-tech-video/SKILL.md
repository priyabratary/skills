---
name: pri-dev-tech-video
description: Plan, edit, or package Pri Dev Tech YouTube screen tutorials and vertical Shorts. Use for the channel’s Remotion edits, energetic narration, selective privacy masks, cover frames, subscriber hooks, YouTube Studio releases and pinned comments.
---

# Pri Dev Tech video

Start at the requested stage. A title request needs copy. An editing request needs playable exports. A release request needs verified Studio results. Never treat a previous release as permission for the next one.

## Find the strongest demonstration

- Inspect the latest approved master, editable composition, narration, source recordings and music. Check dimensions, durations and sample frames. Separate obsolete renders, previews and unredacted originals. Preserve existing edits by versioning the output.
- Write a brief shot list with source in/out, spoken cue, visible action, payoff, privacy region and missing shots. Call out missing footage instead of inventing a successful result.
- When given references, inspect the openings, first visible result, chapter transitions and caption rhythm. Say what you could actually inspect. Borrow techniques, never another creator’s identity. Verify volatile pricing, access limits and dates before recording.
- Pick a concrete test that can fail. Show the interesting result immediately and give the viewer one detail to watch. For example, “I asked it to change one color. Watch the white behind the headline.”

## Cut the long tutorial

Default to an 8–10 minute 4K screen recording when the brief supports it. If the creator wants mid-roll length, clear eight minutes with useful material. Keep an honest failed attempt, a fix or a comparison. Never pad the runtime.

1. Open on proof in the first few seconds. State the challenge before the first setup screen. Skip a logo bumper.
2. For a cross-platform demo, show Mac setup, then Windows. Show permissions and the actual shortcut on each device. Run the same small task on both before more demanding work. Keep the agent’s real control bar and status visible during agent actions, including the Windows introduction.
3. Give each chapter a viewer question. Move from a simple result to an applied workflow. A useful sequence is browser control, design in Figma, a smart-object mockup and a final export check. Select only chapters the footage supports.
4. End with the strongest result and one honest limitation. Give a specific reason to subscribe or a choice for the next test. Verify any milestone count immediately before use.

Use the existing Remotion project when available. Keep source times in seconds and composition boundaries in integer frames. Anchor cuts to the delivered narration. Save the editable timeline, masks, stems, captions and export command with the project.

## Keep the screen natural

- Full-bleed landscape footage, DM Sans, restrained neutral chapter cards, one small Pri Dev Tech signature bottom right. Avoid navy backgrounds, persistent top labels, decorative dashboards and constant motion. Keep the presenter off camera in the tutorial unless requested.
- Hold the real cursor still long enough to see a click. Use a keycap for an important shortcut and a soft click or typing sound only where it matches the action. Ease into a close-up and hold the result before cutting away.
- Mask bookmark strips, private URLs, account names, profile images, emails, notifications and sensitive material in the source before any zoom. Track moving fields and check the frames on both sides of cuts. Keep public app names, the action target and unrelated UI readable. Check thumbnails and captions separately.
- Use the creator’s approved voice in Magnific when requested. Generate fresh takes in short sections with natural pauses and sparing supported emotion cues. Keep directions out of captions. Use Magnific only for authorized voice and stock. If new stills are needed and authorized, use ChatGPT image generation. Keep voice assets, media licenses and account identifiers local.
- Keep dialogue, licensed music and effects separate at 48 kHz. Start with music roughly 16–20 dB below speech, duck under narration and listen on small speakers. Aim near −15 LUFS integrated with true peak below −1 dBTP. Check final encoded audio.

## Deliver the requested formats

For Shorts, thumbnails, metadata or distribution, read [Shorts and release](references/release.md). Use `python3 scripts/check_exports.py --help` from this skill folder for local technical checks. The checker requires ffprobe. Set FFPROBE to its executable path if needed.

For the default master, use 3840×2160 at 30 fps, H.264 and stereo AAC. Inspect a contact sheet, play the opening and transitions, listen through the final line and review the full export for privacy. For decode verification run `ffmpeg -v error -xerror -i "video.mp4" -map 0:v:0 -map 0:a:0 -f null -`. Report dimensions, duration, file links, known limitations, generation charges and exactly which external actions occurred. Never claim to have watched or uploaded a file based on metadata alone.
