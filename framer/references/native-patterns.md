# Native Framer pattern library

## Draggable content over a stationary background

Use Framer’s built-in Slideshow for a single horizontal track that snaps to a slide. Keep shared image, panel, and eyebrow layers outside the Slideshow. Make each slide a native frame with its icon, heading, and description in one stack. Connect the frames to Content using Framer’s slot control. In a component scope, reference the slide frames as direct children of the scope.

Use one slide per view, Fill width, and Draggable enabled. Disable a parent variant’s independent timer or transition when Slideshow owns the motion. If autoplay is requested, configure it on the same Slideshow and test its interaction with drag. A draggable Ticker can stop partway between items, so use it only where free scrolling is the intended behavior.

Use component variants for responsive layouts and share the same slide slots across them. Expose each slide’s title, description, and icon through native component variables so buyers can edit the content from the instance inspector. If root stack padding renders at the primary variant’s width in Preview, pin the stationary panel to both sides with the intended insets on each layout variant. Reload Preview after canvas edits and check the panel on desktop and phone.

Position built-in pagination clear of the text. Keep the existing indicator styling when supported. Verify a drag in both directions in Framer Preview and confirm the shared layers remain stationary. Check the longest slide at the smallest supported width, including pagination clearance.

For a photo slideshow inside an existing responsive composition, keep the original photo viewport and connect native image-fill frames through the Slideshow Content slot. Place the source frames beside the breakpoints on the page canvas. Give each image descriptive alt text and choose its crop for the slideshow viewport. Pin the Slideshow to all four edges of the clipped viewport so it follows the existing breakpoint sizes. Keep any overlapping badge in its original sibling layer. When spaced arrows collide with the badge at narrow widths, group the built-in arrows in a clear corner and check their clearance from the built-in dots at the smallest width.

For a centered photo carousel with smaller neighboring photos, use one item per view and center a narrow Slideshow viewport in a wider frame. Enable overflow on the Slideshow and its immediate viewport. Clip only the outer frame. Use the native Effects Scale and Opacity settings to size and soften inactive photos. Adjust the Slideshow width by breakpoint to control how many neighboring photos show. Check a drag that begins on a side photo as well as one that begins on the center photo.

For click-to-center with the native Slideshow, connect each image frame to a canvas variant that starts on the clicked image. Alternate two instances so each selection initializes the incoming Slideshow at the requested index. Keep drag and autoplay on the Slideshow. Test repeat selections after drag and autoplay, and review the variant handoff in Preview.

Keep the path of moving slides clear of fixed cover frames and lower-edge masks. A fixed caption mask can cut through both an incoming photo and its text during a drag or autoplay advance. Attach each caption to its photo with editable title, description, and destination variables. The built-in Slideshow's inactive effects act on the entire slide, so captions remain visible in unmasked previews. Check the active service link in the Preview accessibility tree and verify the shared button at all breakpoints.

When only the centered slide may show a caption, build native Focused and Preview card variants. Bind their shared image, title, description, and link variables to the parent carousel's instance controls. Put each photo in a consistent layer across the carousel's responsive focus variants so selecting a preview animates it to the center. Put the delayed Appear interaction on each carousel variant root to advance the focus.

To make those focus variants respond to drag, place a transparent native Slideshow over the upper center photo, clear of its CTA. Start it on a neutral middle slot, with overflow clipped and built-in autoplay, arrows, and dots disabled. In its previous and next slots, use a Layer in View Scroll Variant on a small centered component. The in-view variant fires its native event on Appear. Arm the detectors on Click Start at the input component root and disarm after a resolved gesture. Connect the two events to the neighboring outer variants and rotate input instances as the focus changes so repeated drags reset to neutral.

For side-photo drag, use the same input in stationary frames covering only each visible preview. Keep the preview's keyboard button independent of the drag input. Wire a tap on the neutral slot to the preview's own focus variant. Use a transparent fill on the input component root. Verify repeated left and right drags, plain taps, and timed advances in Preview, including the partially visible phone cards.

When phone slides no longer need a link, remove it from the focused wrapper in each phone variant. Extend the native swipe input over the full card, including its caption. If the carousel switches slides during a touch gesture, turn off delayed On Appear advancement in the phone variants and verify that swipe still moves to the correct adjacent slide at both ends of the cycle.

To adjust gaps in a variant-based photo carousel, measure the distance between card edges at each design breakpoint. For two neighboring cards, set their center-to-center distance to half the sum of their widths plus the desired gap. Apply matching offsets on both sides in every focus variant and leave the card dimensions intact. Check that the side previews still peek into view on phone.

