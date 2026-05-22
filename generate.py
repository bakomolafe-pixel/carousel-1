#!/usr/bin/env python3
"""
Midas Advantage - Instagram Carousel Generator
Generates 12 carousels x 5 slides = 60 SVG files in `carousels/`.

Design system (inspired by attached references):
  - 1080 x 1350 portrait (IG 4:5)
  - Pale pink background for content + CTA
  - Black background for cover hooks
  - Big bold dark-red headlines, black rounded boxes with white body
  - Header: "M" logo + "Midas Advantage" + "Follow my account"
  - Footer: "@midasadvantage" (left) and "Save this post" with bookmark (right)
  - Gold accent (Midas touch) on dark slides; red on light slides
"""

from __future__ import annotations
import os
import re
import textwrap
from dataclasses import dataclass, field
from typing import List, Optional

# ---------- canvas + palette ----------
W, H = 1080, 1350
PINK = "#F8E9EC"
DARK = "#0E0E0E"
RED = "#B91538"
RED_DARK = "#7E0E27"
GOLD = "#D4AF37"
WHITE = "#FFFFFF"
INK = "#1A1A1A"
SOFT = "#E9CFD3"  # accent stripe / shadow

OUT_ROOT = os.path.join(os.path.dirname(__file__), "carousels")

# ---------- helpers ----------

def esc(s: str) -> str:
    return (s.replace("&", "&amp;")
             .replace("<", "&lt;")
             .replace(">", "&gt;"))


def wrap(text: str, max_chars: int) -> List[str]:
    """Soft-wrap text to a max char width, preserving explicit \\n breaks."""
    out: List[str] = []
    for para in text.split("\n"):
        if not para.strip():
            out.append("")
            continue
        out.extend(textwrap.wrap(para, width=max_chars, break_long_words=False))
    return out


def tspans(lines: List[str], x: int, line_height: int, first_dy: int = 0) -> str:
    parts = []
    for i, ln in enumerate(lines):
        dy = first_dy if i == 0 else line_height
        parts.append(f'<tspan x="{x}" dy="{dy}">{esc(ln)}</tspan>')
    return "".join(parts)


# ---------- shared chrome (header / footer) ----------

def header(theme: str = "light") -> str:
    """Top-left brand: 'M' mark + 'Midas Advantage' + 'Follow my account'."""
    if theme == "dark":
        mark_color = GOLD
        sub_color = WHITE
    else:
        mark_color = RED
        sub_color = INK
    return f'''
  <g transform="translate(60,90)">
    <text x="0" y="0" font-family="'Arial Black','Helvetica Neue',Helvetica,Arial,sans-serif"
          font-weight="900" font-size="58" fill="{mark_color}"
          letter-spacing="-2">M</text>
    <text x="62" y="-8" font-family="'Helvetica Neue',Helvetica,Arial,sans-serif"
          font-weight="700" font-size="22" fill="{sub_color}">Midas Advantage</text>
    <text x="62" y="18" font-family="'Helvetica Neue',Helvetica,Arial,sans-serif"
          font-weight="400" font-size="20" fill="{sub_color}" opacity="0.85">Follow my account</text>
  </g>
'''


def footer(theme: str = "light") -> str:
    """Bottom-left handle, bottom-right save-this-post."""
    if theme == "dark":
        text_color = WHITE
        accent = GOLD
    else:
        text_color = RED_DARK
        accent = RED_DARK

    paper_plane = f'''
    <g transform="translate(305,-18)" stroke="{accent}" stroke-width="3" fill="none" stroke-linejoin="round" stroke-linecap="round">
      <path d="M0 12 L34 0 L24 30 L18 18 Z"/>
      <path d="M-14 6 L12 -2 L8 14 Z"/>
    </g>'''

    bookmark = f'''
    <g transform="translate(-50,-32)" fill="{accent}">
      <path d="M0 0 H32 V40 L16 30 L0 40 Z"/>
    </g>'''

    return f'''
  <g transform="translate(60,{H-90})">
    <text x="0" y="0" font-family="'Helvetica Neue',Helvetica,Arial,sans-serif"
          font-weight="700" font-size="26" fill="{text_color}">@midasadvantage</text>
    {paper_plane}
  </g>
  <g transform="translate({W-80},{H-90})" text-anchor="end">
    <text x="0" y="0" font-family="'Helvetica Neue',Helvetica,Arial,sans-serif"
          font-weight="700" font-size="26" fill="{text_color}">Save this post</text>
    {bookmark}
  </g>
'''


