# Native motion recipes

## Hero entrance and in-frame cover zoom

- Animate the headline by character and supporting copy by word when that matches the reference. Stage the label with the text, then the media and decorative artwork in the requested order. Check the longest headline and the actual line breaks at each breakpoint.
- Reuse the Home text effect at the corresponding breakpoint when a detail page should match it. Keep the original CMS bindings. For a cover zoom, put the photo on an inset fill layer inside a clipped frame. Start around 105–110% scale and ease to the original crop over about a second. Keep the headline, contrast gradient, and frame outside that scale transform.
- Use Layer in View for below-the-fold section headings and individual cards. Stagger items that are visible together. Keep a long article body readable throughout the reveal.

## Arrow, rolling link, phone button, and filled submit hover

- Keep the click target and label still. For an up-right arrow, shift the arrow right and upward inside its own track. On hover, use the reference colors or black with white text when that is the project default.
- For a rolling label, pair each letter with a duplicate in a clipped cell. In Hover, move the original upward and bring the duplicate in from below. Stagger left to right and reverse on leave. Bind the accessible name to the full label once. If the custom label cannot be split natively, a single clipped pair can roll the whole label.
- For a rolling phone button, keep the hit area fixed and give both label copies identical typography and width within each breakpoint. Move the outgoing and incoming rows vertically by exactly the clip height with the same easing. Bind both handset copies to the same icon style when the icon should keep its colour, and check contrast on the rest and hover fills. Test hover, leave, and re-entry in interactive Preview.
- For a sliding form button, move the fill layer right in Hover and bring it back on leave. Keep the native Submit control, form states, focus, and action bounds.

## Opaque sliding mobile drawer

Keep the header’s height equal in both native variants. Put the drawer under the header inside an absolute, clipped frame. Keep the drawer content full height and animate the clip height between zero and the measured open height. Use the same easing in both directions. Keep the close-on-navigation action and disable pointer and keyboard access when closed. Check for page movement and any pale band behind the header in interactive Preview.

## Sequential FAQ and expanding layouts

Use Layer in View on each question instance with a short stagger from top to bottom. Keep the accordion interaction separate from the entrance. Apply Flow Effect to the stack containing the instances when expanding a row should animate surrounding items. Verify heading order, keyboard activation, and expanded copy at phone width.

## Ticker items and variant autoplay

- In a native Ticker, keep the item order, separators, fade, and container. For editable text or logos, give each item Text and Image variants, bind Text and Logo Image, and keep a transparent root that fits the visible content.
- Where the design calls for autoplay in a native variant carousel, connect each variant to the next with a delayed On Appear interaction and link the last back to the first. Keep each breakpoint within its own set of variants. Preserve manual controls and slide links. Choose a dwell time that leaves the first slide readable after the hero entrance. Check a complete loop and navigation during the delay in Preview.
- For manual phone swipes, cancel the automatic advancement on those variants and keep the full-height swipe area free of links when the cards only select a slide. Check swipes from the center and edges, direction, and wraparound. Keep tablet and desktop behavior scoped to their own variants.
