---
name: framer
description: Build and review native Framer websites against Figma designs using Fit and Fill, responsive section spacing, a small type system, and reusable components with interactive variants.
---

# Native Framer websites

Use Framer’s canvas, Stacks, Grids, Text Styles, components, variants, forms, and built-in interactions. Keep the implementation native throughout. Exclude custom code, code components, code overrides, injected CSS or JavaScript, and embedded substitutes for native interactions.

For template handoff, use `framer-template-documentation` for editor guides and `framer-marketplace-listing` for public listing copy when available. Keep the same verified command names across both. A request to update documentation alone leaves the website and its interactions unchanged.

## Start from the design

When the user supplies Figma, inspect the actual frame at its design viewport. Record the content edges, column widths, text styles, line breaks, spacing, image crops, and component states. Match that frame. Use the defaults below for new designs, unspecified breakpoints, or an explicit request to change spacing. Preserve existing native components and variant connections when editing a site.

Define shared Color and Text Styles before building sections. Respect the project’s palette limit and reuse its shades in every state. When the brief calls for stock only, keep the approved photographs. Check the compressed image at its largest rendered crop and hover scale. Replace a soft source with a sharper original before compressing it again.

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

## Form confirmation pages

Create a native confirmation page and set the form’s On Success redirect to its route. Confirm the saved redirect at each breakpoint, and verify the return link and page layout in Preview. For a compact return link over a photo, group the label and decorative arrow in a single native link with an 8px gap and a 44px minimum target height. Keep the arrow in a fixed-size track inside the link component. Use the shared directional arrow motion. If the reference calls for a short nudge, move the arrow 4 px along each axis. Check hover on the label and mouse leave in interactive Preview.

For native date and time fields, set Icon Color on the inputs themselves. Use the same shared color style as the Select chevron when the form calls for matching indicators. Keep the date and time types and labels so the browser supplies its own controls. Check the icons, picker access, and validation with pointer, touch, and keyboard.

## Sequence a hero entrance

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

## Zoom a CMS photo inside a card

Use a [shared clipped photo component](references/native-patterns.md#zoom-and-rolling-arrow-on-linked-cms-cards). Bind the CMS photo on the instance and scale only the inner image on Hover. Keep the caption, corners, frame size and linked destination stable.

## Loop a photo strip continuously

Use a native Ticker for continuous motion. Use a Carousel for distinct slides with pauses. For a [full-width photo ticker](references/native-patterns.md#full-width-photo-ticker), remove the side padding and maximum width locally. Preserve the site's content limit elsewhere. Verify the loop and drag behavior in Preview.

## Offer text or a logo in a ticker

Use a native item component with Text and Image variants and two content controls for the label and logo. Keep the item background transparent and size it to fit its visible content. Give the image a fixed height and fit-to-image width. Replace text items in their existing ticker positions and preserve the ticker, separators, and fade. Test both variants on each breakpoint and restore the original content after checking.

## Sequence scroll reveals

Use a short native Text Effect on section headings and a Layer in View effect on each card. Let cards near each other start slightly apart and finish at full opacity. Time each card from its own viewport entry on mobile. Remove overlapping entrance effects on parent groups so the same content does not fade twice. Check a fresh Preview load at each breakpoint.

## Reuse sections on new pages

Point project skills to the linked component and its permanent source section. Verify those references when a temporary draft is removed. After copying a section, check the final parent widths, breakpoint variants, local interaction targets and button destinations.

For [native before-and-after photo tabs](references/native-patterns.md#responsive-native-before-and-after-photo-tabs), use Fill width and Fit Content height on the instance. Size the split photo with Fit Image so both halves stay visible. Check every mobile state for the selected tab and the action below it.

## Verify in Framer Preview

Compare rendered screenshots with the supplied Figma frame at the same viewport. Check text wraps, line heights, gutters, section edges, alignment, images and borders. Resize through desktop, tablet, phone, and between breakpoints. Try a longer label or field error and check that Fit-height content grows without clipping or horizontal scroll. Test button hover and return, keyboard activation, and three strokes → X → three strokes. Follow a menu link to a new page and use Back to check the closed state.

Use the companion `framer-effects` skill for the named effect catalog, motion recipes, and playback checks. See the [native Framer pattern library](references/native-patterns.md) for CMS layouts, plan-specific fallbacks, shared layout canvas sizing, and recolourable SVG artwork. The layout and sizing rules above govern new work.

## Maintain verified patterns

After a major Framer change, save the reusable technique, the conditions that make it work, and how it was verified. Put project-specific settings in the matching project skill. Keep this local skill and its authorized GitHub copy in sync. Use the relevant existing reference and keep routine cosmetic adjustments out of the skill unless they establish a reusable pattern.
