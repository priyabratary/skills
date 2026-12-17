---
name: framer-template-documentation
description: Create or update Framer template documentation, illustrated User Guides, Agent Guides, Quick Start boards, design-system references, and native Framer project skills. Use when onboarding template buyers, documenting customization, or checking coverage of Home sections, CMS detail pages, shared headers, and new pages.
---

# Framer Template Documentation

Build documentation inside the Framer template so a buyer can make the first edit and find instructions for every supported customization.

For standalone component installation instructions, use `framer-component` when available. For a template with a shared effect, document where the instance lives, its device settings and how to disable it without adding a duplicate on each page.

## Inspect the template

1. Identify the destination project and any reference templates named by the user. Use the connected Framer tools or current Framer CLI workflow. Read project pages, breakpoints, shared layouts, components, CMS fields, existing documentation, and native project skills.
2. Make a coverage map from the target's actual structure. Include each Home section, shared navigation and footer, forms, listings, CMS detail templates, page mastheads, and standalone-page creation when relevant. Include other flows the template actually has.
3. Use reference projects for documentation structure and screenshot treatment. Use the destination's own theme, UI, field names, and links. Keep reference projects read-only.

## Build the guides

- Make **01 – User Guide** a manual editing guide under Pages → Design. Put a real, pointer-free Framer editor screenshot next to the instructions it explains. Cover the theme, shared layout, every Home section, CMS, inner pages, and review steps. Read [Framer guide layout and screenshots](references/framer-guides.md).
- Make **02 – Customize with Agent** a prompt library under Pages → Design. Register the commands as native Framer project skills and include a copyable example for each. Read [Native project skills and coverage](references/project-agent-skills.md).
- Refresh the template's Quick Start board and design-system documentation when they repeat guide titles, skill lists, counts, palettes, or screenshots. Use the same actual project state in every deliverable.
- For a comparable service business template, use [the Outcut worked example](references/offcut-example.md) for command coverage, visual references, and a plan-specific CMS fallback.

## Keep the guides and listing consistent

Keep a compact Quick Start board beside Home on the editor canvas. Point buyers to the full illustrated User Guide and the Agent prompt library by their actual page names. Keep the board outside published breakpoints. When moving a long board, verify that its screenshots and instructions are present in the destination before replacing it with the shorter version.

For each custom command, record the exact slug, the buyer action, one prompt and the visible result. Reuse this inventory for any requested Marketplace work with `framer-marketplace-listing`. Count buyer-facing project commands once. Exclude automatic defaults and system tools. If the listing is outside the request, report discrepancies without editing it.

## Verify the handoff

- Check guide screenshots and instructions against Desktop, Tablet and Mobile. Include the open and scrolled menu states when relevant. For CMS comparisons, show where to replace both images and describe the empty state. Clearly label stock examples.
- Read back the Framer guide nodes and saved project skills. Match every displayed slash command to an installed command and verify the coverage map against the actual template.
- Render sample guide sections. Inspect legibility, contrast, screenshot framing, captions, and the absence of the mouse pointer. Check all captured images for sensitive or unrelated UI.
- For documentation-only work, verify the site's content and responsive behavior are preserved. Use native Framer layers, components, variants and interactions only. Keep guide changes in the editor unless the user requests publication.
- Give links to the guides and summarize the coverage. Report any capture, registration, or verification that remains incomplete.