For head-focused crops, clip the photo inside the shared card and bind native scale and vertical transform origin to numeric controls on the card instances. Store horizontal focus with the editable image. Share the same crop settings between Focused and Preview, keep the caption outside the scaled photo, and check face and hair framing on phone.

For line-shaped pagination, keep the Slideshow’s own controls. Set its dots to square, use a native gradient mask to expose a thin horizontal strip through their centers, and keep the full slide-content region opaque in the mask. Use percentage stops because Framer normalizes gradient stops to percentages. Leave room below the longest slide and verify the active contrast against the actual background.

For a translucent panel over a photo, check the opacity in Framer Preview. An RGBA solid fill rendered too opaque on the Consultive slider. A native linear gradient with two identical 90% white stops reproduced the reference and kept the foreground content fully opaque.

## Scroll reveals in a fixed composition

Keep the existing breakpoint placement frames and animate content inside each frame. Trigger each reveal once as the frame enters view. If the brief requires actual scrolling, also gate the sequence on the first scroll so an above-the-fold panel does not reveal early. Verify from the top before scrolling and again as successive panels enter view. Native effects are the default. If the user explicitly requests code for an advanced interaction, confine the code to that interaction and expose the motion settings and a static state in Framer’s property panel.

## Design system reference pages

Keep the Quick Start outside the Home breakpoints. Compare its command list to the installed project skills after adding or removing a skill. In the draft Design System, pair linked component instances with an index of their source variants. Use actual section screenshots and editor links for page-level compositions, especially sections with CMS providers, form destinations, shared layouts, or existing code-backed integrations. Keep retired assets identified separately. Verify the catalog on desktop, tablet, and phone, and test an off-breakpoint Quick Start by rendering a temporary copy on a Design page when the screenshot API cannot render it in place.

Keep the Design System's breakpoint thresholds aligned to the source site even when you preview at wider representative sizes. Check the narrowest tablet width and phone section headings. A page with no horizontal scroll can still clip a heading inside a nested stack. Enable Wrap on a phone-specific text row when its separate word layers are wider than their container, then check that the next row follows the wrapped heading.

Use real Home layer names for Framer project skills. Install them in Settings → Skills and reopen each saved instruction to verify its contents. Record an actual slash-command run separately from installing skills or using Agent to build the reference pages. Mark native draft samples of existing code-backed behavior clearly and keep real form destinations out of draft specimens.

For a command guide with capsule labels, use a native vertical stack of cards. Put the exact slash command in an outlined capsule alongside the action heading in a wrapping horizontal stack. Give the example prompt a full-width tinted panel below. A capsule set to Fit can under-measure a hyphenated command. Use a width that fits the longest label plus its padding when the capsules share a column, then check the actual canvas for clipping. Set the design frame height to Fit so the guide ends at its content.

## CMS cards that share a featured state

Keep each article in its own native Collection List when the component needs to target the cards independently. Use the same collection, explicit ordering, and offsets to distinguish cards. Verify that every link remains bound to the slug from its own list. Use component variants to change the heights of bottom-aligned card wrappers inside a fixed-height desktop composition. Keep width and padding constant across variants and keep keyboard links available in every state.

For a masked Appear effect inside an overflow-clipped wrapper, leave some of the translated layer inside the wrapper and set its initial opacity to zero. A fully translated layer can remain outside the observed area indefinitely. Check the entrance in Preview after reloading. Check hover across multiple cards and place persistent links clear of each expanded state.

## Responsive photo steps and CMS links

Use this pattern for a fixed set of featured rows that switch a separate photo. For manually edited sections expose text and image properties. For CMS content use one single-item list per row and another for its photo. Both lists in a pair need the same source, filters, sort order and offset. Bind each row’s link to its own item slug. Check that there are enough entries for every offset and keep the full directory independent of the featured limit.

Build one set of states for the wide layout and another for the compact layout. Give every row an explicit target in its own set, including the first row. Check inherited Mouse Enter, Tap and Mouse Leave actions. A compact layout can look correct until a desktop action switches it to a wide state. Reserve space for the image with an aspect ratio. Keep decorative overlays clear of the row links.

For an editable Next card, use a reference to another item in the same collection. Bind its title, photo and destination slug through that reference. Decide how the sequence ends and check for an empty reference or a self-link. Reopen Preview if it still shows the previous routes. Test two consecutive rows and pointer exit, confirm that the photo fills its column without a height jump, then follow links from Home, the directory and a detail page. Check the destination heading and page title.

