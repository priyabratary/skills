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
| Inner pages | `/edit-inner-header`, `/edit-booking-page` when relevant | Item masthead versus shared navigation, booking or inquiry route, additional inner templates |
| New content | `/add-content-page` | Draft web page, unique path, shared layout, native first heading, approved copy and imagery, metadata |
| Launch | `/launch-check` | Preview at the template breakpoints, test navigation and states, review sample content and destinations |

For a CMS page, keep the task boundary clear. Changing one service or story starts with the item. Changing the presentation of every service or story starts with the shared detail template. Changing the site header starts with the shared layout. An inner masthead belongs to its page or collection template. Preserve the canonical source when one field feeds several surfaces.

If the header supports logo modes, teach the branding and navigation skills to use the existing shared instance and its logo controls. Ask the buyer for the text or artwork required by the selected mode. Verify the home link and responsive navigation. Cover the document workflow with a copyable example for the same installed command.

## 02 – Customize with Agent

- Add a short starter prompt, three steps for running a skill, and copyable prompt cards grouped by setup, Home, inner pages, new content and review.
- Use the same slash command in the installed skill and copyable prompt. Each prompt should name the target, state the requested change, identify what to keep, and say how to verify the outcome.
- Use descriptive bracketed placeholders for user inputs. A useful example is `/edit-inner-header Update the [Journal or service] masthead with my approved headline and image. Keep the shared navigation and check Desktop, Tablet and Phone.`
- If a request depends on a buyer's logo, copy, pricing, legal text or form destination, use supplied material or identify the missing details. Keep instructions grounded in the project's current native controls and the owner's scope for changes.
- Create on-demand skills for discrete buyer tasks. Confirm coverage in Settings → Skills or by API readback. The guide should also distinguish a launch review from a publishing request.

## Framer CLI techniques from the OFFCUT build

Use the current generated Framer documentation for syntax and supported capabilities. When connected tools expose equivalent operations, use those.

- The Framer agent node read supports `getNodesOfTypes({types:["SkillNode"]})`. Read names and instructions before editing. Reading the site map alone can miss both documentation design pages and skills.
- The DSL supported `+SkillNode` with name, description, instruction and on-demand trigger. For an existing skill, `SET` with description and instruction preserved its trigger. Re-sending the trigger in that update caused the command to fail in the tested project.
- A batch can apply some operations and report errors for others. Read the result and verify the live state. Repair only the failed changes. Compare all displayed commands with the registered names and check that the stored instructions describe the present template.
- For editor screenshots on Windows, the CLI accepted a native Buffer from `fs.readFileSync` in the asset input `{bytes, mimeType}` for `framer.uploadImages`. The cross-runtime typed array failed in the tested session. Use the currently documented uploader and copy the resulting image URLs into the guide.
