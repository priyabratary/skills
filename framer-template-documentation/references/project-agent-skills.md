# Native project skills and coverage

Read this when building the Agent Guide or auditing command coverage.

## Connect the guide to working commands

This Codex skill guides the documentation workflow. The template also needs native **Framer project skills** that a buyer can invoke from the Agent panel. Install or update those in the destination project when the task includes the Agent template. Show buyers how to select a target, type **/** in Agent, pick a skill and preview the result. In current Framer projects, saved instructions are available from **Settings → Skills**. Confirm that path in the editor when documenting it.

Start with the project's existing names. Update instructions in place when a command still has the same purpose. Add a focused command for an uncovered job. A useful skill identifies the page or layer, the relevant CMS collection or field, the approved inputs, the behavior to preserve, and what to check. Mention verified page, component, or CMS links when they help the agent find the editable target. Keep brand-specific and project-specific details inside the project skill that uses them.

## Coverage map

Use this as a starting point. Walk the actual target structure and check off each row that applies.

| Group | Common skills | Scope to check |
| --- | --- | --- |
| Setup | `/personalize`, `/design-system` | Shared brand, logo, contact details, links, existing colors and type |
| Home sections | One clear command per section | Navigation, hero, ribbon, services, testimonials, studio/about, featured posts, FAQ, visit/contact, form, footer, and any additional modules |
| Services CMS | `/add-service`, `/edit-service-page` | Record, card data, canonical rates, detail masthead, booking CTA, related services |
| Blog or Journal CMS | `/add-story` or `/add-article`, `/edit-blog-page` | Record, archive, feature settings, metadata, body, detail template and related items |
| Inner pages | The installed inner masthead skill, such as `/inner-hero`, and booking guidance when relevant | Item masthead versus shared navigation, booking or inquiry route, additional inner templates |
| New content | `/add-content-page` | Draft web page, unique path, shared layout, native first heading, approved copy and imagery, metadata |
| Launch | `/launch-check` | Preview at the template breakpoints, test navigation and states, review sample content and destinations |

For a CMS page, keep the task boundary clear. Changing one service or story starts with the item. Changing the presentation of every service or story starts with the shared detail template. Changing the site header starts with the shared layout. An inner masthead belongs to its page or collection template. Preserve the canonical source when one field feeds several surfaces.

If the header supports logo modes, teach the branding and navigation skills to use the existing shared instance and its logo controls. Ask the buyer for the text or artwork required by the selected mode. Verify the home link and responsive navigation. Cover the document workflow with a copyable example for the same installed command.

## 02 – Customize with Agent

- Add a short starter prompt, three steps for running a skill, and copyable prompt cards grouped by setup, Home, inner pages, new content and review.
- Use the same slash command in the installed skill and copyable prompt. Each prompt should name the target, state the requested change, identify what to keep, and say how to verify the outcome.
- Use descriptive bracketed placeholders for user inputs. A useful example is `/inner-hero Update the [Journal or service] masthead with my approved headline and image. Keep the shared navigation and check Desktop, Tablet and Phone.`
- If a request depends on a buyer's logo, copy, pricing, legal text or form destination, use supplied material or identify the missing details. Keep instructions grounded in the project's current native controls and the owner's scope for changes.
- Create on-demand skills for discrete buyer tasks. Confirm coverage in Settings → Skills or by API readback. The guide should also distinguish a launch review from a publishing request.

When a template offers a fallback for a plan’s CMS limit, explain where to edit each mode in both guides. Make conversion conditional on the buyer choosing the plan and requesting the change. Document the collections to preserve and show how to verify the same visual and interactive result.

## Verify native skills

Use the connected Framer tools and the project’s current skill documentation. Read the saved skill names, instructions, and triggers directly. A sitemap may omit design pages and skills. Update matching commands in place, then read back the stored instructions and compare the registered names with the Agent Guide and Quick Start.

## Test a combined buyer prompt

When requested, test in a separate draft or disposable project copy. A draft page alone can still share site-wide styles. Record the original logo variants, colors and text first. Combine a brand change with a new page using only installed commands. Verify the announcement, header, footer and new page all reflect the requested brand. Check that a service-style hero uses the source alignment, stacked cards fill their parent, and the comparison section keeps both photos aligned through resizing. Test desktop, tablet and phone. Restore temporary changes after testing and verify the original brand again.

Use the test result to improve the relevant command and example. A prompt appearing in the guide is not evidence that the resulting layout works. Mark examples as untested when the full workflow could not be run.
