# Testing a scroll component

## Keep scrolling inside the component

Use a bounded, focusable overflow frame with an accessible label. Expose a Content slot for a taller stack. Test with a 900 px stack in a 420 px frame. Empty or short content must leave page input alone. Show setup help on the design canvas. Keep the demo controls separate from the installed product.

For an explicitly authorized code component, attach any wheel listener only to the component’s own scroll element. Change only its scrollTop. Avoid global input handlers, host scrolling APIs and event path scans. If a nested control needs protection, confirm the target is inside the viewport and stop at the viewport boundary. Cancel only a gesture this frame can actually consume. Release pending animation frames and local listeners when disabled or unmounted.

Before release, inspect the source and the resolved component version. In a browser, put two instances next to a normal page region. Verify independent travel, normal wheel input outside both, and browser handoff at each edge. Repeat with no overflow, a nested scroll box, form inputs and reduced motion. Compare saved code with the tested build. When replacing a former global effect, retire its empty installation layer, update setup instructions and check every copied URL. A successful build alone cannot establish Marketplace approval.

## What to measure

Start far enough from both ends of the scrollable frame that the largest test gesture can finish. Wait for earlier motion to stop. Use the same viewport, input source, starting position and wheel delta each time. Record the frame’s scrollTop and the page position separately on animation frames. A screenshot or a synthetic event that skips the browser's native wheel behavior cannot verify the whole interaction.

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
