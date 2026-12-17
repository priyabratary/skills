# Testing a scroll component

Use these checks for a page-wide wheel effect. Adapt the names and values to the product.

## What to measure

Start far enough from both ends of a tall page that the largest test gesture can finish. Wait for earlier motion to stop. Use the same viewport, input source, starting position and wheel delta each time. Record scroll position on animation frames. A screenshot or a synthetic event that skips the browser's native wheel behavior cannot verify the whole interaction.

| Change | Evidence |
| --- | --- |
| Intensity at a fixed distance | Compare elapsed time to reach 90% of the expected travel and the final displacement. For smoothing alone, the time changes and the endpoint stays approximately equal. |
| Distance at a fixed intensity | Measure final displacement. Avoid a page boundary that would clamp both trials. |
| Native, Smooth and reset | Verify native input, restoration of the last positive setting if supported, and reset to the configured initial value. Repeat with a non-default initial value. |
| Device threshold | Test just below, at and above the configured minimum. Compare the demo and installed asset separately if the demo opts into extra widths. |

For example, try a 500 px wheel delta at 1× distance with low and high intensity. Time each run to 450 px and compare the median of three runs. Record actual results and browser conditions. Timing varies by device.

## Interruptions

- Reverse direction during movement. Try a section link, keyboard scroll, scrollbar drag and focused form control mid-glide. A pending frame must release control when another input takes over.
- Check nested scrolling areas, horizontal gestures, browser zoom, touch input and reduced motion. Keep normal input available when smoothing is off. Recheck after a resize or motion preference change.
- Test pointer drag and arrow keys on the demo slider. Check its accessible value and reset control. Scroll all the way to the guide on a short viewport.
- Check shared layout navigation, Back and remounts. One gesture should produce the same travel after every visit. If an instance seems inactive, check the layer's visibility, actual scroll container, page height, width threshold and motion preference before changing the effect.