## Hover on overlapping sticky cards

Keep hover transforms on nested artwork and decorative layers inside the card component. Use hover variants with identical card geometry and separate static variants for touch breakpoints. If full-width sticky positioning rows overlap, set pointer events to None on the positioning rows and restore Auto on the card instances so the rows’ empty spacer areas pass pointer events through. Check hover on every card in Preview at a scroll position where the rows overlap.

For individually editable cards in a sticky sequence, keep each card as a separately named component instance inside its positioning row. Use the same title, description, step number, and illustration variables across the layout and pressed variants. Bind the display layer for the illustration in every variant. Use instance values on the primary breakpoint so content inherits on smaller breakpoints, and reserve breakpoint overrides for layout. Select a named card in Layers to verify that its own fields and values appear in the sidebar.

An invisible, higher-stacked heading track can intercept Framer canvas selection even when its Pointer setting is None. Lock the heading track in Layers to keep its published layout and sticky movement. On Mac, Command-click a card and double-click if Framer selects its scroll row. Verify each card reaches its own component inspector before treating canvas selection as fixed.

## Responsive native before-and-after photo tabs

Use one linked instance for a tabbed comparison with a single split photo per subject. Preserve any existing draggable comparison on its original page. For a new native tabbed section, tell visitors to choose a subject. Keep the heading, motion, gutters and shared colour styles from the source section.

- **Sizing.** Use Fill width (`1fr`) and Fit Content height (`auto`) through the section, inner stack and instance. Keep the maximum width on the inner stack. In every variant, leave the photo in flow with Fill width and Fit Image height (`fit-image`). Clip the corners and pin the two labels inside the top corners. A fixed-height cover crop can cut away the outer half of each photo on a narrow screen.
- **States.** Bind both layouts to the same split image for each subject. Select the matching mobile variant on Phone. Check every tab’s destination from every state, including the selected tab. A mobile tap that points to a desktop variant can restore the wide layout on the first interaction.
- **Action.** Give the tabs room to wrap. Stack the linked button below them on Phone. Bind its link in every variant and set the actual destination on the page instance. Check visibility overrides, label contrast and the button’s hover and return.
- **Verification.** Render an instance inside its real section at desktop, tablet and narrow phone widths. For example, a 320 px viewport with 20 px gutters leaves 280 px for an 1800 × 1005 image, which should be about 156 px tall. Check the outer edges, both labels, one active tab, the action and the next section. Keep these dimensions as a test case and let the photo determine its height.

## Selectable comparison gallery

Use this layout when the reference shows a central comparison and narrow previews on either side. Check the service list first. Choose one matched pair per subject. Start with the original files and align landmarks, camera angle and crop before compressing. Keep source details in the editor guide. Do not add stock notices or make claims about the results shown.

1. Expose numbered Before and After image fields on the native gallery. Bind the central comparison to both fields. Bind each preview to that subject’s After field so an editor replaces a photo only once. Use descriptive accessible names on the preview buttons.
2. Keep the row at Fill width. Reserve the reference proportion for the clipped central window and give each preview an equal share of what remains. One tested five-pair layout used a 1.28∶1 center at 55% on desktop, 60% on tablet and 75% on phone. Hide the outside previews on phone and keep both directions available. Follow the supplied design for actual proportions.
3. Create one selection variant per subject at each breakpoint. Show just the selected comparison and cycle the surrounding subjects in order. Keep each preview’s image and tap destination paired. Every destination must stay in the current breakpoint. Keep the handle’s path free of invisible hit targets.
4. When a slider retains its previous position after an image swap, give each pair its own comparison instance and switch visibility. Set the initial split to 50%. Test a real reveal by dragging in both directions. The divider should reveal a second image while the subjects stay aligned.
5. Keep property labels in the inspector. For a handle-only design omit extra Before, After and Compare buttons. When removing controls, remove their hit areas, obsolete states and reserved padding. For requested controls below a photo, give them room inside the section so the next frame cannot block taps.

Verify every pair in Preview. Drag away from center, change subjects from both sides, check the reset and cycle through the first and last pairs on phone. Check the rendered crops at the Figma width. A project-specific external slider approval never transfers to another project.

## CMS detail heroes and checklists

