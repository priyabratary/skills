---
name: framer
description: Build and review native Framer websites against Figma designs using Fit and Fill, responsive section spacing, a small type system, and reusable components with interactive variants.
---

# Native Framer websites

Use Framer’s canvas, Stacks, Grids, Text Styles, components, variants, forms, and built-in interactions. Keep the implementation native throughout. Exclude custom code, code components, code overrides, injected CSS or JavaScript, and embedded substitutes for native interactions.

## Start from the design

When the user supplies Figma, inspect the actual frame at its design viewport. Record the content edges, column widths, text styles, line breaks, spacing, image crops, and component states. Match that frame. Use the defaults below for new designs, unspecified breakpoints, or an explicit request to change spacing. Preserve existing native components and variant connections when editing a site.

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

- **Arrow button.** On hover, use a black background and white text and move the arrow in the direction it points. Reverse on leave. Keep label and target bounds stable.
- **Filled submit.** Slide the colored fill out to the right, revealing white with matching colored text and border. Return the fill on mouse leave. Preserve keyboard activation and the native submit behavior.
- **Navigation link.** Clip each visual letter pair, roll the original up and bring its duplicate in from below, staggered left to right. Reverse on leave. Keep one accessible link with the complete label.

**Three-line hamburger to X.** Put three strokes in a compact vertical Stack inside the header’s toggle. Create Closed and Open variants with the same three layers. In Open, translate the top stroke down and the bottom stroke up by one stroke thickness plus the gap. Rotate them +45° and −45° about their centers and fade the middle stroke to zero. Reverse the transition on close. Bind the icon and menu panel to the same state. Keep the toggle in place, label its action, and provide a visible keyboard focus state. Closed links must leave the tab order. Set Closed as the initial state on every route. When a link is activated, reset the shared header and any dropdown before following the destination, including with a persistent header.

## Verify in Framer Preview

Compare rendered screenshots with the supplied Figma frame at the same viewport. Check text wraps, line heights, gutters, section edges, alignment, images and borders. Resize through desktop, tablet, phone, and between breakpoints. Try a longer label or field error and check that Fit-height content grows without clipping or horizontal scroll. Test button hover and return, keyboard activation, and three strokes → X → three strokes. Follow a menu link to a new page and use Back to check the closed state.
