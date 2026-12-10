# OFFCUT worked example

Use this as a reference for the previous OFFCUT task. Read the destination project's current tree and CMS before using its field names or command list in another template.

## What the documentation included

The OFFCUT Framer project used **01 – User Guide**, **02 – Customize with Agent**, an off-page **Quick Start** board on Home, and a draft **Design System**. Consultive provided the reference for grouped prompt cards. Pool Clean provided the reference for illustrated editing instructions using actual editor controls and CMS views.

The guide accents and thumbnails were updated to use Ink `#00105B`, Canvas `#FCF9EC`, Lavender `#C9B5E0`, and Violet `#6061B6`. The documentation update left the site palette bindings in place. The two guide cover previews on Quick Start were refreshed after rendering the new covers.

The User Guide placed seven editor captures beside their instructions. They showed the shared template selector, carousel inspector, service entry, service field list, testimonial entry, Journal body editor, and Pages panel. The mouse pointer was parked outside the final crop. Each embedded image had a description and was checked at guide size.

## Commands verified in the project

| Group | Native Framer skills |
| --- | --- |
| Setup and CMS creation | `/personalize`, `/design-system`, `/add-service`, `/add-story` |
| Home and shared layout | `/homepage-navigation`, `/homepage-hero`, `/homepage-services-ribbon`, `/homepage-services-menu`, `/homepage-testimonials`, `/homepage-studio`, `/homepage-featured-journal`, `/homepage-faq`, `/homepage-visit`, `/homepage-contact-form`, `/homepage-footer` |
| Inner pages | `/edit-service-page`, `/edit-blog-page`, `/edit-inner-header`, `/edit-booking-page` |
| New content and release review | `/add-content-page`, `/launch-check` |

The finished Agent Guide had an example for each of 21 installed on-demand skills. Seven were added and fourteen existing skills were updated. Quick Start used the same command inventory.

## Details worth preserving

- **Hero.** The native Service Carousel has five selectable slides and three visible card positions. Each slide has image, title, description and service link controls. The center is the active card. Check Desktop, Tablet and Phone and use the same content across breakpoints unless an override is intended.
- **Service pages.** The Services CMS feeds the Home cards and the service details. `Service Card Rates` is the shared pricing source. `Service Card Image` and `Home Card Order` affect Home. The detail uses the appropriate hero, introduction, and inclusion fields. Other services excludes the current record.
- **Testimonials.** In Testimonials CMS, the paired Before and After images stay with the same review. The selector uses the After image.
- **Journal.** Use `Featured on homepage` for the Home feature and `Article Body` for item copy. Edit the shared detail template to change article spacing and related card presentation.
- **Header logo.** On Desktop in Offcut / Shared Layout, select Navigation in Style. Set Logo Mode to Text with Logo Text, or Image with Logo Image. The image uses Fit to keep its proportions. Set Logo Link Label for the Home link. The Text default shows the original OFFCUT wordmark.
- **Headers and new pages.** Offcut / Shared Layout owns shared Navigation and Footer. Service and Journal mastheads belong to their own CMS templates. The standalone-page workflow adds a draft web page and applies that shared layout.
- **Canvas cleanup.** The original off-page hero slide frames were used only by a hidden legacy Slideshow. The active carousel bound its own images. The legacy setup was removed after checking references on every breakpoint, while Quick Start remained. Inspect those dependencies before removing off-page frames in future projects.

The portable package uses this example to guide the work. Generate screenshots and native skills for the actual target project so the result remains usable after a remix.