Bind a detail hero to the same image field the homepage card uses. Use a native stack to keep the date and headline aligned to the article’s hero edge, with a maximum headline width and room for the article panel to overlap the photograph. When the hero needs a different headline from its card, use an optional CMS field and fall back to the item’s Title when it is empty.

For a split service hero, keep the menu description in its own CMS field and use a separate optional field for the detail-page introduction. Hide the introduction band when that field is empty. Keep the cover’s focal point on each CMS item. A fixed image position on the canvas can override the item’s crop. Check different subjects at desktop, tablet, and phone sizes, and verify the route from the homepage menu and back.

Bind a repeating native frame to the CMS List field and bind the text inside each row to that row’s value. Use a native Feather Check icon inside the badge when the design calls for it. Hide the decorative icon from assistive technology because the adjacent label supplies the meaning. Preview different CMS items and check the longest labels on tablet and phone.

For stacked service cards, place the primary link directly after the heading and keep it visible from the first paint. Remove delayed, replaying Appear effects on the action and its ancestors. Measure the sticky inset against the shared header and test the viewport where the next card overlaps. Preserve the last card’s release and the card’s linked button. Route each action to the matching CMS slug and keep booking on the detail page. Use native CMS List fields for per-service tasks and other repeatable content, then verify the saved rows in the CMS and the rendered detail page.

If a copied sticky card collapses to a narrow column, inspect its positioning wrapper as well as the linked card. If Framer rejects Fill on the sticky wrapper, set it to Relative, apply Fill width and Fit Content height, then restore Sticky and its top offset in a separate edit. Recheck scroll targets on the destination page after reordering or removing cards. Keep the final card free to release into the next section.

If a pinned card keeps moving upward, inspect Scroll → Transform on its sticky wrapper. Use the same native Sticky Top for the pinned cards at each breakpoint. Clear negative Y offsets in the successive Scroll Transform endpoints while keeping the existing scale changes and section triggers. Check replica overrides and scroll far enough in Preview to see the next card overlap and the final card release into the following section.

For CMS link rows that borrow a hover treatment from a larger card, keep the link and row dimensions consistent across native Default and Hover variants. Scale the illustration and title within the row and reveal the arrow in a fixed slot. Bind the destination to the repeated item’s slug and verify hover, mouse leave, and navigation in Preview. Use a compact static variant on touch layouts when appropriate.

## Expandable navigation pill

Use one native hover boundary on the desktop pill. Open on mouse enter across the logo and hamburger and close on mouse leave. If the design calls for the hamburger to disappear, keep its button fixed and tween the three stroke layers to zero opacity in every expanded desktop variant. Keep the button's open and close actions, accessible labels, and expanded state. Let link events return the shared header to its closed variant before navigation.

When desktop must start expanded, give the initial expanded variant its own state and apply Scroll Variant → Scroll Direction → Down to the desktop header instance with Compact as its target. Use a separate hover-expanded variant that closes on mouse leave. Exclude the scroll effect from tablet and phone overrides. Verify arrival, scroll collapse, hover reopen, mouse leave, and link selection in Preview.

On touch layouts, keep the toggle in the same position across the two variants. Move the outer strokes to the middle by one stroke height plus the gap, rotate them 45° in opposite directions, and fade the middle stroke out to form an X. For a drawer that snaps shut, keep its contents mounted and animate the clipped drawer between zero and its measured open height with the same easing in both directions. Fade the drawer surface with the height change. Disable pointer events on the closed drawer, hide it from assistive technology, and set each closed link's tab index to -1. Check both transitions at phone and tablet widths, including the longest menu label and link selection.

For a sticky mobile header that flashes or pushes the page while opening, keep the shared header instance and both native variants at the closed header height. Position the drawer just below the header as an absolute layer with a solid fill. Keep drawer dimensions the same across variants and transition a small vertical offset and opacity. Keep the header row above the drawer. In the closed variant, disable drawer pointer events and hide its links from assistive technology and keyboard navigation. Test opening and closing after scrolling and verify that activating a link closes the menu in Framer Preview.

For a slide without a fade, put the drawer inside a clipped native frame. Pin the drawer to the top of that frame and leave both fills opaque. Animate the clip frame from zero to the drawer’s measured height so links reveal from top to bottom. Retain a scrollable inner drawer for short viewports.

If resetting a stroke’s translation to zero still leaves it offset in the rendered open variant, put each stroke at an explicit Top position in both variants. Pin the outer strokes to the same height and rotate them in opposite directions for the open X. Keep their horizontal centers fixed and verify that the rendered strokes cross at the center.

