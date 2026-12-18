---
name: framer
description: Build and review native Framer websites against Figma designs using Fit and Fill, responsive section spacing, a small type system, and reusable components with interactive variants.
---

# Native Framer websites

Use Framer’s canvas, Stacks, Grids, Text Styles, components, variants, forms, and built-in interactions. Keep the implementation native throughout. Exclude custom code, code components, code overrides, injected CSS or JavaScript, and embedded substitutes for native interactions.

For a standalone product intended to be copied into other projects, use `framer-component` when available for demo controls, installation checks and release preparation. Preserve native site layers and keep any explicit code exception scoped to the authorized product.

For template handoff, use `framer-template-documentation` for editor guides and `framer-marketplace-listing` for public listing copy when available. Keep the same verified command names across both. A request to update documentation alone leaves the website and its interactions unchanged.

## Start from the design

When the user supplies Figma, inspect the actual frame at its design viewport. Record the content edges, column widths, text styles, line breaks, spacing, image crops, and component states. Match that frame. Use the defaults below for new designs, unspecified breakpoints, or an explicit request to change spacing. Preserve existing native components and variant connections when editing a site.

Define shared Color and Text Styles before building sections. Respect the project’s palette limit and reuse its shades in every state. When the brief calls for stock only, keep the approved photographs. Check the compressed image at its largest rendered crop and hover scale. Replace a soft source with a sharper original before compressing it again.

Compress every raster image before use, including CMS covers, portraits and replacements. Use TinyPNG by default or the compressor the user requests. Start with the full-resolution original and compress once. Reuse that upload across placements. Check the image on its own before upload. A Figma frame export can include labels, controls or overlays. If it does, use the original image fill, restore its crop in a clipped native frame and rebuild the requested overlays as native layers.

Keep photo sources, licensing notes and placeholder status in the editing guide. Never add stock-photo notices, sourcing commentary or production notes to visitor-facing copy. Keep meaningful alt text. Avoid treating sample images as evidence of real client outcomes. Check the current services before choosing imagery and review both the main crop and the smallest preview at each breakpoint.

## Use three breakpoints

Use exactly Desktop, Tablet and Mobile on every page and shared layout template. Start at 1200, 810 and 390 px. Never add a fourth page or template breakpoint. To match a wider Figma frame, resize the Desktop preview to the design width. Check the narrow end of Desktop and the widths between breakpoints too.

When consolidating an existing site, inspect the extra breakpoint’s overrides first. Carry important differences into responsive stacks and image crops, then remove the redundant breakpoint. Verify content, CMS links, counter line heights, navigation and form redirects across all three sizes.

For site-wide fixed navigation, use one instance in the shared layout template, pinned to the top above the page placeholder. Keep the same horizontal content cap and gutters as the page. Reserve room under the header and set scroll margins to its closed height. Test an anchor link from a detail page and close the mobile menu after each link. Keep any explicitly approved third-party exception limited to its named project and device.

## Use Fit and Fill

Build the page as a vertical Stack. Put each major section in flow, with a Fill-width, Fit Content-height root. Inside it, center a Fill-width content Stack with a Max Width taken from the reference. This keeps the content edges aligned as the viewport grows. Size page layout, cards, controls, and text with Fit and Fill throughout.

| Layer | Width | Height |
|---|---|---|
| Page section or card | Fill its parent column | Fit Content, with padding on the root |
| Long heading or paragraph | Fill the reading column, with a Max Width where the reference wraps | Fit Content |
| Inline button, label or badge | Fit Content with horizontal padding. Use Fill for a full-row action. | Fit Content with vertical padding |
| Photo or video | Fill its column | Derive from the reference aspect ratio and set the focal point |
| Repeated cards in a row | Fill a Grid track | Let the longest content size the row. Stretch siblings if equal bottoms matter. |

Keep content in relative Stacks and Grids. When a row runs out of room, wrap it or switch to a column in reading order. Resolve a Fill child inside a Fit parent on the same axis by giving the parent an available width or making the child intrinsic. Use a Max Width for readable lines and a Min Height only when a control needs a larger hit area. Keep fixed width and height off layout layers.

Reserve Absolute for genuine overlaps, such as a badge on a photo, the moving fill inside a button, or crossfading artwork. Give the parent an in-flow child or aspect ratio that establishes its height. Anchor the overlay inside that parent and check its position at the narrowest width. An empty column in an editorial layout can be a Grid track.

