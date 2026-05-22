# Midas Advantage - Instagram Carousels

12 storytelling carousels x 5 slides = **60 SVG slides**, ready to drop into Instagram.

> Midas Advantage - Digital Products & Services
> Web Design - Graphic Design - Video Editing - Social Media Management

## Design system

- **Canvas** 1080 x 1350 (Instagram 4:5 portrait)
- **Palette**
  - Pale pink `#F8E9EC` - content + CTA backgrounds
  - Black `#0E0E0E` - cover backgrounds + body text boxes
  - Red `#B91538` - headline accents, swipe pills
  - Deep red `#7E0E27` - footer text on light slides
  - Gold `#D4AF37` - "Midas" accent on dark slides
  - White `#FFFFFF`
- **Type**
  - `Arial Black` / Impact for headlines (big and bold)
  - `Helvetica Neue` for body and chrome
- **Templates**
  - `cover` - dark slide with eyebrow pill, multi-line bold title (last line in red), decoration (hashtag, play, spark, bookmark)
  - `content` - pink slide, big red number + heading, black rounded box with white body, optional red swipe pill
  - `cta` - pink slide with bold CTA stack, giant bookmark, supporting line and DM trigger
- **Chrome**
  - Header (top-left) - red/gold "M" mark + "Midas Advantage" + "Follow my account"
  - Footer - `@midasadvantage` with paper-plane icon (left), bookmark + "Save this post" (right)

## File layout

```
carousels/
  01-website-costing-customers/   slide-1.svg .. slide-5.svg
  02-zero-to-six-figures/         slide-1.svg .. slide-5.svg
  ...
  12-reels-vs-static-2026/        slide-1.svg .. slide-5.svg
generate.py                       single-source generator (edit + rerun)
preview.html                      browse all 60 slides in a grid
```

## Carousel index

| # | Topic | Pillar | Folder |
|---|-------|--------|--------|
| 01 | 5 Signs Your Website Is Costing You Customers | Web | `carousels/01-website-costing-customers/` |
| 02 | From Zero to 6-Figures in 90 Days (Case Study) | Full-stack | `carousels/02-zero-to-six-figures/` |
| 03 | 7 Graphic Design Mistakes Killing Your Credibility | Graphic Design | `carousels/03-graphic-design-mistakes/` |
| 04 | Behind the Scenes: A Website in 7 Days | Web | `carousels/04-website-in-7-days/` |
| 05 | Anatomy of a Viral Social Media Post | SMM | `carousels/05-viral-post-anatomy/` |
| 06 | Video Editing Secrets That Look 10x More Expensive | Video | `carousels/06-video-editing-secrets/` |
| 07 | Why You Need a Digital Partner, Not a Freelancer | Positioning | `carousels/07-partner-not-freelancer/` |
| 08 | The Real Cost of "Cheap" Design | Graphic Design | `carousels/08-cost-of-cheap-design/` |
| 09 | Content Pillars 101 (What to Post) | SMM | `carousels/09-content-pillars-101/` |
| 10 | Before and After: 3 Brand Glow-Ups | Brand + Web | `carousels/10-brand-glow-ups/` |
| 11 | The 5-Second Rule on Your Website | Web / UX | `carousels/11-five-second-rule/` |
| 12 | Reels vs Static Posts in 2026 | SMM + Video | `carousels/12-reels-vs-static-2026/` |

Every carousel follows the same storytelling arc:

1. **Hook (cover)** - dark slide, big claim, instantly stops the scroll
2. **Problem / Step 1** - sets the stakes
3. **Insight / Step 2** - delivers the value
4. **Insight / Step 3** - reinforces and pays off the hook
5. **CTA** - "DM us '<keyword>' ..." with a giant bookmark prompting saves

## How to edit and regenerate

All copy and layout live in `generate.py`. Edit the `CAROUSELS` list, then:

```bash
python3 generate.py
```

This rewrites every SVG in place. Open `preview.html` in a browser to visually QA the full set.

## How to publish

1. Convert each `slide-*.svg` to PNG/JPG at 1080 x 1350 (any tool: Figma import, `rsvg-convert`, Inkscape, online SVG-to-PNG).
2. Upload slide-1 .. slide-5 in order as a single Instagram carousel post.
3. Use the keyword in the CTA slide (e.g. `WEB`, `SMM`, `BRAND`) as the DM trigger.