Set stroke width, stroke thickness, and tap area independently. A wider icon can use the original thin strokes and vertical spacing inside a larger native button. Center both states in the same tap area and check that the enlarged button clears the logo at narrow phone widths.

## Reveal at the top of a section

Use a native Appear effect with Section in View and set its viewport point to Top. Target the frame that owns the visible section background. If a fixed header offsets anchor links, use a separate landing marker so links cross the reveal point while keeping the title and fields clear of the header. After renaming a scroll target, check existing links because Framer follows the original layer to its new name. Verify the reveal from a fresh Preview and follow existing links at each breakpoint before choosing landing offsets.

## Native form confirmation pages

Select the form container in Layers and use Style → Form → Redirect to select the internal confirmation page. Keep the existing Send to destination and the submit button’s state variants. Verify that the Redirect field shows the selected page, and make the target a normal routable page before publishing. Reuse the site’s existing button component for the return link and check the page at all breakpoints. Confirm delivery and the post-submit redirect end to end only with an authorized submission test.

For a Phone form entrance that should stay readable and easy to tap, remove the rotation values in the Phone override and retain the existing fade and short vertical entrance if requested. Preserve the form fields, destination, and layout. Check the rendered Phone effect and the original Desktop and Tablet variants.

## Resize a shared layout’s editor canvas

To resize a layout template’s editor canvas, change the template breakpoint heights. Keep the page content placeholder, surrounding stack, and inherited navigation and footer in place. Keep rendered pages sized by their content. Before and after the change, compare full-page dimensions, the footer position, and page content on an existing Home and inner route at each breakpoint.

## Pin a shared header while scrolling

Set the existing navigation instance in the shared layout to Sticky at Top 0. Keep it in the stack so its initial height still reserves space. Set its z-index above page content and use Clip on the containing layout where overflow must be clipped. Give linked scroll sections a top offset equal to the closed header height at their breakpoint. Preserve extra clearance already used by form or other focus targets. Check actual scroll at the middle and bottom of a long page, open and close the phone drawer while scrolled, and follow a link to an anchored section from another route.

Use the destination page path and section ID together for links in shared navigation. Check the link on the page that owns the anchor and on an inner route. If an obsolete bare route produces a 404, a native redirect to Home’s plain page path lets the browser carry the original hash forward. Keep the redirect literal so CMS detail routes continue to resolve.

## Align a shared header

Vertically center the logo’s existing link stack and remove any asymmetric top padding left over from the old position. Check the visible artwork in text and image modes, then restore the owner’s mode. For centered links, use equal Fill stacks on either side of the link group. Size both minimums for the wider action group. Where the existing header uses center anchors, keep them if the controls still clear the links. Check the link group midpoint against the viewport in both the resting and scrolled variants. Let the rolling-label instance fill its own link wrapper and center its contents in both interaction states. Check that the visible labels align across the group and that its tap areas clear the phone CTA at the narrowest tablet width. Keep the mobile drawer’s variant and links intact.

## Recolour transparent SVG artwork with a shared style

Use an SVG with transparent cutouts as an alpha mask on a native frame. Set the frame’s fill to the existing shared colour style, then set the mask to Contain, Centre, and No Repeat. Keep the frame’s dimensions, anchors, and effects from the source. Check the new colour and transparent cutouts at each breakpoint. Update the shared style in place for palette changes so other linked layers update together.

## Responsive footer wordmark

Keep the wordmark editable and set its text size unit to Fit in the Framer Style panel. Give it the remaining width in a horizontal stack with a fixed links panel and explicit gap, or the full width in a vertical stack. Use end text alignment and let the row height fit its contents. If the wordmark should keep growing past the footer's old width cap, apply the same responsive width to the footer and social row so their right edges stay aligned. Verify both sides of the cap and the narrowest breakpoint.

For an instance-level Wordmark field, bind a native string variable to a responsive text layer with explicit sizes. Framer rejects string bindings on Fit text. To preserve a supplied fitted wordmark, use the native Equals transform on visibility to show it for its exact default text, and negate the same comparison for the configurable text layer. Check visibility overrides on every component variant, especially Phone. Test a replacement through the shared footer instance and restore the default after verifying that only one wordmark renders at each breakpoint.

Expose static footer copy and destinations as native String and Link controls on the shared footer instance. Bind destinations through each existing link's href so its other settings stay intact. Keep service names and detail links connected to the Services CMS. Check that values from the primary shared layout instance are inherited by its tablet and phone copies.

