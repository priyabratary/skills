---
name: figma-whitespace
description: Apply or audit visual hierarchy and negative space in Figma using a six-step spacing scale of 4, 8, 16, 32, 64, and 128 px.
---

# Figma whitespace

Start with the selected design. Identify the first thing the eye should land on, the next action, and the items that must read together. Mark the content edges, repeated gaps, and any deliberately open column. Use the existing content, type, imagery, components and reading order.

## Give every major section room

For a new page or a request for more whitespace, start with the outer section frames. Walk the full page in order, including the first hero and the closing call to action. Identify each change of subject, such as services, work, pricing, testimonials and FAQ.

| Relationship | Desktop | Phone |
|---|---:|---:|
| Top and bottom inset of each major content section, per edge | 128 | 64 |
| Section heading group to the grid, form or media it introduces | 64 | 32 |
| Heading to supporting copy within that group | 16 | 16 |

Give each section its own top and bottom inset. Two successive major sections can therefore have **256 px** of content-to-content separation on desktop (128 + 128) and **128 px** on phone (64 + 64). These totals come from the existing six tokens. Set the page stack gap to zero for those adjacent frames. With a colored band, keep each inset inside its own background. Confirm the actual distance from the previous content edge to the next heading group.

Use the roomy defaults wherever the current section is cramped. Keep a larger intentional pause already present in the reference. Use a smaller boundary for a continuation within the same subject, such as an attached logo strip or the second row of a gallery. A full-bleed image can meet a section edge, with the inset on the adjacent text. On tablet, keep 128 per edge while the desktop composition holds, then use 64 when the layout stacks. For an exact reproduction, the supplied frame takes precedence.

## Choose space by relationship

| px | Use when |
|---:|---|
| 4 | Two marks form a single unit, such as a value and its unit, or the seam in a continuous photo grid. |
| 8 | A caption belongs to an image, an icon to a label, or helper text to a field. |
| 16 | A heading leads into supporting copy, fields repeat, or a compact card needs an inset. |
| 32 | A text group leads to its action, a card needs a generous inset, or distinct groups share one section. |
| 64 | A section introduction hands off to a grid, a proof group gives way to hero media, or two substantial columns need separation. |
| 128 | A new chapter needs a clear pause, or a single focal element needs a broad field around it. |

Use only these six values for positive, fixed layout gaps and padding when creating or normalizing a design. Flush edges may meet. For an exact-match request, inspect the approved frame at its design width and preserve its measured spacing. In an audit, report differences and suggested tokens. With a screenshot alone, use a known viewport to calibrate measurements or label them as estimates.

## Compose the page

- Keep a heading closer to its own copy than to the previous section. As a starting point, move up one step when crossing a group boundary. If two values could fit, choose the smaller for a continuous task and the larger for a change of subject.
- For a service form, keep label and control together at 8, repeat fields at 16, and separate the action group at 32. For a gallery, 4 between images and 8 below an image can coexist with 64 between project groups. Give both sequences a visible beginning and end.
- Preserve editorial whitespace through column width, alignment and empty grid tracks. A blank side of a composition can grow with the viewport. Keep compact pricing, proof and data groups close inside a roomier section.
- Within one section, give each gap one owner. For example, a 64 px heading-to-grid gap belongs to their parent stack. Inspect sticky sequences and scroll reveals in their active state before interpreting a blank screenshot region as intentional padding.

## Apply in Figma

Measure layer bounds and Auto Layout settings. Put sibling gaps on their parent and edge insets on their container. Bind matching Number variables from the design system. If applying the scale and variables are missing, create the missing values as space/4 through space/128. Use nested Auto Layout for different relationships, Hug for text height and Fill where available width should flex. Apply repeated fixes at the shared component or layout level.

Use the supplied mobile frame when available. Otherwise stack columns in reading order, bring captions with their media, and reduce outer spacing first. Try 128 → 64 for a chapter, 64 → 32 for a content-to-media gap, and 16 for a narrow page inset. Keep small functional gaps that already read well. Recheck after wrapping real copy.

## Verify

Compare the result with the reference at the same width and inspect a narrow layout. Check the first focal point, heading-to-content grouping, the primary action, and accidental double gaps. Test a longer title or field error for clipping or overlap. For a section-spacing request, account for every major section. Report desktop and phone top/bottom insets before and after, the heading-to-content gap, and the reason for each exception. For audit-only requests, deliver the findings.
