# Filmora editing reference

## Animated intro

For a new opener, try about three seconds. When only the intro animation changes, fit it into the existing title slot so the first homepage frame and the narration keep their timing. Check the available Filmora animations in the installed version. If the user names a specific template, use it when available and distinguish it from a combination of presets.

One arrangement that works at 30 fps uses separate Filmora layers for the background, logo and title.

- Keep the background in the original brand colour. Use **Zoom In** on the logo. Start small, let it reach about 106% at frame 12 and settle to 100% near frame 19. Time the movement to the opening sound.
- Start **Slide Up** on the subtitle near frame 10. Reduce the travel to roughly 7% of the frame height and fade it in by frame 20. Hold both elements long enough to read. Scale these timings to the project frame rate.
- If the brand suits it, add a pair of thin rings behind the icon, stagger their expansion and fade them out before the cut. Keep the motion clear of the title. Use an editable text layer when the wording may change. A transparent title graphic keeps motion editable but requires replacing the graphic to change its text.

## Homepage, Agent and manual guide

Use the recorded site preview to show the hero, then a short sequence of real interactions such as scrolling through stacked services, dragging a comparison or selecting a booking option. Show the page at a readable width without editor panels. If the recording only shows the editor, identify that view accurately.

For a prompt or form close-up, establish the interface once and crop to the input area. Check the beginning, middle and end of the shot at playback size. Keep the first and last characters, wrapped lines, selected chips and submit control visible. Split long entries into two shots if a single crop makes the field too small. Accelerate typing and processing, then hold readable text and the resulting page at normal speed.

Mention a design change when it appears. For instance, show the original accent, enter the `/personalize` request and name the new colour as the updated screen appears. Show a generated draft and a site-wide change separately when the recording supports both. For the manual guide, pair one instruction with the corresponding editor action, such as choosing a text logo or changing a shared style.

## Timing decisions

- Mark source in and out points from visible changes, such as the cursor reaching a collection, a prompt being submitted, or the finished result appearing. Let viewers see the cursor's destination before moving on.
- Start from the project's established frame rate and aspect ratio. Keep the main picture continuous at frame boundaries. When speeding up a clip, verify the media in and out points as well as its new timeline duration.
- Give different beats different pacing. Accelerate keystrokes and waiting. Use normal speed or a deliberate hold for labels, controls, prompts, and outcomes. Use the time saved to add relevant detail elsewhere.
- For consecutive CMS selections, start wide enough to establish the interface and punch in on the collection names as the cursor switches. Use actual collection names and verify current plan limits before scripting a plan-dependent claim.

## Existing projects

Work from the current Filmora cut and save a clearly named revision alongside it. Leave linked originals available and keep new assets in the project's media folder. Set the new version apart from the source project by using Save As or the project format's normal identity fields. Verify the open project title before saving.

Prefer the editor's controls. If editing an archive directly, work on a copy and first inspect the schema in that exact project. A clip can have separate media and timeline time coordinates, with resource records and media metadata linking back to the source. Preserve unrelated fields, clip effects, and track settings. Reopen the revised project in Filmora to check the actual timeline and rendered picture. A valid archive alone cannot confirm playback.

When inserting a section, ripple every affected picture, title, and audio lane together. Keep a continuous music bed and rebuild or adjust ducking where narration changes. If an intro still pushes the timeline by a frame or two, shift picture and sound together. On revisions, preserve approved branding, opening, end cue, and any other edits outside the requested change.

## Narration and mix

For Magnific, use the available sound-and-voice and essentials guidance. Retrieve the actual saved voice or match the settings from the previous take. Inspect the selected model's direction syntax before writing tags. Price the generation where applicable, wait for its result, and bring a separate WAV stem into the project. Generate only the lines that changed when the surrounding narration can be reused cleanly. If a good take is slightly long, remove excess silence first and use modest pitch-preserving retiming if needed.

For an energetic take, try a short hook, a curious question over the prompt and a pleased reaction on the result. When the selected ElevenLabs model supports audio tags, a direction such as `[excited] Meet the template!` or `[delighted] There’s the new palette!` can cue a change of tone. Listen for spoken tags, clipped words and incorrect brand pronunciation. Keep directions out of the captions. For a longer take, split at natural pauses and align each phrase with its action.

Check intelligibility with the music and effects active. Match neighbouring speech levels and leave peak headroom after the master gain. Verify that the video stays within any requested duration cap, the start and end play as intended, and the timeline remains editable. Hand back the project path, the runtime, and the timestamp of a revised section. State any verification you could not complete.

## Verify a visual intro revision

For local, single-timeline Filmora 14 projects with file-backed clips, run the following command from the skill directory. Set the boundary in seconds to the original first shot after the intro.

```sh
python3 scripts/check_intro.py "original.wfp" "revision.wfp" --intro-end 3.1
```

The check compares project duration and format, audio clip timing throughout, and video clip timing after the boundary. It also checks local media paths. It cannot verify the rendered effects, sound level or visible content. For a deliberate duration change or another project format, use the editor checks instead.

Play from frame zero and listen for the complete first phrase. Check the title during motion, its settled position and the first homepage frame. If the counter sticks or the same sound repeats at different playhead positions, compare the source audio and clip in-point before trimming anything. Reopen the saved revision when safe. Leave active exports and unsaved work undisturbed. If a render already exists, check its actual first and last frames, speech and runtime separately from the editable timeline.

## Marketplace walkthrough handoff

When a listing will feature the walkthrough, check that the skills and sample prompt shown in the recording match the installed buyer commands. Distinguish the original template from the personalized example in the voiceover. Give the listing writer the verified public walkthrough URL if available, plus the demonstrated commands and outcome. Keep the site preview URL separate. A local project or video file does not establish a public link. Use `framer-marketplace-listing` for requested listing edits when available.