For a display wordmark in the shared footer, give its centered wrapper a clear width and use the native Fit font-size unit on the primary text layer. Confirm Fit at the inherited breakpoints. Use a one-line wordmark with enough color contrast and bottom space to clear floating badges. Check the narrowest phone and a wide desktop in Preview.

For a near-edge-to-edge wordmark below narrower footer content, put the navigation and legal rows in a padded stack with their existing maximum widths. Give the separate wordmark row full width with no maximum and a small side inset. Keep the existing footer gaps and bottom clearance. When changing a decorative wordmark's color, check for inherited breakpoint overrides and verify that both end letters and floating badges stay clear in Preview.

## Text and image logos in a shared Navbar

Expose a native Option named Logo Type with Text Only, Icon Only, Icon + Text, and Image Logo choices. Group the controls in order: Logo Type, Brand Name, Logo Icon, Image Logo Background, Logo for Light Background, Logo for Dark Background, and Logo Link. Use one shared link and bind its ARIA label to Brand Name in every mode. Show the wordmark in text modes, the editable native icon image in icon modes, and the full artwork in Image Logo. Give the full artwork proportional Fit, left alignment, and enough room at each breakpoint. In Preview, check all four modes, including phone menu clearance, and inspect the artwork with the layer deselected.

Compare the editable wordmark with the supplied artwork at its rendered Navbar size. Set matching weight and letter spacing on the primary text layer so its variants inherit the typography, then check the result with the icon on desktop and phone.

For light and dark header variants, expose one Image variable per background. Place the equal-sized artwork layers inside a single image slot and show that slot only in Image Logo mode. Add a native background Option with Match Navbar, Light Background, and Dark Background. In light header variants, show the green/dark artwork unless Dark Background is explicitly selected, and show the white/light artwork only for Dark Background. In dark header variants, reverse the conditions based on Light Background. Test the operator and value separately on each variant. Check both manual choices, automatic switching, one rendered image per state, the link name, and clearance around the phone menu. Clear obsolete instance image overrides so the updated component defaults appear.

## Per-letter rolling navigation labels

Use a native visual component inside a single accessible link. Clip each character in a fixed line-height window and stack its original and duplicate glyphs vertically. In a native Hover gesture variant, translate each pair upward by exactly one line height. Stagger a short tween from left to right. Leave the original stack position in Default so mouse leave reverses the motion. Keep both glyphs hidden from assistive technology and give the link the complete label.

For reusable labels in the Framer tool, bind each letter pair to a component string control. Read the saved control IDs before patching instance values. Use the full link label as the accessible name; keep links out of the letter component itself. Confirm each rendered label, menu reset on anchor selection, and closed state after switching pages in Framer Preview.

When asked to match an existing native hover effect on CMS links, read its settings from the source layer. Apply them to the repeated link frame so the whole card responds. Check inherited settings at each breakpoint and follow a card in Preview to verify its CMS destination.

## Rolling labels and arrows on action buttons

Keep one native button component with Label and Destination variables and a Hover gesture for each base variant. Keep the button bounds, padding, and link fixed through the gesture. Behind one accessible link, bind both visual copies to Label and hide the duplicate and decorative arrows from assistive technology. Keep the label window pinned between the text inset and arrow space so narrower instances retain their alignment.

Clip two copies of the label in a fixed-height frame. Move the resting copy up past the visible line and bring the hover copy up from below. For an up-right arrow, move its two native frame wrappers from opposite ends of the same diagonal. Framer Preview may retain an offscreen base transform when the hover endpoint resets to `0px`. Animate native top and right pins so both copies reliably reach their intended positions. A hard-stop alpha gradient on the stationary arrow frame clips the two paths while keeping their wrappers within the frame bounds. Use the reference timing and reverse the same motion on pointer leave.

When a button sits inside a shared mobile menu, expose a native activation event alongside its Destination. Bind the event on the open-menu instance to the menu’s Closed variant so the link can navigate while resetting the persistent header. Check both hover endpoints, keyboard focus and activation, and arrival with the phone menu closed in Framer Preview.

## Shared button with a sliding fill

Keep Primary, Secondary, Large, Submit and directional controls as appearances of one native Button when they share a design. For a working form, build on its existing Submit source and preserve its pending, success and error bindings. Keep one accessible action per instance. A card link owns its destination, a carousel control owns its slide action and the form owns submission.

