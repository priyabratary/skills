# Screen recording to finished walkthrough

## Plan the story from the recording

For a two to three minute Framer template demo, these are useful starting points. Adjust to the brief and the timing of the actual speech.

- **First ten seconds.** Tease one visible result. A short type-on, a close-up of a button switching accent color on a click and a matched cut between the two real homepages can introduce a rebrand. Reserve the full prompt for the walkthrough.
- **Original design.** Let the first screen settle. Show the scroll interaction, a booking or service action and a project detail. Use a short music break for additional homepage sections.
- **Guides.** Show where to find the Agent guide and the project’s actual Skills settings. Explain a small selection of commands using their own examples. Cut to the corresponding styles and components in the design system, then briefly show the manual guide.
- **Workflow.** Establish where the Agent panel lives before moving in. Show the slash menu, selection, completed prompt and Send control. Hold the finished prompt for reading. Cut waiting time and match each spoken change to the actual result. For a second page, show the page name in the sidebar, the matching preview and the next interaction. If the recording adapts an existing draft, say so. Keep unrelated variants out of the reveal.
- **Close.** Return to the two brands in the same framing. If the creator requests a familiar end signature, locate the original animation and isolated cue in a prior edit. Check both ends of the extraction for stray frames or speech. Leave room for the audio tail.

## Sync the pointer to the picture

Capture a clean screen when the pointer will be added in post. Check the source for a baked-in cursor before adding a second one. Use a high-contrast arrow with a dark edge, fine outer rim and soft shadow when that matches the reference. Ease into a target, pause, compress slightly on press and release with one brief ring. Avoid covering the prompt while it is being read.

Record the pointer tip in source coordinates. On each frame map it through the same camera crop and destination rectangle as the recording.

    tipX = destinationLeft + (sourceX - cropLeft) * destinationWidth / cropWidth
    tipY = destinationTop + (sourceY - cropTop) * destinationHeight / cropHeight

Keep all coordinates in one unit system. Subtract the rotated hotspot offset when positioning the arrow layer. Check the exact press frame, especially on a moving zoom. For a stepped comparison drag, a wipe between aligned frames of the same recorded slider can follow the pointer. Keep both original endpoint images intact. Avoid interpolating text or inventing UI states.

## Audio, revisions and delivery

1. Confirm the saved voice and model before recording. Reuse the original voice file and word timings on picture revisions. Break at quiet boundaries, apply short fades and make a source-to-timeline map. Apply the same insertions to the narration, clicks and captions. Exclude silent delivery tags from captions and preserve brand spelling.
2. Align typing to visible bursts, clicks to presses and short swipes to selected cuts. Fit an instrumental by looping a whole musical phrase with a short crossfade. Listen across the join. Let music rise in speech gaps and taper it before the closing cue. Keep narration, music, effects and the final mix as equal-length stems.
3. For a local Mac render, AVFoundation and Core Image can composite original takes, masks, titles and pointer layers at output resolution. Render a small contact sheet before the full pass. For UHD at 30 fps and 48 kHz, each frame spans 1,600 audio samples. Keep source takes, the editable timeline, the mix and optional SRT alongside the finished H.264/AAC MP4.
4. Verify the delivered file. Compare frame count to the edit, decode through the last frame and measure the encoded audio. Around −15 LUFS integrated with at least 1 dB of true peak headroom is a useful starting point for a narrated web demo. Inspect exported frames at the hook, every prompt, moving pointer targets, the brand change and the last fade. Listen for clipped words, intrusive effects and a cut-off outro.

With FFmpeg available, these checks do not alter the export.

    ffmpeg -v error -xerror -i demo.mp4 -map 0:v:0 -map 0:a:0 -progress pipe:1 -nostats -f null -
    ffmpeg -hide_banner -i demo.mp4 -vn -af ebur128=peak=true -f null -

Keep project recordings, private prompts, saved voice identifiers, account details and licensed assets out of reusable public skill updates.