## Give each section room

Use **4, 8, 16, 32, 64, and 128 px** for positive layout gaps and padding. Touching surfaces may sit flush. Apply the same section rules as the Figma Whitespace skill.

| Relationship | Desktop | Phone |
|---|---:|---:|
| Each major section’s top padding **and** bottom padding | 128 px per edge | 64 px per edge |
| Section introduction to its grid, media, or form | 64 px | 32 px |
| Heading to its supporting paragraph | 16 px | 16 px |
| Text group to its action | 32 px | 32 px |
| Field label to control, or image to caption | 8 px | 8 px |
| Closely paired marks or a continuous gallery seam | 4 px | 4 px |

Set the outer page Stack gap to **0** when sections own both edges. Two adjacent major sections then have 256 px between their content on desktop or 128 px on phone. Keep each inset inside its section background. On tablet, retain desktop padding while columns hold, then move to 64 px per edge when the layout stacks. A 16 px side inset is a starting point on narrow phones. Keep full-bleed media flush where the design shows it. An attached logo strip or gallery row can belong to the preceding section. Inspect scroll reveals in Preview before treating empty space in a full-page capture as padding.

## Keep the type system small

Create only the Text Styles used on the page. Use one H1 for the page title, H2 for major sections, and H3 or H4 for actual nested headings. Use paragraph styles for supporting text. Choose the semantic tag independently of its visual size. Reuse each style across sections and set its responsive values in the style.

When there is no supplied type spec, use these starting values. Heading entries show **size / line height** in px. Paragraph sizes are the requested four styles. Line height is a text metric, independent of the gap scale.

| Style | Desktop | Phone | Typical use |
|---|---:|---:|---|
| H1 | 64 / 68 | 40 / 44 | Page title |
| H2 | 48 / 56 | 32 / 38 | Section title |
| H3 | 32 / 40 | 24 / 30 | Subsection |
| H4 | 24 / 30 | 20 / 26 | Nested title |
| P Lead | 20 / 30 | 20 / 30 | Introduction |
| P | 16 / 24 | 16 / 24 | Reading copy and fields |
| P Small | 14 / 20 | 14 / 20 | Captions and secondary details |
| P XS | 12 / 16 | 12 / 16 | Short metadata |

Fit the text box to its content. Match the font first, then the column width, size, and line height. Check the longest heading over two or three lines, including descenders and accents. Check a real multi-line paragraph at phone width before adjusting leading. Add space between the heading and its paragraph with their parent Stack gap.

The references illustrate different uses of leading. Each pair below is a sample from the template’s desktop styles at a 1440 px viewport.