Clip the button. Put a full-size moving surface behind the in-flow label and icon. Set the stationary background to the hover color. Move the surface’s horizontal center from 50% to 150% to clear the exact width of both Fit and Fill instances. Keep the border on the stationary frame. For a dark submit button, reveal a white surface with dark text, arrow and border.

For a 20 px northeast arrow, animate the outgoing glyph from (0, 0) to (20, −20) and the incoming glyph from (−20, 20) to (0, 0). Use one icon width horizontally for left and right controls. Match travel to the actual icon size. A 0.36 s tween with easing (0.22, 0.7, 0.24, 1) worked for the fill and both glyphs. Pair each appearance with its own native Hover gesture. Test pointer exit and quick re-entry, a long label, a full-row submit button and both carousel directions.

## Full-width photo ticker

Use a clipped horizontal Stack with Fill width, Fit height, start distribution and bottom alignment for staggered photos. Apply a native Ticker and clear the previous Carousel effect. Keep each photo’s crop and the gap for its breakpoint. For uninterrupted movement under the pointer, a velocity of 48 and hover speed of 100% worked in Preview. Enable dragging when visitors should be able to browse the strip.

For edge-to-edge playback, remove the ticker’s maximum width and the enclosing section’s horizontal padding at every breakpoint. Keep vertical padding intact. If the design starts partway through the first photo, widen its crop by the removed left inset, up to the source frame width, keeping its right edge anchored. This preserves the starting positions of the other photos. Check that the ticker begins at x = 0, spans the viewport and creates no page-level horizontal scroll. Watch the last photo join the first and verify that autoplay resumes after a drag.

## Looping service ribbons

Apply Framer’s native Ticker effect to a full-width horizontal stack with start distribution, a fixed gap, and clipped overflow. Use one sequence with a separator before each label. Framer repeats the sequence, so use a single separator at the join. Size the gaps and separators for each breakpoint while keeping the existing ribbon height. Set hover speed to 0% when the ribbon should pause under the pointer.

Give the stationary ribbon a single accessible label for informational text, and hide the animated visual track from assistive technology to avoid repeat announcements. Keep the project’s reduced-motion setting. Check the loop in live Preview on desktop and phone. Still captures show the original sequence and may omit the runtime repeats.

## Hover artwork and arrows in service lists

Bind a dedicated CMS image field to the repeated row’s native image control. Reserve space between the description and action arrow for the artwork. Keep the row height constant during the gesture. Anchor a perspective frame with pointer events disabled to the row and use a short spring to turn the cutout from edge-on and transparent to its visible position. Export transparent cutouts from the original vector or layered file at least twice their largest displayed size. Check the edge contrast against the actual page background.

Keep one CMS link around the row. Give the arrow a visible outline at rest, fill its badge and move the glyph in its direction on hover, and scale the badge slightly on press. Hide the decorative badge from assistive technology and let pointer events reach the row link. Keep the arrow visible on touch layouts with a native Pressed variant. Verify hover, exit, artwork clarity, and activation through the arrow in Preview.

## Zoom and rolling arrow on linked CMS cards

Keep one accessible CMS link around the card and give each responsive base variant its own native Hover gesture. Place the bound photo inside an overflow-clipped frame and scale only the inner photo. Keep the outer frame, crop, text, and card dimensions stable through the gesture.

For photo-only hover, use a shared native component with a clipped, centered Stack in Default and Hover. Set the instance and inner photo to Fill on both axes inside the existing aspect-ratio frame. Bind the image property to the original CMS field on each instance, including related records. Remove any superseded dimming effect. A scale change from 1 to 1.06 over 0.5 s gives a subtle zoom. Check the original crop on leave, a second CMS record, and the linked page after clicking the image.

For an up-right arrow, clip two identical glyphs in an icon-sized window. Move the resting glyph up and right, and bring the incoming glyph from below and left by the same distance. Animate the pins on the frame wrappers and travel at least the width of the clip to hide the incoming glyph completely at rest. Verify pointer entry, card boundaries, and the story link in Framer Preview.

## Service detail pages from one CMS template

Bind the hero photo and short visit facts to the service record. Keep the overview and cleaning approach in the reading column and group the scope, timing and preparation next to it. Use CMS List fields to repeat tasks, comparison pairs and FAQs. Show optional sections only when their lists contain items. Pass each FAQ item into the existing native accordion's question and answer controls. Keep related cards linked to the repeated service slug and quote buttons linked to the project's existing estimate flow. Check a populated record, a record without a comparison, and one opened FAQ in Preview.