# ---------- slide templates ----------

def svg_open(bg: str) -> str:
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" '
            f'width="{W}" height="{H}" preserveAspectRatio="xMidYMid meet" '
            f'role="img" aria-label="Midas Advantage carousel slide">\n'
            f'  <rect width="{W}" height="{H}" fill="{bg}"/>\n')


def svg_close() -> str:
    return '</svg>\n'


def cover_slide(eyebrow: str, title_lines: List[str], decoration: str = "hashtag") -> str:
    """Bold dark cover with massive title and decorative element."""
    parts = [svg_open(DARK)]

    # subtle vignette
    parts.append(f'<rect x="0" y="0" width="{W}" height="{H}" fill="url(#vig)"/>')
    parts.append('<defs><radialGradient id="vig" cx="50%" cy="50%" r="75%">'
                 f'<stop offset="60%" stop-color="{DARK}" stop-opacity="0"/>'
                 f'<stop offset="100%" stop-color="#000" stop-opacity="0.6"/>'
                 '</radialGradient></defs>')

    # eyebrow pill
    if eyebrow:
        pill_w = 12 * len(eyebrow) + 80
        pill_x = (W - pill_w) // 2
        parts.append(
            f'<g transform="translate({pill_x},190)">'
            f'<rect width="{pill_w}" height="56" rx="28" fill="#2A2A2A"/>'
            f'<text x="{pill_w//2}" y="38" text-anchor="middle" '
            f'font-family="\'Helvetica Neue\',Helvetica,Arial,sans-serif" '
            f'font-weight="600" font-size="24" fill="{WHITE}">{esc(eyebrow)}</text>'
            f'</g>'
        )

    parts.append(header("dark"))

    # title block - center, big, alternating white/red lines
    y_start = 540
    line_h = 110
    n = len(title_lines)
    total = (n - 1) * line_h
    y0 = y_start + (440 - total) // 2

    for i, (text, color) in enumerate(title_lines):
        parts.append(
            f'<text x="{W//2}" y="{y0 + i*line_h}" text-anchor="middle" '
            f'font-family="\'Arial Black\',\'Helvetica Neue\',Impact,sans-serif" '
            f'font-weight="900" font-size="92" fill="{color}" letter-spacing="-2">'
            f'{esc(text)}</text>'
        )

    # decoration
    if decoration == "hashtag":
        parts.append(
            f'<g transform="translate(820,520) rotate(15)" stroke="{RED}" stroke-width="22" stroke-linecap="round" fill="none">'
            f'<line x1="-30" y1="0" x2="90" y2="0"/>'
            f'<line x1="-30" y1="50" x2="90" y2="50"/>'
            f'<line x1="10" y1="-30" x2="10" y2="80"/>'
            f'<line x1="50" y1="-30" x2="50" y2="80"/>'
            f'</g>'
        )
    elif decoration == "bookmark-big":
        parts.append(
            f'<g transform="translate({W//2 - 60},1080)" fill="{WHITE}">'
            f'<path d="M0 0 H120 V160 L60 120 L0 160 Z"/>'
            f'</g>'
        )
    elif decoration == "play":
        parts.append(
            f'<g transform="translate({W//2 - 70},1060)" fill="{RED}">'
            f'<polygon points="0,0 140,80 0,160"/>'
            f'</g>'
        )
    elif decoration == "spark":
        parts.append(
            f'<g transform="translate({W//2},1100)" stroke="{GOLD}" stroke-width="10" stroke-linecap="round">'
            f'<line x1="-60" y1="0" x2="60" y2="0"/>'
            f'<line x1="0" y1="-60" x2="0" y2="60"/>'
            f'<line x1="-42" y1="-42" x2="42" y2="42"/>'
            f'<line x1="-42" y1="42" x2="42" y2="-42"/>'
            f'</g>'
        )

    parts.append(footer("dark"))
    parts.append(svg_close())
    return "".join(parts)


