---
name: framer-marketplace-listing
description: Write or update Framer Marketplace template descriptions, Agent tab skill names and short descriptions, demo links and buyer prompts. Use for template listing copy or editing the template composer in Chrome.
---

# Document a Framer Agent Template for Marketplace

Check the listing type first. For a standalone component, use `framer-component` when available. Verify the exact asset URL, public demo and pricing. Keep the template Agent inventory below specific to templates.

Work on the requested listing fields. For guides inside the editor, use `framer-template-documentation` when available. A listing edit leaves the underlying website, project skills, video and unrelated listing settings intact.

## Establish the facts

- Match the listing to the project by name and preview URL. Distinguish the original from copies. Inspect the current listing first and keep its verified preview, walkthrough and support destinations.
- Read the installed project skill catalog through the available Framer integration. Include custom commands buyers can invoke. Exclude background instructions such as `default`, Framer system commands, workspace-only helpers and local Codex skills. Check provenance and triggers when unclear. Never infer membership from catalog order.
- When project access is unavailable, use a supplied inventory or current Agent Guide as a provisional source. Flag unverified counts or commands. Keep example brands, prices and contact details out of other listings.

## Fill the Agent tab

1. Use the exact command slug in the name field when the placeholder is `skill-name`. Use the leading slash in prose and prompts. Write a single action and its visible result in **1–99 characters**, including spaces. Honor any tighter limit. For example, `add-project` can read “Create a CMS case study and feature it on the homepage.”
2. Read existing rows first. Update matching names in place, skip exact matches and flag unexpected entries. Reuse empty rows. Avoid silently removing someone else's edits.
3. Check where **New** inserts the first row. If it prepends, enter missing rows in reverse display order. Place personalization and design tools near the top when present. In Chrome, read fresh field labels after each insertion. Check each pair after focus leaves the description. If interrupted, resume from visible values.
4. Compare every name and description with the intended set. If the UI limits entries, report the remaining names. Preserve the Design System setting and demo URL unless requested. A public walkthrough link and an editor project link serve different purposes.

For a long list, use the optional [read-only checker](scripts/check_listing.py) with two UTF-8 JSON files. The first contains the verified custom slugs as an array of strings. The second contains the rows read back from the form as an array of objects with `name` and `description` strings.

```sh
python3 scripts/check_listing.py commands.json rows.json
```

## Write the Description tab

- Lead with the live preview and walkthrough links when available. Name the template, niche and Framer Agent support. Only mention a price or a skill count you verified.
- Explain one useful outcome in the opening paragraph. For example, a cleaning company can turn a completed job into a case study and direct visitors to an estimate form.
- Under **Top Agent skills**, highlight a small selection that spans branding, page creation, a distinctive interaction, CMS and launch review. Use bold slash commands and short benefits. Keep the complete inventory in the Agent tab.
- Give a copyable prompt using only supported commands. If combined actions are supported, an example is “Use /personalize to change the logo to bold text. Use /add-content-page to draft a Residential Cleaning page with /inner-hero and /faq.” Label an untested example accordingly. Use a draft copy for any requested test that changes the site.
- Explain what buyers can edit manually, where guides live and which content uses CMS. Include working support details. Omit unsupported capabilities and demo statistics.
- Preserve useful formatting. Paste rich text into the body and inspect headings, links and emphasis. If formatting is stripped, use the editor toolbar. Check for raw Markdown, truncated copy and accidental duplicate paragraphs.

## Verify the draft

Switch between Agent and Description and read both back. Check counts, exact slugs, character lengths, leading links, sample commands and support destination. Distinguish links present in the form from destinations actually tested. Report changes and any discrepancies. Leave the form open for review unless the user requests submission. Only claim a saved draft or published change when the interface confirms it.
