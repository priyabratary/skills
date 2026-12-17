---
name: framer-effects
description: Choose, build, tune, and verify native Framer effects for layer and text entrances, scroll motion, gestures, loops, page transitions, layout changes, tickers, carousels, and lightboxes. Use when a Framer site needs motion or an existing effect needs fixing.
---

# Native Framer effects

Match the supplied motion reference and preserve the existing layout, components, CMS bindings, and links. Settle the static composition first. Apply motion to the layer that should move, and keep its layout frame in place. Use native canvas effects and component interactions.

## Effect catalog

| Effect | Use and check |
| --- | --- |
| **Appear** | Animate a layer into its resting state. Use On Appear for a hero entrance and Layer in View or Section in View for a reveal farther down the page. Set opacity, offset, scale, or rotation in Enter. Configure Replay only when another pass is intended. |
| **Text** | Reveal a text layer by character, word, or line. Choose a trigger and check timing against the longest copy and narrowest line wrapping. |
| **Scroll Animation** | Start a timed animation when a layer or section crosses a viewport trigger. Use Appear’s scroll triggers where the current editor groups these controls. |
| **Scroll Transform** | Map scroll progress to position, scale, rotation, or opacity. Check both ends of the scrub range and the resting state when the visitor stops scrolling. |
| **Scroll Speed (Parallax)** | Move a layer at a different speed from page scroll. Clip photo movement within its frame and check the full range for exposed edges. |
| **Scroll Variant** | Switch component states according to direction, visibility, or a named section. Verify each section target and test moving backward through the sequence. |
| **Hover** | Keep the target still and animate its contents. Use a clipped inner photo for zoom or paired arrows for a directional slide. Preserve essential feedback on focus and touch. |
| **Press** | Give immediate pointer-down or touch feedback. Keep the action and its target in place through release. |
| **Drag** | Constrain a draggable item to its intended area. Choose momentum and snap-back deliberately, and provide another way to act if dragging is essential. |
| **Loop** | Repeat decorative motion. Check the seam, repeat delay, offscreen behavior, and reduced motion. Keep reading and interaction comfortable. |
| **Page Effects** | Animate navigation between pages. Use the Home breakpoint for All Pages effects. Verify direct arrival, link navigation, and Back. |
| **Flow Effect** | Animate size and position changes in a layout. Use the containing stack for an accordion and keep surrounding items in document flow. |
| **Ticker** | Loop a photo strip or ribbon continuously. Check the seam, hover speed, drag recovery and edge clipping at the narrowest width. |
| **Carousel** | Move between items with scrolling, snapping, or controls. Verify each destination and manual control. For autoplay, also check the return from the last item to the first. |
| **Lightbox** | Open media in an enlarged overlay. Check its background, close control, Escape, and focus return. |
| **Component variant transitions** | Coordinate several layers or states with a native interaction. Keep corresponding layers aligned between variants and verify every route into and out of each state. |

Read [motion recipes](references/recipes.md) for layered entrances, late reveals, footer images, counters, cursor photos, clipped photo zooms, responsive photo steps, sliding fills and arrows, rolling labels, drawers, accordions, full-width tickers and variant carousels. Check current controls against [Framer Academy’s animation overview](https://www.framer.com/academy/lessons/framer-animations-overview) and the [animation lessons](https://www.framer.com/academy/topics/animations).

## Verify motion

Replay from a new load in interactive Preview at desktop, tablet, and phone widths. Test direct and in-site navigation for page entrances, slow and fast scrolling for viewport effects, and keyboard and touch for interactions. Check that text stays readable and controls stay usable with [reduced motion](https://www.framer.com/help/articles/reduced-motion-settings/) enabled. Use screenshots to compare settled layout and inspect playback to confirm timing, replay, and direction. Report which checks were possible.
