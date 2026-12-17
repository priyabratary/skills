---
name: framer-component
description: Build, test or package a reusable Framer component for other projects. Use for editable controls, live comparison demos, Copy Component installation, version checks and component Marketplace drafts. Use framer for ordinary site sections.
---

# Framer component

Start with the requested deliverable. A request for a byline, screenshot or demo fix leaves the product and its other distribution channels unchanged.

## Identify what buyers receive

- Confirm the source project, standalone component in Assets, demo project and destination listing. A website using an instance may be a different project. Distinguish the component buyers paste from the wrapper that lets visitors try it.
- Describe one observable result and the smallest action that proves it. Check the existing component first. Preserve instance values, public property names, links, variants and CMS bindings across revisions.
- Build native Framer components with editable variables, Stacks, Fit and Fill, and connected variants by default. For a site, apply the user's `framer` conventions. A Marketplace request alone gives no permission to add code. Limit any explicitly requested code component to its authorized scope. Keep a prior site's exceptions and third-party assets out of new products.
- For distribution, check that the design, behavior and included assets can be shared. Use [Framer’s component guidance](https://www.framer.com/help/articles/component-best-practices/) to review originality, size, settings and preview quality.

## Design the controls

Choose a useful first state on a fresh paste. For each public control record its exact label, default, valid values or range, units, dependencies and observable effect. Put the primary adjustment first. Hide dependent settings when inapplicable. Preserve meaningful zero and off states when reading defaults.

Change one control at a time. Check minimum, typical and maximum values, reset and two differently configured instances when supported. Confirm that adjusting one instance leaves the other unchanged. Keep effects local to each instance. Check that input outside the component reaches the host page normally. For any scroll product, read [the containment and input tests](references/scroll.md) before designing its controls.

For a separately authorized code product, use `framer-component-best-practices` if available. Match editor defaults to runtime defaults. Keep static canvas rendering safe, remove listeners and scheduled work on disable or unmount, and verify that the product works without demo files.

## Make the demo useful

- Use the actual product for the interaction. Connect each demo control to its real input. A visible slider value alone proves nothing about the output. Label any differences between demo settings and installation defaults.
- Give visitors a short path from trying the effect to installing it. Include the setup location, exact controls, expected first result and one troubleshooting check. Keep floating controls clear of the instructions and the last action.
- For a free, shareable product, get **Copy URL** from the standalone asset. Use the native **Copy Clipboard** control in the demo. Keep its Content identical to that URL, including the version when present. Show clear success feedback. For a paid component, preserve the intended purchase and access flow.
- Keep demo controls, marketing links, referral links and private editor URLs out of the installed product. If the user requests an affiliate link, place it separately beside a plain-language commission disclosure in the demo. Keep copy actions independent.
- For the three responsive layouts, test Desktop, Tablet and Mobile plus intermediate widths in Preview. Resize to inspect narrow screens without adding another breakpoint. Check focus, keyboard, touch, reduced motion and overflow where relevant.

## Verify the installation

1. Read back the saved asset and any diagnostics. Record the exact product URL and public preview separately. Inspect every copy target, including responsive overrides. Test the clipboard payload as well as the success label.
2. Paste into a clean test canvas when available. Check the asset identity, default size, controls, links and behavior outside the source project. Delete or disable only the test instance and confirm normal behavior returns. If a clean paste was unavailable, report it as unverified.
3. Compare the resulting behavior in interactive Preview with the intended outcome. Distinguish local simulations, editor renders, browser tests and the currently published version. Report any gap without implying the draft is live.

For component listing fields, thumbnails, version changes or a submission kit, read [the release checklist](references/release.md). Its optional [URL checker](scripts/check_links.py) compares captured fields locally.

Keep preparation, uploads, site publication, Marketplace submission and social posting separate. Carry out only the actions the user requested. For a draft, stop before publishing and distinguish filled fields from a confirmed save.