| Reference | Size / line height | What to carry forward |
|---|---|---|
| [REC](https://rec.framer.photos/) | Statement 40 / 40 | Keep the two-line statement compact and leave the adjacent column open. |
| [Nubo](https://nubo.framer.website/) | Hero 110 / 114.4 | A large product headline can use tight leading. Its phone version opens to 52 / 57.2. |
| [Bookliva](https://bookliva.framer.website/) | Hero introduction 20 / 36 | Give an editorial introduction room to read. On phone the reference uses 16 / 24. |
| [Glasco](https://glasco.framer.website/) | About paragraph 16 / 28 | An open reading column can carry more leading than a compact field label. |
| [Consultive](https://consultive.framer.website/) | Hero 91 / 100 | Hold the headline together while leaving a separate gap before the introduction. |
| [LocalWire](https://localwire.framer.website/) | Hero lettering 72 / 72 | Stacked uppercase words can sit close while the service claims form a separate group. |
| [Talkee](https://talkee.framer.website/?via=pixsellz) | Course description 20 / 28 | Short, comparable descriptions can share a compact paragraph style. |
| [Velora](https://velora-template.framer.website/) | Hero introduction 16 / 22.4 | Let the position of the reading column supply the surrounding whitespace. |

## Build with components and variants

Build the header, footer, buttons, forms, and repeated UI as native components. Compose pages from their instances. Expose content that varies, such as labels, links, images, and icons, through instance properties. Represent appearance and interactive states with variants. Keep component names and layer identities consistent across states so native transitions interpolate. Edit the shared source when a change should reach every instance.

**One Button component.** Use one shared visual Button across the site. Put Primary, Secondary, and Submit appearances in the same family, with Default and Hover states and any needed pressed, disabled, or form states. Size with Fit Content and padding, or Fill for a full-width instance. Expose Label, optional Icon, and the appropriate action. Use one interactive target per instance. A navigation action owns a link. A submit action uses Framer’s native form submit control and its submission states. Reuse the same Form component wherever that form appears.

- **Arrow button.** Keep the label still. Clip two matching arrows in one icon window. Move the original out in its pointing direction as its replacement enters from the opposite side. Reveal black with white text on hover unless a reference specifies other colors. Reverse on leave.
- **Sliding fill.** Move a full-size background layer one button width to the right. Use [the same motion across button variants](references/native-patterns.md#shared-button-with-a-sliding-fill) and preserve the existing form’s submit instance and feedback states.
- **Phone button.** Keep the rest and hover number at the same font size, line height, and width within each breakpoint. Roll both copies by the mask height on the vertical axis, and use one shared icon color across states when the design calls for it.
- **Filled submit.** Slide the colored fill out to the right, revealing white with matching colored text and border. Return the fill on mouse leave. Preserve keyboard activation and the native submit behavior.
- **Navigation link.** Clip each visual letter pair, roll the original up and bring its duplicate in from below, staggered left to right. Reverse on leave. Keep one accessible link with the complete label.

**Three-line hamburger to X.** Put three strokes in a compact vertical Stack inside the header’s toggle. Create Closed and Open variants with the same three layers. In Open, translate the top stroke down and the bottom stroke up by one stroke thickness plus the gap. Rotate them +45° and −45° about their centers and fade the middle stroke to zero. Reverse the transition on close. Bind the icon and menu panel to the same state. Keep the toggle in place, label its action, and provide a visible keyboard focus state. Closed links must leave the tab order. Set Closed as the initial state on every route. When a link is activated, reset the shared header and any dropdown before following the destination, including with a persistent header.

### Keep photo steps responsive

Use [responsive photo steps](references/native-patterns.md#responsive-photo-steps-and-cms-links) when several rows control one photo. Keep Mouse Enter, Tap and Mouse Leave in the active breakpoint’s variant group. Test consecutive rows on both wide and compact layouts.

## Rename a project brand

For an existing project-wide rename, use Framer MCP when connected. Check the project title, site and page metadata, the shared layout's Navigation and Footer, component defaults and overrides, CMS field labels and values, and the project’s editor guides and skills. Use native text replacement to preserve formatting and recheck any breakpoint with its own copy. Inspect guide screenshots and optional logo artwork for text baked into the images. Regenerate guide cover previews from the updated guide frames where possible. Use the existing business address until an updated contact destination is confirmed.

## Centered navigation

Center a desktop link group in the viewport with equal Fill stacks on both sides. Align the brand to Start and the actions to End. Use the same minimum width on both stacks, sized for the wider group. Give the center links Fill width, a design-specific maximum and Space Between. Allow for the outer padding and two column gaps at the narrowest desktop width. Check the midpoint in both initial and scrolled states. Reset side minimums to zero in compact variants and verify the logo, toggle and open menu order.

## Full-width compact menus and rolling phone numbers

For a full-width mobile menu, remove horizontal padding on the fixed wrapper and shared header in both the initial and scrolled states. Give the compact navigation Fill width and put the inset on its own content. Check the open panel against both viewport edges. Start closed and reset the menu on logo, section, phone and page taps.

For a phone link with the same roll as the navigation, use a single accessible tel link around the icon and a native Default/Hover component. Bind both copies of each digit to the same editable value. Clip each column to one line, move its inner stack upward by the line height on hover and copy the navigation stagger. Check that the component background is transparent and the visible number, accessible name and dial destination agree.

## Form confirmation pages

Create a native confirmation page and set the form’s On Success redirect to its route. Confirm the saved redirect at each breakpoint, and verify the return link and page layout in Preview. For a compact return link over a photo, group the label and decorative arrow in a single native link with an 8px gap and a 44px minimum target height. Keep the arrow in a fixed-size track inside the link component. Use the shared directional arrow motion. If the reference calls for a short nudge, move the arrow 4 px along each axis. Check hover on the label and mouse leave in interactive Preview.

For native date and time fields, set Icon Color on the inputs themselves. Use the same shared color style as the Select chevron when the form calls for matching indicators. Keep the date and time types and labels so the browser supplies its own controls. Check the icons, picker access, and validation with pointer, touch, and keyboard.

## Sequence a hero entrance

When a subject should enter after a wordmark, check every copy of the photo for that subject. Start with a clean crop of the same photograph. If a foreground object should arrive first and stay still, isolate it with its own native mask above the moving subject. Keep the wordmark between the full photo and the masked subject. Give both copies the same native Appear delay, duration, easing and offset at each breakpoint. Use smaller offsets on narrow screens. Keep navigation usable throughout.

Verify the opening with the subject hidden, then replay from a fresh load in Preview. Check for an early silhouette, double edges or movement in the stationary foreground. Compare the settled section with its original screenshot and confirm the text and photo bounds at each breakpoint.

Use the existing paragraph layer’s native Text Effect with On Appear and Per Word. For a subtle 3D fade, start at zero opacity, with a small vertical offset and X-axis tilt. Use a short ease-out and stagger the words. Start the decorative layer’s native Appear effect just after the last word settles. When a positioned image should pop in place, leave the breakpoint positioning on the outer frame and animate scale and opacity on an inset artwork layer. This keeps the image centered while it scales. Replay from a fresh load in Preview at each breakpoint to check the order and final layout.

For a CMS detail page that should match Home's entrance, copy the native text effect from the corresponding Home layer at each breakpoint. Preserve text and image bindings. Keep the cover frame clipped and animate the photo on an absolute child so the headline, contrast overlay, and cover dimensions stay steady. Compare the settled crop on multiple CMS records and check the entrance in interactive Preview.

## Autoplay a carousel built with variants

At breakpoints where autoplay is requested, set each slide variant's native On Appear interaction to switch to the next slide after a delay. Link the last slide back to the first and keep each breakpoint's cycle within its own variant group. Give the first slide time to settle after any hero entrance. Keep the existing click and tap interactions. Use the native swipe zones for a manual Phone variant and leave its delayed actions empty. Verify the saved variant targets, then check a full cycle and manual navigation in Preview.

## Animate accordion entrances

For a top-to-bottom FAQ reveal, add native Layer in View effects to the existing question instances. Give successive rows short staggered delays and keep the effect from replaying when users scroll back. Check pointer and keyboard activation and answer wrapping on Phone.

## Share header and footer controls across breakpoints

Expose editable content as native variables on the existing header or footer component. Set instance values on Desktop in the shared layout and leave the Tablet and Phone instances to inherit them with their own variant selections. Inspect link wrappers inside every component variant, since an existing fixed link can shadow a binding from the primary variant. Bind menu labels to visible text and accessible link labels, and preserve the mobile drawer's close-on-link action. For a rolling label built from separate letter layers, map the original label to its individual letters and send custom text to the first clipping layer so it rolls as a whole. Bind portrait image variables to the existing fills. Test a temporary label change and image swap across breakpoints, then restore the original content.

## Link repeated CMS cards to their detail pages

On the repeated card wrapper, use the CMS detail page and bind the slug from the Collection List that supplies the card's title and image. On a detail page, keep the current item's slug for the exclusion filter and use each related card's own list slug for its link. Verify the resolved URLs on the archive, featured cards, and related cards. On the published site, click the card action and confirm that the destination title matches the card.

For [paired CMS rows and photos](references/native-patterns.md#responsive-photo-steps-and-cms-links), keep the source, order, filters and offset in sync. For a curated Next card, bind the title, image and slug through the same reference to another record. Check the final link in the sequence.

When a design needs a specific title to fill the width of a CMS row, show the fitted text only while the title matches the reference. Use the inverse visibility condition on an in-flow CMS title for renamed items. Keep the row proportional and let the fallback wrap. Bind the link wrapper’s accessible name to the current title and its destination to the same item’s slug. In Preview, check the link by name in the accessibility tree and open it to verify the destination. A visible fitted label can otherwise leave a link announced only by its URL.

## Keep a CMS photo reveal steady

For a full-width treatment list, use one repeated link and one reusable row component. Bind its title, image, category and summary to that item. Keep the fitted name in flow at zero opacity during Hover and Pressed. Pin the photograph and captions absolutely and disable pointer events on these decorative layers. Use a short fade and a small caption translation. Keep the row dimensions, padding and image scale identical across all states. Adding height on hover can move the link boundary under a stationary pointer and repeatedly switch the active row.

Assign a native Follow cursor to the repeated link on the page. A transparent arrow component centered with a negative half-height vertical offset tracks the pointer. Use a normal touch link with a pressed state on phones. Test both directions of travel, particularly between the shortest and tallest rows. Confirm the next section stays in place.

With fitted Anton headings, measure the visible letter edges as well as the frame width. Tune Fit scale and horizontal transform origin on each label to account for the font’s side bearings. Keep the same correction at smaller widths and inspect a screenshot at each breakpoint. Verify a new or changed CMS name appears only once.

For a shallow full-width crop, multiply the largest display width by the target pixel density to determine the source width. A 4096 px WebP at quality 88 with Baoyu worked for a wide treatment banner. Compare compressors using the same original. Keep the photo at scale 1, set each CMS focal point and check the treatment area at display size. Use Preview’s Reload button if an earlier image or interaction persists.

## Follow the pointer with a CMS photo

For a service list with a moving photo, assign a native Follow cursor to the list on the page. Give it a transparent Rest variant and one variant for each featured item. Set each page-level row wrapper to the matching cursor variant. Keep the link, highlight and arrow inside the row component. Check the effect in Preview because a cursor assigned only inside a nested component can fail to switch.

Clip a vertical CMS photo stack inside a portrait frame. Move the stack by one photo height per item and keep the list order in sync with the links. Disable pointer events on the decorative layers. On touch layouts, show a photo in the layout and keep the links available without hover.

For an edge-to-edge sweep, let the link fill the section and cap the width of its inner content. Use the whole row’s Hover variant to drive the shared Button’s active state. Move the outgoing arrow one icon width in its pointing direction and bring the duplicate in from the opposite side. Verify all photos, click through the portrait, and check that the arrow and highlight reset on exit.

## Zoom a CMS photo inside a card

Use a [shared clipped photo component](references/native-patterns.md#zoom-and-rolling-arrow-on-linked-cms-cards). Bind the CMS photo on the instance and scale only the inner image on Hover. Keep the caption, corners, frame size and linked destination stable.

## Loop a photo strip continuously

Use a native Ticker for continuous motion. Use a Carousel for distinct slides with pauses. For a [full-width photo ticker](references/native-patterns.md#full-width-photo-ticker), remove the side padding and maximum width locally. Preserve the site's content limit elsewhere. Verify the loop and drag behavior in Preview.

## Offer text or a logo in a ticker

Use a native item component with Text and Image variants and two content controls for the label and logo. Keep the item background transparent and size it to fit its visible content. Give the image a fixed height and fit-to-image width. Replace text items in their existing ticker positions and preserve the ticker, separators, and fade. Test both variants on each breakpoint and restore the original content after checking.

For directional controls, put the Ticker in a native component with Left and Right variants. Change only the ticker direction and the button targets. Place both arrows outside the moving row. Keep each pair of targets within its responsive layout and check both directions and the loop in Preview.

## Roll figures into view

For an odometer effect, put a separate Fit Content text column for each digit in a bottom-aligned horizontal stack. Clip the stack to one line. Use one numeral per line from zero to the final digit, cycling through nine back to zero for a rolling zero. Leave punctuation and suffixes still. Allow space for the widest numeral. Give the row an accessible label with the complete value and hide the individual columns from assistive technology.

Use a native Layer in View entrance on each column with opacity 1 and a positive Y offset equal to the number of steps times the line height. Stagger columns from left to right. Match the text style and page breakpoint thresholds, then set the clipping height and Y offsets at each breakpoint. Check a fresh scroll in Preview, including the comma clearance and settled values.

## Keep scrolling local

Preserve native page scrolling for shared layouts, anchors and section effects. Use a bounded overflow frame for independently scrolling content. For an explicitly authorized scroll component, connect its content inside that frame. Avoid invisible page-wide input handlers. Test wheel input inside and outside the frame, both edges, nested controls, keyboard and touch. Check that the fixed header and anchor offsets still work.

## Sequence scroll reveals

Use a short native Text Effect on section headings and a Layer in View effect on each card. Let cards near each other start slightly apart and finish at full opacity. Time each card from its own viewport entry on mobile. Remove overlapping entrance effects on parent groups so the same content does not fade twice. Check a fresh Preview load at each breakpoint.

For a layered hero, use Scroll Speed on the background wordmark and keep the worker or other foreground subject aligned with its mask. Framer stores speed as a percentage. A speed of 86 moves the layer 86 px for every 100 px of scrolling. Check the result in Preview, reduce the difference on tablet, and disable it on phone when space is tight.

For a photo that settles as it enters, use a native Layer in View Scroll Transform on the image inside its clipped frame. Ease from about 1.08–1.10 scale to 1 on desktop. On phone try 1.045 to 1. Keep the caption outside the transform and put the hover zoom on a separate inner layer. Verify the resting crop, hover, and reverse scroll. Leave Replay off for timed reveals and check the reduced motion setting.

For an image that rises from below a clipped footer, trigger a Scroll Variant on the stationary footer instance. Match each responsive resting state to an entrance variant with only the image below the frame. Use a spring on that image and keep the CTA and navigation still. A Layer in View effect on an image that starts completely offscreen can miss its trigger. In Preview, verify the image appears at the end of a short viewport and stays visible after a return scroll.

## Reuse sections on new pages

Point project skills to the linked component and its permanent source section. Verify those references when a temporary draft is removed. After copying a section, check the final parent widths, breakpoint variants, local interaction targets and button destinations.

For [native before-and-after photo tabs](references/native-patterns.md#responsive-native-before-and-after-photo-tabs), use Fill width and Fit Content height on the instance. Size the split photo with Fit Image so both halves stay visible. Check every mobile state for the selected tab and the action below it.

For a [selectable comparison gallery](references/native-patterns.md#selectable-comparison-gallery), expose numbered Before and After image fields on the gallery instance. Keep these names in the editor. When the reference uses a drag handle and side previews, leave out separate text buttons, captions and their spacing. Each preview selects a different pair and resets the split. Keep native-only as the default. Any exception applies only to the project and slider the user explicitly approved.

## Align corners across variants

When asked to match button corners, read the primary filled button’s radius. Apply it to the visible frame of each inset photo, card, panel and framed control. Clip a zooming photo on its stationary parent. Check the hover pair and any explicit breakpoint overrides after changing the source. Preserve flush section edges, custom silhouettes, brand artwork and decorative dots. Verify resolved values and rendered pages at all three breakpoints.

For a caption that meets the next section, keep the exposed top corners rounded and set both lower radii to zero. Match the background below and check for a seam at each width after the image reveal settles.

## Reuse a booking form on CMS detail pages

Use display variants on the same native form. Keep the submit connection, states and success redirect. Bind a hidden service input through a component variable to the current CMS title. Hide irrelevant fields and clear required validation for those fields only in the new variants. Link each local action to the current CMS slug and named section. Verify the anchor in Preview. Check computed heading tags again after applying a text preset and preview the longest CMS title.

## Present a project comparison

Use [paired project photos](references/native-patterns.md#before-and-after-on-a-project-page) for an optional comparison on a project detail template. Preserve the existing CMS structure and keep the finished gallery independent.

## Verify in Framer Preview

Compare rendered screenshots with the supplied Figma frame at the same viewport. Check text wraps, line heights, gutters, section edges, alignment, images and borders. Resize through desktop, tablet, phone, and between breakpoints. Try a longer label or field error and check that Fit-height content grows without clipping or horizontal scroll. Test button hover and return, keyboard activation, and three strokes → X → three strokes. Follow a menu link to a new page and use Back to check the closed state.

Use the companion `framer-effects` skill for the named effect catalog, motion recipes, and playback checks. See the [native Framer pattern library](references/native-patterns.md) for CMS layouts, plan-specific fallbacks, shared layout canvas sizing, and recolourable SVG artwork. The layout and sizing rules above govern new work.

## Maintain verified patterns

After a major Framer change, save the reusable technique, the conditions that make it work, and how it was verified. Put project-specific settings in the matching project skill. Keep this local skill and its authorized GitHub copy in sync. Use the relevant existing reference and keep routine cosmetic adjustments out of the skill unless they establish a reusable pattern.
