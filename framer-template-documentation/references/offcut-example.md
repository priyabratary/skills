# Outcut worked example

Outcut uses **01 – User Guide**, **02 – Customize with Agent**, an off-page **Quick Start** board on Home, and a draft **Design System**. Generate new screenshots and use the target project’s own field names, links, and commands when adapting the example.

## Guide structure

- The User Guide shows editing controls beside the instructions they support. Captures include the shared layout selector, carousel inspector, service entry and field list, testimonial editor, Journal article body, and Pages panel.
- Quick Start groups the installed slash commands and shows both guide cards. Each Pages panel screenshot belongs to the matching card. Keep it inside the card’s stack so it cannot squeeze the neighbouring card.
- The Agent Guide puts a highlighted Basic-only callout directly below the cover, with the copyable prompt and the Reviews control path buyers need after switching.
- The design-system page shows named styles, native reusable components, and previews of full-width patterns. Use linked instances for cards, buttons, and FAQ rows. Pair full section previews with directions to the editable section or CMS template. A project default skill tells Agent to open the design system and nearest source before editing.

## Commands verified in the project

| Group | Native Framer skills |
| --- | --- |
| Setup and CMS creation | `/personalize`, `/design-system`, `/add-service`, `/add-story` |
| Home and shared layout | `/navigation`, `/hero`, `/services-ribbon`, `/services-menu`, `/testimonials`, `/studio`, `/featured-journal`, `/faq`, `/visit`, `/contact-form`, `/footer` |
| Inner pages and motion | `/edit-service-page`, `/edit-blog-page`, `/inner-hero`, `/edit-booking-page`, `/framer-effects` |
| New content and release review | `/add-content-page`, `/launch-check` |

The project has 22 on-demand skills and one always-on default. Count the actual registered commands separately from base instructions when updating the guides.

## Editable sources

- **Hero.** The native Service Carousel has five selectable slides. Each slide exposes image, title, description, and link. The scissors use a transparent SVG mask on a frame filled with the shared Lavender style, so a palette update recolours the artwork and preserves its native entrance.
- **Service pages.** `Service Card Rates` supplies shared pricing. `Service Card Image` and `Home Card Order` affect Home. Edit `Inclusion Checklist` for the visible detail list. `Included in Your Visit` is optional legacy rich text. Other services excludes the current record.
- **Testimonials.** The template uses Testimonials CMS by default. Each record keeps the quote and both images together. If a buyer chooses Basic and requests conversion, copy the latest reviews into the native `Testimonials / Basic` instance’s editable `Reviews` list. Preview the same layout and comparison interaction at all breakpoints before removing the superseded CMS collection. Keep Services and Journal.
- **Journal.** Use the feature flag for Home and `Article Body` for item copy. Edit the shared detail template to change article spacing and related cards.
- **Shared layout.** Edit Navigation and Footer on the primary Desktop instance. Tablet and Phone inherit the content. Keep the logo’s text and image modes, the closed mobile menu state, and the booking link to Home’s contact section. Use the separate CMS mastheads for service and Journal content. Apply the shared layout to new standalone pages.
