# Component release checklist

Use [Framer’s publishing guide](https://www.framer.com/help/articles/how-to-publish-a-component/) and the current composer for required fields and limits. Treat Submit as a public action. Editing the source and publishing a new Marketplace version are separate operations.

## Map the destinations

| Destination | Value to verify |
| --- | --- |
| Component URL | The standalone asset’s **Copy URL** from Assets. Preserve capitalization, punctuation and any version suffix. Never reconstruct a truncated value from a screenshot. |
| Preview URL | A public demo that opens signed out and demonstrates the product. Verify the final domain after redirects. |
| Demo copy buttons | For a free component, each button copies the exact standalone URL. Check both hero and guide actions when present. |
| Description | Use short **Live demo** and **Copy Component & setup** links where supported. The second can lead to the demo’s setup section with the working button. A description link alone cannot confirm a clipboard write. |
| Internal handoff | Keep editor, design source and private review links separate from buyer-facing copy. |

When the asset changes, get the current Copy URL again. Compare the intended version with the listing, each breakpoint's button values, guide, offline demo and any package assembled for this release. Preserve previous versions when requested.

For multiple targets, pass the observed values independently to the optional offline checker from the skill directory. Repeat `--target` per field. The first argument must come from Assets. The script compares values only. It cannot establish asset ownership, resolve the URL, or prove the button works.

```sh
python3 scripts/check_links.py "$asset_url" \
  --target "Listing=$listing_url" --target "Desktop hero=$hero_payload" \
  --target "Mobile guide=$guide_payload"
```

## Prepare a draft

- Read the current name and byline counters, category choices, price and existing description. Write a short outcome and one way to try it. Use the actual control labels. Mention any meaningful input or device limits and distinguish demo-only controls. Keep template Agent commands out of a component listing.
- Confirm what the buyer receives before offering a direct copy link. For paid distribution, preserve access controls. Keep affiliate destinations separate from installation and checkout.
- Show an actual usable state in the thumbnail. Use the requested editable design source when supplied. Verify current output dimensions, crop and small-size readability. Capture contrasting states for the gallery and exclude editor chrome and private data.
- Read the fields back after focus changes. Check for stripped links and truncation. Confirm the public demo, setup anchor, metadata and copy actions against the live deployment if available. An editor setting can be newer than the public site.
- For a requested handoff, separate paste-ready copy from private fields, include the reviewed assets and test notes, and reopen any archive. Report whether fields are prepared locally, entered, saved or published. Never infer publication from a successful upload.
