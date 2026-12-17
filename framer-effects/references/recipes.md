# Native motion recipes

## Hero entrance and in-frame cover zoom

- Animate the headline by character and supporting copy by word when that matches the reference. Stage the label with the text, then the media and decorative artwork in the requested order. Check the longest headline and the actual line breaks at each breakpoint.
- Reuse the Home text effect at the corresponding breakpoint when a detail page should match it. Keep the original CMS bindings. For a cover zoom, put the photo on an inset fill layer inside a clipped frame. Start around 105–110% scale and ease to the original crop over about a second. Keep the headline, contrast gradient, and frame outside that scale transform.
- Use Layer in View for below-the-fold section headings and individual cards. Stagger items that are visible together. Keep a long article body readable throughout the reveal.

## Layered entrances and late reveals

- For a subject entering in front of a wordmark, inspect the background with the subject hidden. Use a clean background, a separate wordmark and a masked foreground. If a roofline must stay still, isolate that edge from the moving figure. Replay the requested order on a fresh load and compare the last frame with the source.
- When an entrance appears too late, check the trigger layer’s resting bounds, ancestor clipping and inherited delays. Trigger from a stationary frame as it enters the viewport. Reduce travel or remove a second parent entrance before adjusting stagger. Check a short viewport, a direct anchor and a slow scroll.
- For a footer image rising from below the viewport, use a Scroll Variant triggered by the visible footer. Move only the clipped image into its final position. Keep the heading and action stationary. Check that the transition can finish before the page reaches its scroll limit.
- For a rolling counter, clip a column of numerals per digit to one text line. Offset each column by a whole number of line heights. Keep commas, units and suffixes still. Check the final value with a single accessible label, including after mobile line-height changes and with reduced motion.

## Following a CMS row

Attach the Follow cursor to the list on the page. Map each row wrapper to the corresponding photo variant and use a transparent rest state. Keep the moving photo clear of pointer targets. Let the full row control its highlight and the arrow inside its button. Keep the photo stack aligned with the CMS sort order and filters. Test fast movement across several rows, leaving the list and opening the correct detail page. Provide a visible touch layout that works without hovering.

## Clipped hover zoom and responsive photo steps

- For a card photo, clip the existing aspect-ratio frame and keep the caption and link stationary. Give a shared photo component a CMS-bound image property. Fill the frame in both axes. In its native Hover variant, scale only the centered image from 1 to 1.06 over 0.5 s. Clear conflicting opacity effects. Check that the crop returns on leave and that the image opens the correct record.
- For a row-driven photo, keep Mouse Enter, Tap and Mouse Leave targets in the same wide or compact variant group. Try two different rows in sequence after reloading Preview. Check for a jump in section height or an unexpected switch to the wide layout.

## Arrow, rolling link, phone button, and filled submit hover

- Use one Button with a native Hover gesture for each appearance. Keep the click target and label still. Inside a clipped icon frame, move the first arrow out in its direction and the second in from the opposite edge. For a northeast arrow of size d, move the first from (0, 0) to (d, −d) and the second from (−d, d) to (0, 0). For horizontal arrows use only the x axis. Reverse on leave. Follow the supplied colors or reveal black with white text.
- For a rolling label, pair each letter with a duplicate in a clipped cell. In Hover, move the original upward and bring the duplicate in from below. Stagger left to right and reverse on leave. Bind the accessible name to the full label once. If the custom label cannot be split natively, a single clipped pair can roll the whole label.
- For a rolling phone button, keep the hit area fixed and give both label copies identical typography and width within each breakpoint. Move the outgoing and incoming rows vertically by exactly the clip height with the same easing. Bind both handset copies to the same icon style when the icon should keep its colour, and check contrast on the rest and hover fills. Test hover, leave, and re-entry in interactive Preview.
- For a sliding fill, clip a full-size background behind the label. Animate its horizontal center from 50% to 150% so it clears any width. Match the fill and arrows with a 0.36 s tween, for example (0.22, 0.7, 0.24, 1). A filled Submit reveals white with matching colored text and border. Preserve the form’s native submit action, feedback states and keyboard focus. Test a Fit button and a Fill button.

## Opaque sliding mobile drawer

Keep the header’s height equal in both native variants. Put the drawer under the header inside an absolute, clipped frame. Keep the drawer content full height and animate the clip height between zero and the measured open height. Use the same easing in both directions. Keep the close-on-navigation action and disable pointer and keyboard access when closed. Check for page movement and any pale band behind the header in interactive Preview.

## Sequential FAQ and expanding layouts

Use Layer in View on each question instance with a short stagger from top to bottom. Keep the accordion interaction separate from the entrance. Apply Flow Effect to the stack containing the instances when expanding a row should animate surrounding items. Verify heading order, keyboard activation, and expanded copy at phone width.

## Ticker items and variant autoplay

- For continuous movement, apply Ticker to a clipped horizontal Stack and clear any previous Carousel effect. Preserve staggered heights with bottom alignment. For an edge-to-edge strip, remove the section’s side padding and the ticker’s width cap only. Use Fill width and keep the rest of the page constrained.
- For a draggable photo strip, try velocity 48 and hover speed 100% for uninterrupted playback. Check motion with the pointer stationary, the last-to-first gap and automatic movement after dragging. Use Carousel for discrete stops and a reading interval.

- In a native Ticker, keep the item order, separators, fade, and container. For editable text or logos, give each item Text and Image variants, bind Text and Logo Image, and keep a transparent root that fits the visible content.
- Where the design calls for autoplay in a native variant carousel, connect each variant to the next with a delayed On Appear interaction and link the last back to the first. Keep each breakpoint within its own set of variants. Preserve manual controls and slide links. Choose a dwell time that leaves the first slide readable after the hero entrance. Check a complete loop and navigation during the delay in Preview.
- For manual phone swipes, cancel the automatic advancement on those variants and keep the full-height swipe area free of links when the cards only select a slide. Check swipes from the center and edges, direction, and wraparound. Keep tablet and desktop behavior scoped to their own variants.
