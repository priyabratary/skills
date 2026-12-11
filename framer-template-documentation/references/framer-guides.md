# Framer guide layout and screenshots

Read this when creating or revising the visual documentation in a Framer template.

## Discover what the buyer will edit

- List the web pages and design pages. Documentation boards often appear under Pages → Design and do not have web routes. Inspect existing guides before creating any new design pages. A draft Design System and an off-page Quick Start frame can carry their own documentation.
- Read the adjacent live page, shared layout, and components. Record the labels buyers see in Pages, Layers, Style, Assets, CMS, and Settings. Verify current button destinations and the owning CMS fields. Inspect existing guides for references to superseded components, incorrect colors, outdated fields or skill counts.
- Note where the same content is reused. Examples include one rate field used in Home and on a service page, one shared navigation across every page, and a category or feature flag that drives a listing. Explain which editor surface controls an individual record and which controls the shared layout.
- When reference projects are available, inspect both their guide structure and an illustrated section at readable size. For example, borrow a two-column prompt library from one and contextual editor screenshots from another. Apply the destination template's look and wording.

## 01 – User Guide

Use a clear title and one sentence about the scope. Add an editing map or quick index when there are many sections. For each workflow, name its destination using the actual Framer UI path, give numbered actions, show the relevant editor controls, and explain what to check in Preview.

| Topic | Guide should explain |
| --- | --- |
| Brand and theme | Named styles in Assets, typography, how shared styles cascade, and the Design System location |
| Shared layout | How to open the assigned template, edit Navigation and Footer, and check the result on Home and an inner page |
| Home and interactions | Where each section lives, instance controls versus main components, responsive overrides, active states and links |
| Services or equivalent | Where to open a record, which fields populate cards and the masthead, where the price comes from, and what belongs to the shared detail template |
| Journal or blog | Archive and featured controls, article metadata and body fields, and the shared article template or related-content section |
| Inner header | Page-specific masthead content, shared masthead structure in a collection template, and shared site navigation |
| Forms and booking | Inputs, approved recipient or integration, validation and booking destinations. Use an approved test destination for submissions |
| New standalone page | Add page under Pages, unique path, draft, shared layout, native heading and content, metadata, alt text, and preview |
| Before launch | Desktop, Tablet and Phone, links, keyboard behavior, form states, sample content and metadata |

Apply the relevant rows to the target. An optional feature can be omitted when the template has no corresponding page or workflow.

If the shared header offers text and image logos, show both choices on the owning Navigation instance. Document the current mode selector, text and image fields, accessible link label, and preview checks for mobile and inner pages. Capture the real controls together. Identify a separate footer wordmark when buyers edit it in a different place.

## Capture real editing controls

1. Use the editor for screenshots of Style controls, CMS fields, Layout Template, and Pages. Open or select the exact target first. A Framer rendered node or Preview image can accompany steps about the final layout.
2. Move the pointer into an inert region outside the planned image. Allow any cursor animation, glow or tooltip to clear. Take a fresh capture and inspect it. Crop away the pointer, unrelated tabs, notes, side panels and unused canvas. Keep the control name, selected content, and enough context to locate it.
3. Check the cropped image at its intended size. Labels, selection outline, controls and key values should be readable. Capture focused examples such as the slide inspector, an open CMS item, a field list, the article editor, and the Pages panel. Avoid capturing credentials or unrelated private content.
4. Upload verified captures into the target project as ordinary image assets. Use durable asset references in the guide, attach useful alt text, and keep the caption adjacent. A native editor capture should look like the actual editor at the time of capture.
5. Reopen or render the guide and check the embedded image again. The source crop and the resulting frame fit can differ. Recapture if a cursor or tooltip is visible.

A Framer on-demand render is useful for checking editable guide boards. An off-page frame outside a breakpoint can be unavailable to the renderer. Use an editor-window capture to inspect that frame. Use temporary files for intermediate captures and cropping.

## Theme and related documentation

- Make each Quick Start screenshot part of its matching guide card. Give the screenshot fill width inside that card so added images cannot squeeze sibling text. Check title wrapping and image legibility at the smallest board width.
- Show linked component instances in the design-system gallery for reusable elements such as buttons, cards, and FAQ rows. For full-width sections, pair a labelled preview with its editable source. Keep captions short and tell Agent to reuse actual components and section layers.

- Check real site sections as well as named styles. An old guide may use a token whose value no longer matches the site's visible palette. Replace guide accents, chips, tinted panels, borders, illustrations, cover thumbnails and Quick Start accents as needed. If the owner asks to remove a color from the docs, scan both guide attributes and images.
- Prefer existing project color styles. If the current design relies on a literal color, keep the existing style references intact and reuse that value or add a named style when it improves maintenance. Scope guide recolors to documentation and any authorized design-system examples.
- Keep shared documentation aligned across the cover, User Guide, Agent Guide, and Quick Start. When a count is shown, derive it from the installed skills. Regenerate stale guide preview images after editing the real covers. Preserve an existing off-canvas Quick Start board that still helps buyers.
- Use short captions, restrained branding and real UI labels. Group copyable prompts by task. Let template coverage determine the number of cards and screenshots.