For Washora's explicitly requested homepage comparison reuse, use linked Results Comparison instances with service variants. Bind separate photos to Before and After or send one composite to the existing split-photo input. Let the CMS record choose the mode. Keep the photo caption outside the slider, reserve the existing slider's minimum height at every breakpoint, and drag the handle in Preview to confirm the reveal.

Before relaxing a required field that editors cannot fill, trace its bindings on all template variants. If it only feeds hidden legacy content and a separate field supplies the visible content, make the legacy field optional. Preserve saved values and active field requirements. Preview a record before and after the schema change.

## Editable fallback for a CMS collection limit

Keep the active CMS until the user chooses a plan and requests a conversion. Check the current collection limit against [Framer pricing](https://www.framer.com/pricing). For a collection that can become manually edited content, create a native component with an exposed List variable. Keep the linked card or comparison interface, responsive layout, and interactions. Put the list on the primary component instance and inherit the content at smaller breakpoints. Bind the repeated children to the list items and keep each record’s text, paired images, alt text, and order together.

Copy the latest records, then compare the existing and fallback layouts at each breakpoint. Check each selector and any before-and-after interaction. Keep one active source. A hidden fallback can stay ready in the template. For a requested conversion, remove a superseded collection only after its content and dependents have been verified. The template owner still chooses the site plan in Framer.

## Before and after on a project page

Keep the Before and After images, alt text and captions on the same CMS record. Reuse the service template’s reading width, header, shared booking form and footer when requested. Preserve project-specific headings and links. A finished photo alone can remain in the gallery. Hide the comparison wrapper, including its padding and controls, if either required image is missing.

Use the project's native comparison or labeled panels. Preserve an explicitly authorized external slider only within its approved scope. For matched photos, align the camera angle, crop and focal point at each size. Mark approved stock examples visibly beside the images so unrelated photos cannot be mistaken for a documented result.

Check two different records, a missing image, an unusually long caption and the next-project link. Test any draggable handle at both ends, vertical scrolling on touch and access to both views by keyboard.

## Project galleries from a CMS collection

Duplicate the CMS detail page inside the same Framer project, give the duplicate its own collection path, and use Swap collection. Check each automatic binding against the new collection. Framer can bind several unmatched text properties to Title. Reconnect the cover image, summary, formatted content, and metadata, and remove any copy or conditions that require data specific to the original collection.

Check related collection cards after swapping a detail page's main collection. On the repeated related item, select the original related collection's detail route and use the Slug property's Set variable menu to bind the repeated item's slug. The route picker may initially assign a single item for every card. Reload Preview and verify that the routes are distinct, then click through to the expected destination headings.

For an optional existing split-photo comparison, bind the component's split-photo input to a CMS image field and apply that field's Is set condition to the section wrapper. Preserve the original section and component styles. Preview an item with the image and an item with the field empty.

For a CMS-only conversion, record the original layout at desktop and phone widths before editing. Keep the original section, row stacks, and card component. For a fixed composition with a full-width featured card and paired rows, place a one-item collection list in each existing slot and filter it by a stable CMS card number. Bind the number, caption, title, and image to the record, and keep the CMS detail link on the repeated item. The list, repeated item, and card all use Fill width so the original slot controls the dimensions. Compare the same scroll positions in Preview and follow a card to its detail page.

## Manually controlled testimonial carousel

Store each quote in an editable string control. Put the active quote in the stack so its content sets the height, and keep inactive quotes absolutely positioned, transparent, and hidden from assistive technology. Give the quote area a minimum height where needed to steady the controls, and let longer text grow the layout.

For changing portraits, give the same variant action control of both the quote and the image. Bind one image control per slide and use equal image proportions so the art column stays steady. Put the active portrait in the stack and crossfade the inactive layers over the same backdrop. If Preview retains the original offset on a layer whose variant resets its translation to zero, remove the translation in all states and keep the fade.

Use native Previous and Next buttons with accessible names and variant actions. Display the current position and announce the active quote in a polite live region. Verify each quote and portrait pair, wraparound in both directions, keyboard activation, and the longest quote at the narrowest breakpoint. Check counters and labels in every variant when changing the background, because text overrides can retain the old color.

When a portrait is a review selector, resize the repeated outer cell and let the button fill it. Match the cell sizes and gaps across any CMS and editable fallback versions. Check that the complete row fits at the narrowest phone width and that clicking each full-size target changes both the selected ring and the shared review.