def content_slide(number: str, heading: str, body: str, swipe: Optional[str] = None) -> str:
    """Light slide: red number + heading on top, black rounded box with white body."""
    parts = [svg_open(PINK)]
    parts.append(header("light"))

    # heading
    head_lines = wrap(heading.upper(), 22)
    head_y = 360
    head_line_h = 88
    full_head = f"{number} {head_lines[0]}" if head_lines else number
    # render number+first line, then remaining lines
    parts.append(
        f'<text x="{W//2}" y="{head_y}" text-anchor="middle" '
        f'font-family="\'Arial Black\',\'Helvetica Neue\',Impact,sans-serif" '
        f'font-weight="900" font-size="72" fill="{RED}" letter-spacing="-1">'
        f'{esc(full_head)}</text>'
    )
    for i, ln in enumerate(head_lines[1:], start=1):
        parts.append(
            f'<text x="{W//2}" y="{head_y + i*head_line_h}" text-anchor="middle" '
            f'font-family="\'Arial Black\',\'Helvetica Neue\',Impact,sans-serif" '
            f'font-weight="900" font-size="72" fill="{RED}" letter-spacing="-1">'
            f'{esc(ln)}</text>'
        )

    # black rounded body box
    body_lines = wrap(body, 26)
    box_pad_x, box_pad_y = 70, 60
    line_h = 60
    # 42px Helvetica bold averages ~24px per glyph; pad generously
    text_w = max(len(ln) for ln in body_lines) * 25
    box_w = min(W - 100, max(820, text_w + box_pad_x * 2))
    box_h = box_pad_y * 2 + line_h * len(body_lines)
    box_x = (W - box_w) // 2
    box_y = head_y + len(head_lines) * head_line_h + 60

    parts.append(
        f'<rect x="{box_x}" y="{box_y}" width="{box_w}" height="{box_h}" rx="48" fill="{DARK}"/>'
    )
    text_x = box_x + box_pad_x
    text_y = box_y + box_pad_y + 44
    for i, ln in enumerate(body_lines):
        parts.append(
            f'<text x="{text_x}" y="{text_y + i*line_h}" '
            f'font-family="\'Helvetica Neue\',Helvetica,Arial,sans-serif" '
            f'font-weight="700" font-size="42" fill="{WHITE}">{esc(ln)}</text>'
        )

    # optional swipe pill
    if swipe:
        pill_w = 18 * len(swipe) + 120
        pill_w = min(pill_w, W - 160)
        pill_x = (W - pill_w) // 2
        pill_y = H - 220
        parts.append(
            f'<g transform="translate({pill_x},{pill_y})">'
            f'<rect width="{pill_w}" height="74" rx="37" fill="{RED}"/>'
            f'<text x="{pill_w//2}" y="49" text-anchor="middle" '
            f'font-family="\'Helvetica Neue\',Helvetica,Arial,sans-serif" '
            f'font-weight="800" font-size="28" fill="{WHITE}">{esc(swipe)}</text>'
            f'</g>'
        )

    parts.append(footer("light"))
    parts.append(svg_close())
    return "".join(parts)


def cta_slide(big_lines: List[str], sub: str = "", style: str = "light") -> str:
    """Final slide: big bold call-to-action with a giant bookmark."""
    if style == "dark":
        bg = DARK
        big_color = WHITE
        accent_color = RED
        sub_color = WHITE
    else:
        bg = PINK
        big_color = RED_DARK
        accent_color = RED
        sub_color = INK

    parts = [svg_open(bg)]
    parts.append(header(style))

    # big lines
    n = len(big_lines)
    line_h = 96
    y0 = 560 - ((n - 1) * line_h) // 2
    for i, ln in enumerate(big_lines):
        col = accent_color if (i == n - 1 and n > 1) else big_color
        parts.append(
            f'<text x="{W//2}" y="{y0 + i*line_h}" text-anchor="middle" '
            f'font-family="\'Arial Black\',\'Helvetica Neue\',Impact,sans-serif" '
            f'font-weight="900" font-size="80" fill="{col}" letter-spacing="-1.5">'
            f'{esc(ln)}</text>'
        )

    # bookmark mega icon
    bm_x = W // 2 - 80
    bm_y = y0 + n * line_h + 40
    parts.append(
        f'<g transform="translate({bm_x},{bm_y})" fill="{accent_color}">'
        f'<path d="M0 0 H160 V210 L80 158 L0 210 Z"/>'
        f'</g>'
    )

    if sub:
        parts.append(
            f'<text x="{W//2}" y="{bm_y + 280}" text-anchor="middle" '
            f'font-family="\'Helvetica Neue\',Helvetica,Arial,sans-serif" '
            f'font-weight="600" font-size="28" fill="{sub_color}">{esc(sub)}</text>'
        )

    parts.append(footer(style))
    parts.append(svg_close())
    return "".join(parts)


# ---------- content for all 12 carousels ----------

@dataclass
class Slide:
    kind: str          # "cover" | "content" | "cta"
    data: dict = field(default_factory=dict)

@dataclass
class Carousel:
    folder: str
    title: str
    slides: List[Slide]


def C(folder, title, slides):
    return Carousel(folder=folder, title=title, slides=slides)


CAROUSELS: List[Carousel] = [

    # 1 - 5 Signs Your Website Is Costing You Customers
    C("01-website-costing-customers", "5 Signs Your Website Is Costing You Customers", [
        Slide("cover", dict(
            eyebrow="Web design that pays you back",
            title_lines=[("5 SIGNS", WHITE), ("YOUR WEBSITE", WHITE),
                         ("IS COSTING YOU", WHITE), ("CUSTOMERS", RED)],
            decoration="hashtag")),
        Slide("content", dict(number="1.", heading="Slow load time",
            body="Every 1-second delay drops conversions by 7%. If your site loads in 4+ seconds, you are losing buyers before the page even appears.",
            swipe="Swipe to see what to fix next ->")),
        Slide("content", dict(number="2.", heading="No clear CTA",
            body="Visitors land, scroll, and leave because nothing tells them what to do next. One page. One goal. One button.",
            swipe="Keep going ->")),
        Slide("content", dict(number="3.", heading="Not mobile friendly",
            body="70% of your traffic is mobile. If they have to pinch, zoom or rotate, they are gone in 5 seconds.",
            swipe="One more sign ->")),
        Slide("cta", dict(big_lines=["WANT A SITE", "THAT ACTUALLY", "CONVERTS?"],
                          sub="DM us 'WEB' and we will audit yours for free.",
                          style="light")),
    ]),

    # 2 - 0 to 6-Figures in 90 Days
    C("02-zero-to-six-figures", "Zero to 6-Figures in 90 Days (Case Study)", [
        Slide("cover", dict(
            eyebrow="Real client. Real numbers.",
            title_lines=[("FROM ZERO", WHITE), ("TO 6-FIGURES", RED),
                         ("IN 90 DAYS", WHITE)],
            decoration="spark")),
        Slide("content", dict(number="DAY 0.", heading="The starting point",
            body="A small skincare brand. No website. 240 IG followers. Zero online sales. Just a phone full of WhatsApp orders.",
            swipe="Swipe ->")),
        Slide("content", dict(number="DAY 30.", heading="Foundation built",
            body="New logo system, conversion-first website, content pillars and a 30-day post calendar. The brand finally looked like it sells.",
            swipe="Keep going ->")),
        Slide("content", dict(number="DAY 90.", heading="The results",
            body="4,500 followers. 1.2M Naira in tracked online revenue. 38% repeat-buyer rate. Same product. New system.",
            swipe="One more ->")),
        Slide("cta", dict(big_lines=["YOUR BRAND", "COULD BE NEXT."],
                          sub="DM 'GROW' to book a free 20-minute strategy call.",
                          style="light")),
    ]),

    # 3 - 7 Graphic Design Mistakes
    C("03-graphic-design-mistakes", "7 Graphic Design Mistakes Killing Your Credibility", [
        Slide("cover", dict(
            eyebrow="Design that earns trust",
            title_lines=[("7 DESIGN", WHITE), ("MISTAKES", RED),
                         ("KILLING YOUR", WHITE), ("CREDIBILITY", WHITE)],
            decoration="hashtag")),
        Slide("content", dict(number="1.", heading="Too many fonts",
            body="More than two fonts and your brand looks like a school project. One for headlines. One for body. That is the rule.",
            swipe="Swipe ->")),
        Slide("content", dict(number="2.", heading="Random colors",
            body="If every post uses different colors, no one remembers you. Pick 3 brand colors and use them everywhere. Boring is good.",
            swipe="Keep going ->")),
        Slide("content", dict(number="3.", heading="No hierarchy",
            body="If everything shouts, nothing is heard. Big headline. Medium subhead. Small body. Eyes need a path to follow.",
            swipe="One more ->")),
        Slide("cta", dict(big_lines=["NEED A BRAND", "THAT LOOKS", "LIKE MONEY?"],
                          sub="DM 'BRAND' for our design package menu.",
                          style="light")),
    ]),

    # 4 - Behind the Scenes: A Website in 7 Days
    C("04-website-in-7-days", "Behind the Scenes: A Website in 7 Days", [
        Slide("cover", dict(
            eyebrow="Behind the scenes",
            title_lines=[("A WEBSITE", WHITE), ("IN 7 DAYS", RED),
                         ("FROM BRIEF", WHITE), ("TO LAUNCH", WHITE)],
            decoration="spark")),
        Slide("content", dict(number="DAY 1-2.", heading="Discovery",
            body="We map your offer, your buyer, and the one action the site must drive. No design yet. Just clarity.",
            swipe="Swipe ->")),
        Slide("content", dict(number="DAY 3-5.", heading="Design and build",
            body="Wireframes turn into a clean Figma design. Approved screens become a fast, mobile-first website you can actually edit.",
            swipe="Keep going ->")),
        Slide("content", dict(number="DAY 6-7.", heading="Test and launch",
            body="Speed test, mobile test, form test, payment test. We push live, hand over the keys, and walk you through the dashboard.",
            swipe="One more ->")),
        Slide("cta", dict(big_lines=["YOUR SITE.", "LIVE NEXT", "WEEK."],
                          sub="DM 'WEB' to lock in a 7-day build slot.",
                          style="light")),
    ]),

    # 5 - Anatomy of a Viral Social Media Post
    C("05-viral-post-anatomy", "Anatomy of a Viral Social Media Post", [
        Slide("cover", dict(
            eyebrow="Viral is built, not lucky",
            title_lines=[("ANATOMY", WHITE), ("OF A VIRAL", WHITE),
                         ("POST", RED)],
            decoration="play")),
        Slide("content", dict(number="1.", heading="The hook",
            body="The first 2 seconds decide everything. Open with a bold claim, a number, or a problem people are silently fighting.",
            swipe="Swipe ->")),
        Slide("content", dict(number="2.", heading="The story",
            body="One person. One change. One lesson. Stories travel further than tips because people share themselves, not facts.",
            swipe="Keep going ->")),
        Slide("content", dict(number="3.", heading="The save trigger",
            body="End with a list, a checklist, or a 'send this to a friend who needs it'. Saves and shares are what the algorithm rewards.",
            swipe="One more ->")),
        Slide("cta", dict(big_lines=["WE BUILD", "POSTS THAT", "TRAVEL."],
                          sub="DM 'SMM' for our content management plans.",
                          style="light")),
    ]),

    # 6 - Video Editing Secrets
    C("06-video-editing-secrets", "Video Editing Secrets That Look 10x More Expensive", [
        Slide("cover", dict(
            eyebrow="Edit like a 6-figure studio",
            title_lines=[("VIDEO EDITS", WHITE), ("THAT LOOK", WHITE),
                         ("10X MORE", RED), ("EXPENSIVE", WHITE)],
            decoration="play")),
        Slide("content", dict(number="1.", heading="J-cuts and L-cuts",
            body="Let audio start before the cut, or run after it. Suddenly your video feels like a film, not a slideshow.",
            swipe="Swipe ->")),
        Slide("content", dict(number="2.", heading="Color grading",
            body="A cohesive color look across every clip is the single biggest 'expensive' upgrade. One LUT. Every shot. Done.",
            swipe="Keep going ->")),
        Slide("content", dict(number="3.", heading="Sound design",
            body="Whoosh on transitions. Subtle ambient under voice. Music that ducks when someone speaks. Ears sell quality before eyes do.",
            swipe="One more ->")),
        Slide("cta", dict(big_lines=["WE EDIT", "VIDEOS THAT", "SELL."],
                          sub="DM 'VIDEO' for our editing rate card.",
                          style="light")),
    ]),

    # 7 - Why You Need a Digital Partner, Not a Freelancer
    C("07-partner-not-freelancer", "Why You Need a Digital Partner, Not a Freelancer", [
        Slide("cover", dict(
            eyebrow="Read this before you hire",
            title_lines=[("STOP HIRING", WHITE), ("FREELANCERS.", RED),
                         ("HIRE A", WHITE), ("PARTNER.", WHITE)],
            decoration="hashtag")),
        Slide("content", dict(number="1.", heading="Tasks vs outcomes",
            body="A freelancer ships a task. A partner ships a result. One delivers a logo. The other delivers a brand that wins customers.",
            swipe="Swipe ->")),
        Slide("content", dict(number="2.", heading="One throat to choke",
            body="Web, design, video, social, all spread across 4 freelancers means 4 timelines and 4 excuses. A partner owns the whole outcome.",
            swipe="Keep going ->")),
        Slide("content", dict(number="3.", heading="Long game",
            body="Partners care about month 6, not just this week. They optimise, report, and grow with you because your win is theirs.",
            swipe="One more ->")),
        Slide("cta", dict(big_lines=["BE A CLIENT.", "NOT A", "PROJECT MANAGER."],
                          sub="DM 'PARTNER' to see how we work.",
                          style="light")),
    ]),

    # 8 - The Real Cost of Cheap Design
    C("08-cost-of-cheap-design", "The Real Cost of Cheap Design", [
        Slide("cover", dict(
            eyebrow="Cheap is the most expensive option",
            title_lines=[("THE REAL", WHITE), ("COST OF", WHITE),
                         ("CHEAP", RED), ("DESIGN", WHITE)],
            decoration="spark")),
        Slide("content", dict(number="1.", heading="You lose trust",
            body="Buyers judge in 0.05 seconds. Cheap design says 'cheap product'. The cheapest logo is the one that scares buyers away.",
            swipe="Swipe ->")),
        Slide("content", dict(number="2.", heading="You lose sales",
            body="Bad design hurts conversion across every channel. Same offer, better design, often doubles checkout rate. We have measured it.",
            swipe="Keep going ->")),
        Slide("content", dict(number="3.", heading="You pay twice",
            body="Cheap design always gets redone. So you spend the budget twice and lose the months in between. Buy it right the first time.",
            swipe="One more ->")),
        Slide("cta", dict(big_lines=["DESIGN IS NOT", "AN EXPENSE.", "IT IS LEVERAGE."],
                          sub="DM 'DESIGN' for our brand starter pack.",
                          style="light")),
    ]),

    # 9 - Content Pillars 101
    C("09-content-pillars-101", "Content Pillars 101 (What to Post)", [
        Slide("cover", dict(
            eyebrow="Stop guessing what to post",
            title_lines=[("CONTENT", WHITE), ("PILLARS", RED),
                         ("101", WHITE)],
            decoration="hashtag")),
        Slide("content", dict(number="1.", heading="Educate",
            body="Teach the thing your buyer is googling at midnight. Tutorials, breakdowns, mistakes to avoid. This builds authority fast.",
            swipe="Swipe ->")),
        Slide("content", dict(number="2.", heading="Entertain",
            body="Memes, behind the scenes, storytime. This is how strangers become followers. Skip this pillar and you stay invisible.",
            swipe="Keep going ->")),
        Slide("content", dict(number="3.", heading="Convert",
            body="Offers, testimonials, case studies, before and afters. The pillar that pays the bills. About 20% of your posts. No more.",
            swipe="One more ->")),
        Slide("cta", dict(big_lines=["STEAL OUR", "CONTENT", "CALENDAR."],
                          sub="DM 'PILLARS' and we will send the template.",
                          style="light")),
    ]),

    # 10 - Before & After: 3 Brand Glow-Ups
    C("10-brand-glow-ups", "Before and After: 3 Brand Glow-Ups", [
        Slide("cover", dict(
            eyebrow="Real glow-ups, real results",
            title_lines=[("3 BRAND", WHITE), ("GLOW-UPS", RED),
                         ("BEFORE", WHITE), ("AND AFTER", WHITE)],
            decoration="spark")),
        Slide("content", dict(number="1.", heading="Skincare brand",
            body="Old: 7 fonts, blurry logo, no website. New: clean wordmark, 3-color system, conversion site. Sales x3 in 60 days.",
            swipe="Swipe ->")),
        Slide("content", dict(number="2.", heading="Coaching business",
            body="Old: stock photos, generic IG. New: signature visual style, branded reels covers, lead magnet site. Bookings up 4x.",
            swipe="Keep going ->")),
        Slide("content", dict(number="3.", heading="Local restaurant",
            body="Old: faded menu photos. New: shot-on-iPhone food reels, branded grid, online ordering page. Weekend rush sold out.",
            swipe="One more ->")),
        Slide("cta", dict(big_lines=["READY FOR", "YOUR GLOW-UP?"],
                          sub="DM 'GLOWUP' to start your brand audit.",
                          style="light")),
    ]),

    # 11 - The 5-Second Rule on Your Website
    C("11-five-second-rule", "The 5-Second Rule on Your Website", [
        Slide("cover", dict(
            eyebrow="The fastest way to lose a buyer",
            title_lines=[("THE 5-SECOND", WHITE), ("RULE", RED),
                         ("ON YOUR", WHITE), ("WEBSITE", WHITE)],
            decoration="hashtag")),
        Slide("content", dict(number="Q1.", heading="Who are you?",
            body="In 5 seconds a stranger should know your name and what you do. If your hero section is poetry, you are losing money.",
            swipe="Swipe ->")),
        Slide("content", dict(number="Q2.", heading="What do I get?",
            body="State the outcome, not the feature. Not 'web design services' but 'a site that turns visitors into paying customers'.",
            swipe="Keep going ->")),
        Slide("content", dict(number="Q3.", heading="What do I do next?",
            body="One button, above the fold, impossible to miss. Book, buy, or chat. If a visitor has to think, the visitor leaves.",
            swipe="One more ->")),
        Slide("cta", dict(big_lines=["FAIL THE 5-SEC", "TEST AND YOU", "LOSE THE SALE."],
                          sub="DM 'AUDIT' for a free 5-second site review.",
                          style="light")),
    ]),

    # 12 - Reels vs Static Posts in 2026
    C("12-reels-vs-static-2026", "Reels vs Static Posts in 2026", [
        Slide("cover", dict(
            eyebrow="What is actually working now",
            title_lines=[("REELS", RED), ("VS", WHITE),
                         ("STATIC POSTS", WHITE), ("IN 2026", WHITE)],
            decoration="play")),
        Slide("content", dict(number="1.", heading="Reels win reach",
            body="Reels still get pushed to non-followers. They are how strangers find you. If you want growth, post 3 reels a week minimum.",
            swipe="Swipe ->")),
        Slide("content", dict(number="2.", heading="Static wins saves",
            body="Carousels and quote posts still beat reels for saves and shares. They build authority and live in the explore feed for weeks.",
            swipe="Keep going ->")),
        Slide("content", dict(number="3.", heading="The combo wins",
            body="Reels for reach. Carousels for saves. Stories for trust. The brands winning in 2026 are not picking. They are stacking.",
            swipe="One more ->")),
        Slide("cta", dict(big_lines=["WE RUN THE", "WHOLE STACK", "FOR YOU."],
                          sub="DM 'STACK' for our 2026 content plans.",
                          style="light")),
    ]),
]


# ---------- render ----------

def render_slide(slide: Slide) -> str:
    if slide.kind == "cover":
        return cover_slide(**slide.data)
    if slide.kind == "content":
        return content_slide(**slide.data)
    if slide.kind == "cta":
        return cta_slide(**slide.data)
    raise ValueError(f"unknown slide kind: {slide.kind}")


def main():
    os.makedirs(OUT_ROOT, exist_ok=True)
    total = 0
    index_lines = ["# Midas Advantage - Carousel Index", ""]
    for ci, c in enumerate(CAROUSELS, start=1):
        folder = os.path.join(OUT_ROOT, c.folder)
        os.makedirs(folder, exist_ok=True)
        index_lines.append(f"## {ci:02d}. {c.title}")
        index_lines.append(f"Folder: `carousels/{c.folder}/`")
        index_lines.append("")
        for si, slide in enumerate(c.slides, start=1):
            svg = render_slide(slide)
            fp = os.path.join(folder, f"slide-{si}.svg")
            with open(fp, "w", encoding="utf-8") as f:
                f.write(svg)
            total += 1
            index_lines.append(f"- slide-{si}.svg ({slide.kind})")
        index_lines.append("")
    print(f"Wrote {total} SVG slides to {OUT_ROOT}")
    return index_lines


if __name__ == "__main__":
    main()
