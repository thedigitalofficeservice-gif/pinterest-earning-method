#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Pinterest Earning Method — static site generator.
Reads src/content.py, writes a complete static website to dist/.
Zero runtime dependencies: plain HTML/CSS/JS. Deploy dist/ anywhere."""
import json, os, re, shutil, sys
from html import escape as esc

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
# Content source: per-item JSON files in src/content/ (edited via Sveltia CMS
# at /admin; see src/content_loader.py). Falls back to the legacy content.py
# module if the JSON content directory is absent. Both expose SITE,
# CATEGORIES, GUIDES and PAGES in identical shapes.
if os.path.isdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), "content", "guides")):
    import content_loader as content
else:
    import content

SITE = content.SITE
BASE = SITE["base_url"].rstrip("/")
REVIEW_DATE = "2026-11-09"          # ISO date of the previous full editorial review (unchanged legal pages)
REVIEW_LABEL = "November 2026"     # human-readable form shown on guide pages
NEW_DATE = "2026-11-30"             # reposition build date: new/changed pages carry this lastmod
# Per-page sitemap lastmod (P1 fix, applied 30 Nov 2026): pages changed in the
# reposition carry NEW_DATE; unchanged legal pages keep REVIEW_DATE.
PAGE_LASTMOD = {
    "/privacy-policy/": REVIEW_DATE,
    "/terms/": REVIEW_DATE,
    "/affiliate-disclosure/": REVIEW_DATE,
}
def page_lastmod(path):
    return PAGE_LASTMOD.get(path, NEW_DATE)
# Batch 2 (2 Dec 2026): decoupled sitemap-only lastmod overrides. Used ONLY in
# the sitemap loop below; page_lastmod() (JSON-LD dateModified) and feed.xml
# dates are deliberately untouched, so unchanged pages keep their dates.
SITEMAP_LASTMOD = {
    "/guides/which-pins-get-clicks/": "2026-12-02",
    "/guides/claim-website-pinterest-rich-pins/": "2026-12-02",
    # Batch 3 (2 Dec 2026): new checklist guide only; all other lastmods unchanged.
    "/guides/pinterest-seo-checklist/": "2026-12-02",
    # Batch 4 (2 Dec 2026): new no-blog earning guide only; all other lastmods unchanged.
    "/guides/make-money-on-pinterest-without-a-blog/": "2026-12-02",
    # Batch 5 (2 Dec 2026): new affiliate disclosure guide only; all other lastmods unchanged.
    "/guides/pinterest-affiliate-disclosure/": "2026-12-02",
    # Batch 6 (2 Dec 2026): new board strategy guide only; all other lastmods unchanged.
    "/guides/pinterest-board-strategy/": "2026-12-02",
    # Batch 7 (2 Dec 2026): new account suspended guide only; all other lastmods unchanged.
    "/guides/pinterest-account-suspended/": "2026-12-02",
    # Batch 8 (2 Dec 2026): new link blocked as spam guide only; all other lastmods unchanged.
    "/guides/pinterest-link-blocked-as-spam/": "2026-12-02",
    # Batch 10/11 entries superseded by the 3 Dec fix-build entries below.
    # Fix build (3 Dec 2026): Day-1 weakness fixes — diagrams, video embeds, calculator,
    # K1–K4 sections, citations. Sitemap lastmod only for pages whose content changed.
    "/guides/how-to-grow-on-pinterest/": "2026-12-03",
    "/guides/pinterest-trends-niche-research/": "2026-12-03",
    "/guides/our-pinterest-results/": "2026-12-03",
    "/guides/pinterest-analytics-explained/": "2026-12-03",
    "/guides/which-pins-get-clicks/": "2026-12-03",
    "/guides/video-pins-vs-image-pins/": "2026-12-03",
    "/guides/pinterest-pin-strategy/": "2026-12-03",
    "/guides/pinterest-seo-guide/": "2026-12-03",
    "/guides/pinterest-keyword-research/": "2026-12-03",
    "/guides/pinterest-mistakes-to-avoid/": "2026-12-03",
    "/guides/pinterest-business-account-setup/": "2026-12-03",
    "/guides/start-a-blog-pinterest-traffic/": "2026-12-03",
    "/guides/how-to-make-money-on-pinterest/": "2026-12-03",
    "/guides/pinterest-algorithm/": "2026-12-03",
    "/guides/why-pins-get-no-views/": "2026-12-03",
    "/guides/best-niches-for-pinterest/": "2026-12-03",
    "/guides/pinterest-affiliate-marketing-guide/": "2026-12-03",
    "/guides/amazon-associates-pinterest/": "2026-12-03",
    "/guides/aliexpress-affiliate-pinterest/": "2026-12-03",
    "/guides/google-adsense-pinterest-blog/": "2026-12-03",
    "/guides/sell-digital-products-pinterest/": "2026-12-03",
    "/guides/pinterest-for-youtube-creators/": "2026-12-03",
    "/guides/claim-website-pinterest-rich-pins/": "2026-12-03",
    "/guides/pinterest-seo-checklist/": "2026-12-03",
    "/guides/make-money-on-pinterest-without-a-blog/": "2026-12-03",
    "/guides/pinterest-affiliate-disclosure/": "2026-12-03",
    "/guides/pinterest-board-strategy/": "2026-12-03",
    "/guides/pinterest-account-suspended/": "2026-12-03",
    "/guides/pinterest-link-blocked-as-spam/": "2026-12-03",
    "/start-here/": "2026-12-03",
    "/guides/pinterest-impressions/": "2026-12-03",
    "/resources/": "2026-12-03",
    # Daily fix work (4 Dec 2026): meta trims, comparison table + Idea Pins section,
    # Creators to Watch note, Storefront paragraph, internal-link paragraphs.
    # Sitemap lastmod only for pages whose content changed today.
    "/": "2026-12-04",
    "/guides/pinterest-affiliate-disclosure/": "2026-12-04",
    "/guides/pinterest-impressions/": "2026-12-04",
    "/guides/which-pins-get-clicks/": "2026-12-04",
    "/guides/pinterest-account-suspended/": "2026-12-04",
    "/guides/aliexpress-affiliate-pinterest/": "2026-12-04",
    "/guides/pinterest-pin-strategy/": "2026-12-04",
    "/guides/video-pins-vs-image-pins/": "2026-12-04",
    "/guides/pinterest-trends-niche-research/": "2026-12-04",
    "/guides/amazon-associates-pinterest/": "2026-12-04",
    "/guides/sell-digital-products-pinterest/": "2026-12-04",
    "/guides/pinterest-for-youtube-creators/": "2026-12-04",
    "/guides/google-adsense-pinterest-blog/": "2026-12-04",
    # Low-value audit (4 Dec 2026): every content page audited and improved in
    # place — worked examples, tables, diagrams, FAQs, primary-source citations,
    # unverified claims removed/softened. Homepage prose + numbers strip added.
    "/guides/": "2026-12-04",
    "/about/": "2026-12-04",
    "/affiliate-disclosure/": "2026-12-04",
    "/contact/": "2026-12-04",
    "/privacy-policy/": "2026-12-04",
    "/resources/": "2026-12-04",
    "/start-here/": "2026-12-04",
    "/terms/": "2026-12-04",
    "/pinterest-analytics/": "2026-12-04",
    "/pinterest-earning/": "2026-12-04",
    "/pinterest-growth/": "2026-12-04",
    "/pinterest-seo/": "2026-12-04",
    "/pinterest-strategy/": "2026-12-04",
    "/guides/amazon-associates-pinterest/": "2026-12-04",
    "/guides/best-niches-for-pinterest/": "2026-12-04",
    "/guides/claim-website-pinterest-rich-pins/": "2026-12-04",
    "/guides/how-to-grow-on-pinterest/": "2026-12-04",
    "/guides/how-to-make-money-on-pinterest/": "2026-12-04",
    "/guides/make-money-on-pinterest-without-a-blog/": "2026-12-04",
    "/guides/our-pinterest-results/": "2026-12-04",
    "/guides/pinterest-affiliate-marketing-guide/": "2026-12-04",
    "/guides/pinterest-algorithm/": "2026-12-04",
    "/guides/pinterest-analytics-explained/": "2026-12-04",
    "/guides/pinterest-board-strategy/": "2026-12-04",
    "/guides/pinterest-business-account-setup/": "2026-12-04",
    "/guides/pinterest-keyword-research/": "2026-12-04",
    "/guides/pinterest-link-blocked-as-spam/": "2026-12-04",
    "/guides/pinterest-mistakes-to-avoid/": "2026-12-04",
    "/guides/pinterest-seo-checklist/": "2026-12-04",
    "/guides/pinterest-seo-guide/": "2026-12-04",
    "/guides/start-a-blog-pinterest-traffic/": "2026-12-04",
    "/guides/why-pins-get-no-views/": "2026-12-04",
    # Daily fix work (5 Dec 2026): brand-promotion section (pillar), print-on-demand
    # section (sell-digital), Dec 2026 shopping surfaces (affiliate guide),
    # seasonal-wording harmonisation (trends), Rich Pins 24h claim corrected (claim).
    "/guides/how-to-make-money-on-pinterest/": "2026-12-05",
    "/guides/sell-digital-products-pinterest/": "2026-12-05",
    "/guides/pinterest-affiliate-marketing-guide/": "2026-12-05",
    "/guides/pinterest-trends-niche-research/": "2026-12-05",
    "/guides/claim-website-pinterest-rich-pins/": "2026-12-05",
    # Daily fix work (6 Dec 2026): checklist Rich Pins 24h claim corrected,
    # algorithm myth FAQ (7-day boost / 35-second rule), Amazon internal links,
    # official sources added (which-pins, claim).
    "/guides/pinterest-seo-checklist/": "2026-12-06",
    "/guides/pinterest-algorithm/": "2026-12-06",
    "/guides/amazon-associates-pinterest/": "2026-12-06",
    "/guides/which-pins-get-clicks/": "2026-12-06",
    "/guides/claim-website-pinterest-rich-pins/": "2026-12-06",
    # Tool page (8 Dec 2026): new pin title & description checker guide.
    "/guides/pin-title-description-checker/": "2026-12-08",
    # AEO/GEO (8 Dec 2026): results page gained the "Cite this page" claim/evidence table.
    "/guides/our-pinterest-results/": "2026-12-08",
    # Migration prep (6 Dec 2026, NOT deployed): pages.dev base URL flip, F-1 FAQ
    # link rendering fix, homepage real-data visuals, "pins not showing up in
    # search" section. Sitemap lastmod only for pages whose content changed.
    "/": "2026-12-06",
    "/guides/why-pins-get-no-views/": "2026-12-06",
    "/guides/claim-website-pinterest-rich-pins/": "2026-12-06",
    # AEO/GEO package (12 Dec 2026): Pinterest vs Instagram guide + FAQ hub,
    # internal links added from four existing guides.
    "/guides/pinterest-vs-instagram/": "2026-12-12",
    "/faq/": "2026-12-12",
    "/guides/how-to-grow-on-pinterest/": "2026-12-12",
    "/guides/how-to-make-money-on-pinterest/": "2026-12-12",
    "/guides/start-a-blog-pinterest-traffic/": "2026-12-12",
    "/guides/why-pins-get-no-views/": "2026-12-12",
    # Free tools series (13 Dec 2026): 3 new tool guides + /tools/ hub,
    # internal links added from five existing guides.
    "/tools/": "2026-12-13",
    "/guides/pin-image-size-checker/": "2026-12-13",
    "/guides/pinterest-board-name-generator/": "2026-12-13",
    "/guides/pinterest-engagement-calculator/": "2026-12-13",
    "/guides/pinterest-pin-strategy/": "2026-12-13",
    "/guides/pinterest-board-strategy/": "2026-12-13",
    "/guides/pinterest-analytics-explained/": "2026-12-13",
    "/guides/pinterest-seo-checklist/": "2026-12-13",
    "/guides/pinterest-seo-guide/": "2026-12-13",
    # Owner site-walk fixes (13 Dec 2026): nav/hero tools, flagship tool,
    # real-data visuals varied across pages.
    "/": "2026-12-13",
    "/tools/": "2026-12-13",
    "/faq/": "2026-12-13",
    "/start-here/": "2026-12-13",
    "/guides/pinterest-keyword-title-generator/": "2026-12-13",
    "/guides/pinterest-impressions/": "2026-12-13",
    "/guides/pinterest-trends-niche-research/": "2026-12-13",
    "/guides/how-to-grow-on-pinterest/": "2026-12-13",
    "/guides/which-pins-get-clicks/": "2026-12-13",
    "/guides/pinterest-vs-instagram/": "2026-12-13",
    "/guides/pinterest-keyword-research/": "2026-12-13",
    "/guides/pinterest-pin-strategy/": "2026-12-13",
    # Six new tools (17 Dec 2026) + hub/homepage tool strips.
    "/": "2026-12-17",
    "/tools/": "2026-12-17",
    "/guides/pinterest-pin-description-generator/": "2026-12-17",
    "/guides/pinterest-hashtag-generator/": "2026-12-17",
    "/guides/pinterest-bio-generator/": "2026-12-17",
    "/guides/pinterest-username-generator/": "2026-12-17",
    "/guides/pinterest-content-calendar-template/": "2026-12-17",
    "/guides/pinterest-utm-link-builder/": "2026-12-17",
    # AdSense-rejection content fixes (22 Dec 2026): privacy GA4 accuracy,
    # duplicate stat trims, category hub intros, 7 guides strengthened.
    "/": "2026-12-22",
    "/privacy-policy/": "2026-12-22",
    "/faq/": "2026-12-22",
    "/start-here/": "2026-12-22",
    "/tools/": "2026-12-22",
    "/pinterest-analytics/": "2026-12-22",
    "/pinterest-earning/": "2026-12-22",
    "/pinterest-growth/": "2026-12-22",
    "/pinterest-seo/": "2026-12-22",
    "/pinterest-strategy/": "2026-12-22",
    "/guides/amazon-associates-pinterest/": "2026-12-22",
    "/guides/best-niches-for-pinterest/": "2026-12-22",
    "/guides/google-adsense-pinterest-blog/": "2026-12-22",
    "/guides/how-to-make-money-on-pinterest/": "2026-12-22",
    "/guides/pin-title-description-checker/": "2026-12-22",
    "/guides/pinterest-bio-generator/": "2026-12-22",
    "/guides/pinterest-bulk-pin-maker/": "2026-12-22",
    "/guides/pinterest-business-account-setup/": "2026-12-22",
    "/guides/pinterest-content-calendar-template/": "2026-12-22",
    "/guides/pinterest-for-youtube-creators/": "2026-12-22",
    "/guides/pinterest-keyword-title-generator/": "2026-12-22",
    "/guides/pinterest-mistakes-to-avoid/": "2026-12-22",
    "/guides/pinterest-pin-maker/": "2026-12-22",
    "/guides/pinterest-pin-strategy/": "2026-12-22",
    "/guides/pinterest-seo-checklist/": "2026-12-22",
    "/guides/pinterest-seo-guide/": "2026-12-22",
    "/guides/pinterest-username-generator/": "2026-12-22",
    "/guides/pinterest-vs-instagram/": "2026-12-22",
    "/guides/why-pins-get-no-views/": "2026-12-22",
}
def sitemap_lastmod(path):
    return SITEMAP_LASTMOD.get(path, page_lastmod(path))
# Netlify redirects for URLs removed in the 30 Nov 2026 reposition.
REDIRECTS = [
    ("/guides/pinterest-manager-services/", "/guides/how-to-make-money-on-pinterest/"),
    ("/guides/pinterest-for-shopify-stores/", "/guides/how-to-make-money-on-pinterest/"),
    ("/affiliate-marketing/", "/guides/how-to-make-money-on-pinterest/"),
    ("/pinterest-blogging/", "/guides/pinterest-analytics-explained/"),
    ("/account-management/", "/guides/how-to-make-money-on-pinterest/"),
    ("/digital-products/", "/guides/sell-digital-products-pinterest/"),
    ("/ecommerce/", "/guides/how-to-make-money-on-pinterest/"),
    ("/youtube-traffic/", "/guides/start-a-blog-pinterest-traffic/"),
]
HOME_DESCRIPTION = ("Grow on Pinterest with real data: impressions, pin clicks, outbound clicks, SEO and niche "
                    "research — every number from our own beginner account.")
HERE = os.path.dirname(os.path.abspath(__file__))
DIST = os.path.join(HERE, "..", "dist")
CATS = {c["slug"]: c for c in content.CATEGORIES}
GUIDES = content.GUIDES
GUIDE_BY_SLUG = {g["slug"]: g for g in GUIDES}

ICONS = {
    "link": '<path d="M10 14a5 5 0 0 0 7.07 0l2.83-2.83a5 5 0 0 0-7.07-7.07L11 5.93"/><path d="M14 10a5 5 0 0 0-7.07 0L4.1 12.83a5 5 0 0 0 7.07 7.07L13 18.07"/>',
    "pen": '<path d="M17 3a2.85 2.83 0 1 1 4 4L7.5 20.5 2 22l1.5-5.5Z"/><path d="m15 5 4 4"/>',
    "briefcase": '<rect x="2" y="7" width="20" height="14" rx="2"/><path d="M16 7V5a2 2 0 0 0-2-2h-4a2 2 0 0 0-2 2v2"/><path d="M2 13h20"/>',
    "box": '<path d="M21 8a2 2 0 0 0-1-1.73l-7-4a2 2 0 0 0-2 0l-7 4A2 2 0 0 0 3 8v8a2 2 0 0 0 1 1.73l7 4a2 2 0 0 0 2 0l7-4A2 2 0 0 0 21 16Z"/><path d="m3.3 7 8.7 5 8.7-5"/><path d="M12 22V12"/>',
    "cart": '<circle cx="8" cy="21" r="1"/><circle cx="19" cy="21" r="1"/><path d="M2.05 2.05h2l2.66 12.42a2 2 0 0 0 2 1.58h9.78a2 2 0 0 0 1.95-1.57l1.65-7.43H5.12"/>',
    "play": '<circle cx="12" cy="12" r="10"/><path d="m10 8 6 4-6 4V8z"/>',
    "pin": '<path d="M12 2a7 7 0 0 0-4 12.7c-.1.8-.5 3-1 4.3-.1.3.2.5.5.3.9-.5 2.2-1.6 2.8-2.6L13 22a1.8 1.8 0 0 0 3.4-.8l2.3-9.2A7 7 0 1 0 12 2z"/>',
    "check": '<path d="M20 6 9 17l-5-5"/>',
    "search": '<circle cx="11" cy="11" r="7"/><path d="m21 21-4.3-4.3"/>',
    "arrow": '<path d="M5 12h14"/><path d="m12 5 7 7-7 7"/>',
    "book": '<path d="M4 19.5v-15A2.5 2.5 0 0 1 6.5 2H20v20H6.5a2.5 2.5 0 0 1 0-5H20"/>',
    "chart": '<path d="M3 3v18h18"/><path d="M7 15v3M12 10v8M17 6v12"/>',
    "shield": '<path d="M12 22s8-3.6 8-10V5l-8-3-8 3v7c0 6.4 8 10 8 10z"/><path d="m9 11.5 2 2 4-4"/>',
}

def icon(name, size=24, cls=""):
    return (f'<svg class="ic {cls}" width="{size}" height="{size}" viewBox="0 0 24 24" fill="none" '
            f'stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" '
            f'aria-hidden="true">{ICONS[name]}</svg>')

def url(path):
    return BASE + path

def rel(path):
    return path

def slugify(text):
    return re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")

# ---------------------------------------------------------------- CSS
CSS = r"""
:root{
  --red:#E60023; --red-dark:#B8001C; --ink:#1C1B1A; --ink-2:#4A4643; --muted:#7A746E;
  --bg:#FFF9F4; --card:#FFFFFF; --line:#F0E4D8; --cream:#FDEEE3; --gold:#E8A33D;
  --radius:18px; --shadow:0 10px 30px rgba(90,40,10,.08); --shadow-lg:0 24px 60px rgba(90,40,10,.14);
  --font:-apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,"Helvetica Neue",Arial,sans-serif;
  --serif:Georgia,"Times New Roman",serif;
}
*{margin:0;padding:0;box-sizing:border-box}
html{scroll-behavior:smooth}
body{font-family:var(--font);color:var(--ink);background:var(--bg);line-height:1.65;font-size:17px;-webkit-font-smoothing:antialiased}
img,svg{display:block;max-width:100%}
a{color:var(--red-dark);text-decoration:none}
a:hover{text-decoration:underline}
.wrap{max-width:1180px;margin:0 auto;padding:0 22px}
.skip{position:absolute;left:-999px;top:0;background:var(--ink);color:#fff;padding:10px 16px;z-index:200;border-radius:0 0 10px 0}
.skip:focus{left:0}
/* header */
.progress{position:fixed;top:0;left:0;height:3px;background:var(--red);width:0;z-index:120}
header.site{position:sticky;top:0;z-index:100;background:rgba(255,249,244,.92);backdrop-filter:blur(10px);border-bottom:1px solid var(--line)}
.nav{display:flex;align-items:center;gap:26px;height:68px}
.logo{display:flex;align-items:center;gap:11px;font-weight:800;font-size:19px;color:var(--ink);letter-spacing:-.02em}
.logo:hover{text-decoration:none}
.logo .mark{width:38px;height:38px;border-radius:12px;background:linear-gradient(135deg,var(--red),#FF5A3C);display:flex;align-items:center;justify-content:center;color:#fff;box-shadow:0 6px 14px rgba(230,0,35,.3)}
.logo small{display:block;font-size:10.5px;font-weight:600;color:var(--muted);letter-spacing:.14em;text-transform:uppercase}
nav.main{display:flex;gap:4px;margin-left:auto}
nav.main a{color:var(--ink-2);font-weight:600;font-size:15px;padding:9px 13px;border-radius:10px}
nav.main a:hover{background:var(--cream);text-decoration:none;color:var(--ink)}
nav.main a.tools-pill{background:linear-gradient(120deg,#C40020,#E60023 55%,#FF5A3C);color:#fff;border-radius:999px;padding:9px 16px;box-shadow:0 8px 20px rgba(230,0,35,.30)}
nav.main a.tools-pill:hover{background:linear-gradient(120deg,#A8001B,#C40020 55%,#E60023);color:#fff}
.home-tools{display:grid;grid-template-columns:repeat(auto-fit,minmax(205px,1fr));gap:16px;margin:24px 0 8px}
.home-tools .toolcard{padding:20px}
@media(max-width:1180px){nav.main a.nav-optional{display:none}}
.nav .cta{background:var(--red);color:#fff;padding:10px 18px;border-radius:999px;font-weight:700;font-size:15px}
.nav .cta:hover{background:var(--red-dark);text-decoration:none}
.iconbtn{display:none;margin-left:auto;background:none;border:0;cursor:pointer;padding:8px;color:var(--ink)}
.searchbtn{margin-left:2px;background:none;border:0;cursor:pointer;padding:9px;color:var(--ink-2);border-radius:10px}
.searchbtn:hover{background:var(--cream)}
/* hero */
.hero{padding:74px 0 30px;text-align:center;position:relative;overflow:hidden}
.hero:before{content:"";position:absolute;inset:-40% -10% auto;height:560px;background:radial-gradient(600px 300px at 20% 30%,rgba(230,0,35,.12),transparent 60%),radial-gradient(700px 340px at 85% 20%,rgba(232,163,61,.16),transparent 60%);pointer-events:none}
.hero .eyebrow{display:inline-flex;gap:8px;align-items:center;background:#fff;border:1px solid var(--line);color:var(--red-dark);font-weight:700;font-size:13px;letter-spacing:.08em;text-transform:uppercase;padding:8px 15px;border-radius:999px;box-shadow:var(--shadow)}
.hero h1{font-family:var(--serif);font-size:clamp(38px,6vw,62px);line-height:1.08;letter-spacing:-.01em;margin:26px auto 18px;max-width:820px;position:relative}
.hero h1 em{font-style:normal;color:var(--red)}
.hero p.lede{font-size:20px;color:var(--ink-2);max-width:640px;margin:0 auto 30px;position:relative}
.hero .actions{display:flex;gap:14px;justify-content:center;flex-wrap:wrap;position:relative}
.btn{display:inline-flex;align-items:center;gap:9px;background:var(--red);color:#fff;font-weight:700;padding:14px 26px;border-radius:999px;font-size:16px;box-shadow:0 10px 22px rgba(230,0,35,.28)}
.btn:hover{background:var(--red-dark);text-decoration:none}
.btn.ghost{background:#fff;color:var(--ink);border:1.5px solid var(--line);box-shadow:var(--shadow)}
.btn.ghost:hover{border-color:var(--red);color:var(--red-dark)}
.trustrow{display:flex;gap:10px 26px;justify-content:center;flex-wrap:wrap;margin-top:34px;color:var(--ink-2);font-size:14.5px;font-weight:600;position:relative}
.trustrow span{display:inline-flex;gap:7px;align-items:center}
.trustrow .ic{color:var(--red)}
/* sections */
section.block{padding:56px 0}
.kicker{color:var(--red);font-weight:800;font-size:13px;letter-spacing:.14em;text-transform:uppercase;text-align:center}
h2.title{font-family:var(--serif);font-size:clamp(28px,4vw,40px);text-align:center;letter-spacing:-.01em;margin:10px auto 12px;max-width:700px;line-height:1.15}
p.sub{text-align:center;color:var(--ink-2);max-width:620px;margin:0 auto 38px}
/* category cards */
.grid{display:grid;gap:22px}
.grid.c3{grid-template-columns:repeat(3,1fr)}
.grid.c2{grid-template-columns:repeat(2,1fr)}
.catcard{background:var(--card);border:1px solid var(--line);border-radius:var(--radius);padding:28px;box-shadow:var(--shadow);transition:transform .18s,box-shadow .18s;display:flex;flex-direction:column}
.catcard:hover{transform:translateY(-4px);box-shadow:var(--shadow-lg)}
.catcard:hover{text-decoration:none}
.catcard .chip{width:52px;height:52px;border-radius:15px;background:var(--cream);color:var(--red);display:flex;align-items:center;justify-content:center;margin-bottom:16px}
.catcard h3{font-size:20px;line-height:1.3;color:var(--ink);margin-bottom:8px}
.catcard p{color:var(--ink-2);font-size:15.5px;flex:1}
.catcard .go{margin-top:16px;color:var(--red-dark);font-weight:700;font-size:15px;display:inline-flex;gap:7px;align-items:center}
/* guide cards */
.gcard{background:var(--card);border:1px solid var(--line);border-radius:var(--radius);overflow:hidden;box-shadow:var(--shadow);transition:transform .18s,box-shadow .18s;display:flex;flex-direction:column}
.gcard:hover{transform:translateY(-4px);box-shadow:var(--shadow-lg);text-decoration:none}
.gcard .thumb{height:150px;display:flex;align-items:flex-end;padding:16px;color:#fff;position:relative}
.gcard .thumb .ticon{position:absolute;top:14px;right:14px;opacity:.85}
.gcard .thumb b{font-family:var(--serif);font-size:19px;line-height:1.25;text-shadow:0 1px 8px rgba(0,0,0,.25)}
.gcard .body{padding:18px 20px 20px;display:flex;flex-direction:column;flex:1}
.gcard .cat{font-size:12px;font-weight:800;letter-spacing:.1em;text-transform:uppercase;color:var(--red);margin-bottom:7px}
.gcard p{color:var(--ink-2);font-size:15px;flex:1}
.gcard .meta{margin-top:14px;font-size:13.5px;color:var(--muted);display:flex;gap:14px;align-items:center}
/* steps band */
.band{background:linear-gradient(135deg,#221410,#3A1408 55%,#5A1A06);color:#FFF3E8;border-radius:26px;padding:44px 40px;margin:10px 0}
.band h2{font-family:var(--serif);font-size:32px;margin-bottom:8px}
.band p{color:#F5D9C4;max-width:560px}
.steps{display:grid;grid-template-columns:repeat(3,1fr);gap:22px;margin-top:28px}
.step{background:rgba(255,255,255,.06);border:1px solid rgba(255,255,255,.14);border-radius:16px;padding:22px}
.step .n{width:36px;height:36px;border-radius:50%;background:var(--red);color:#fff;font-weight:800;display:flex;align-items:center;justify-content:center;margin-bottom:12px}
.step h3{font-size:17px;margin-bottom:6px;color:#fff}
.step p{font-size:14.5px;color:#F5D9C4}
/* stat cards (light sections — .step is dark-band only) */
.statgrid{display:grid;grid-template-columns:repeat(3,1fr);gap:22px;margin-top:28px}
.stat{background:var(--card);border:1px solid var(--line);border-top:5px solid var(--red);border-radius:16px;padding:26px 24px;box-shadow:var(--shadow);text-align:center}
.stat .num{display:block;font-family:var(--serif);font-size:clamp(30px,3.6vw,42px);font-weight:700;line-height:1.1;color:var(--red-dark);letter-spacing:-.01em;margin-bottom:8px;overflow-wrap:break-word}
.stat h3{font-size:17px;margin-bottom:6px;color:var(--ink)}
.stat p{font-size:14.5px;color:var(--ink-2)}
/* article */
.crumbs{font-size:14px;color:var(--muted);padding:26px 0 0}
.crumbs a{color:var(--ink-2)}
.article-head{padding:18px 0 8px;max-width:800px}
.article-head .cat{font-size:12.5px;font-weight:800;letter-spacing:.11em;text-transform:uppercase;color:var(--red)}
.article-head h1{font-family:var(--serif);font-size:clamp(30px,4.6vw,44px);line-height:1.14;margin:12px 0 14px}
.article-head .excerpt{font-size:19px;color:var(--ink-2)}
.article-head .meta{margin-top:16px;font-size:14px;color:var(--muted);display:flex;gap:18px;flex-wrap:wrap}
.layout{display:grid;grid-template-columns:250px 1fr;gap:44px;align-items:start;padding:26px 0 10px}
.toc{position:sticky;top:92px;background:#fff;border:1px solid var(--line);border-radius:14px;padding:18px 20px;box-shadow:var(--shadow)}
.toc .tochead{font-size:13px;letter-spacing:.1em;text-transform:uppercase;color:var(--muted);margin-bottom:10px;font-weight:700}
.toc a{display:block;color:var(--ink-2);font-size:14.5px;padding:5px 0;line-height:1.4}
.toc a:hover{color:var(--red-dark);text-decoration:none}
.prose{max-width:760px}
.prose h2{font-family:var(--serif);font-size:28px;margin:38px 0 12px;line-height:1.25;scroll-margin-top:90px}
.prose h2:first-child{margin-top:6px}
.prose h3{font-size:20px;margin:26px 0 8px}
.prose p{margin:0 0 16px;color:#2B2724}
.prose ul,.prose ol{margin:0 0 18px 22px;color:#2B2724}
.prose li{margin-bottom:8px}
.prose figure{margin:24px 0}
.prose figure img{border:1px solid var(--line);border-radius:14px;box-shadow:var(--shadow);width:100%;height:auto}
.prose figcaption{font-size:14px;color:var(--muted);margin-top:9px;line-height:1.5}
.proofgrid figure{margin:0}
.proofgrid figure img{border:1px solid var(--line);border-radius:14px;box-shadow:var(--shadow);width:100%;height:auto}
.proofgrid figcaption{font-size:14px;color:var(--muted);margin-top:9px;line-height:1.5}
.tblwrap{overflow-x:auto;margin:0 0 18px}
.prose table{border-collapse:collapse;width:100%;font-size:15.5px;margin:0}
.prose th,.prose td{border:1px solid var(--line);padding:10px 12px;text-align:left;vertical-align:top}
.prose th{background:var(--cream);color:var(--red-dark);font-weight:700}
.prose td{color:#2B2724}
.callout{background:var(--cream);border-left:4px solid var(--red);border-radius:12px;padding:18px 20px;margin:22px 0}
.callout b{display:block;margin-bottom:5px;color:var(--red-dark)}
.callout p{margin:0}
.takeaways{background:#fff;border:1.5px solid var(--line);border-radius:14px;padding:20px 24px;margin:30px 0}
.takeaways .boxhead{font-size:16px;letter-spacing:.06em;text-transform:uppercase;color:var(--red-dark);margin-bottom:10px;font-family:var(--font)}
.takeaways ul{margin:0 0 0 20px}
.sources{background:#fff;border:1.5px solid var(--line);border-radius:14px;padding:20px 24px;margin:30px 0}
.sources .boxhead{font-size:16px;letter-spacing:.06em;text-transform:uppercase;color:var(--red-dark);margin-bottom:10px;font-family:var(--font)}
.sources ul{margin:0 0 8px 20px}
.sources p{font-size:14px;color:var(--muted);margin:0}
/* video embed (click-to-load facade, youtube-nocookie) */
.videoembed{margin:24px 0}
.videoembed .vframe{position:relative;border-radius:14px;overflow:hidden;border:1px solid var(--line);box-shadow:var(--shadow);background:#1C1210;aspect-ratio:16/9;max-width:640px}
.videoembed .vframe.short{aspect-ratio:9/16;max-width:340px;margin:0 auto}
.videoembed iframe{position:absolute;inset:0;width:100%;height:100%;border:0}
.videoembed button.vplay{position:absolute;inset:0;width:100%;height:100%;background:linear-gradient(160deg,#3A1D16,#1C1210);color:#fff;border:0;cursor:pointer;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:12px;font-family:var(--font);padding:20px;text-align:center}
.videoembed button.vplay .pbtn{width:64px;height:64px;border-radius:50%;background:var(--red);display:flex;align-items:center;justify-content:center;box-shadow:0 10px 26px rgba(230,0,35,.45)}
.videoembed button.vplay .vt{font-weight:700;font-size:16px;line-height:1.4}
.videoembed button.vplay .vs{font-size:13px;color:#D8C7BC}
.videoembed figcaption{font-size:14px;color:var(--muted);margin-top:9px;line-height:1.5}
/* calculator + free-tool design system */
.calc{background:#fff;border:1.5px solid var(--line);border-radius:20px;padding:24px;margin:26px 0;box-shadow:0 18px 44px rgba(120,30,20,.13)}
.calc.tool{padding:0;overflow:hidden}
.tool-head{display:flex;gap:16px;align-items:center;background:linear-gradient(120deg,#A8001B 0%,#E60023 52%,#FF5A3C 100%);color:#fff;padding:22px 24px}
.tool-ic{flex:0 0 auto;width:58px;height:58px;border-radius:17px;background:rgba(255,255,255,.18);border:1.5px solid rgba(255,255,255,.45);display:flex;align-items:center;justify-content:center}
.tool-name{font-size:23px;font-weight:800;line-height:1.2;letter-spacing:-.01em}
.tool-what{font-size:15px;line-height:1.45;color:#FFE9E4;margin-top:4px}
.tool-chips{display:flex;gap:8px;flex-wrap:wrap;margin-top:11px}
.tool-chips span{background:rgba(255,255,255,.92);color:#A8001B;font-size:12.5px;font-weight:800;letter-spacing:.02em;padding:5px 12px;border-radius:999px}
.tool-body{padding:8px 24px 24px}
.tool-live{display:flex;align-items:center;gap:8px;font-size:13.5px;font-weight:700;color:var(--red-dark);margin-top:14px}
.tool-live i{width:9px;height:9px;border-radius:50%;background:var(--red);flex:0 0 auto}
.calc h3{margin-top:0}
.calc .row{display:grid;grid-template-columns:1fr 1fr;gap:14px}
.calc .row.one{grid-template-columns:1fr}
.calc label{display:block;font-weight:800;font-size:15px;margin:16px 0 7px;color:var(--ink)}
.calc input,.calc select,.calc textarea{width:100%;padding:14px 16px;border:2px solid #F3D9C8;border-radius:14px;font-family:var(--font);font-size:16px;background:#FFF9F2;color:var(--ink);min-height:52px}
.calc textarea{line-height:1.55;resize:vertical}
.calc input[type=number]{text-align:center;font-size:22px;font-weight:800;padding:14px 8px}
.calc input:focus,.calc select:focus,.calc textarea:focus{outline:3px solid rgba(230,0,35,.35);border-color:var(--red);background:#fff}
.calc .count{font-size:13px;color:var(--muted);margin-top:6px;text-align:right;font-weight:600}
.calc .out{display:grid;grid-template-columns:1fr 1fr;gap:14px;margin-top:20px}
.calc .out.one{grid-template-columns:1fr}
.calc .res{background:var(--cream);border:1.5px solid #F6DCC8;border-radius:16px;padding:17px 18px}
.calc .res .lab{font-size:12.5px;font-weight:800;letter-spacing:.08em;text-transform:uppercase;color:var(--red-dark)}
.calc .res .val{font-size:34px;font-weight:800;line-height:1.15;color:var(--ink);margin:3px 0}
.calc .res .sub{font-size:13.5px;color:var(--ink-2);line-height:1.5}
.calc .res.t-rose{background:#FFF1F2;border-color:#FECDD3}.calc .res.t-rose .lab{color:#9F1239}
.calc .res.t-amber{background:var(--cream);border-color:#F6DCC8}.calc .res.t-amber .lab{color:#9A4A12}
.calc .res.t-green{background:#fff;border-color:#F0A6B4}.calc .res.t-green .lab{color:var(--red-dark)}
.calc .res.t-sky{background:var(--bg);border-color:var(--line)}.calc .res.t-sky .lab{color:var(--ink-2)}
.calc .res.big{text-align:center;padding:22px 18px}
.calc .res.big .val{font-size:46px}
.tool-btn{display:inline-flex;align-items:center;justify-content:center;gap:9px;background:linear-gradient(120deg,#C40020,#E60023 55%,#FF5A3C);color:#fff;font-weight:800;font-size:16.5px;border:0;border-radius:999px;padding:15px 32px;min-height:54px;cursor:pointer;box-shadow:0 12px 26px rgba(230,0,35,.32);font-family:var(--font)}
.tool-btn:hover{filter:brightness(1.07)}
.tool-btn:disabled{background:#D8D2CC;box-shadow:none;cursor:not-allowed}
.tool-btn-ghost{display:inline-flex;align-items:center;justify-content:center;background:#fff;color:var(--red-dark);font-weight:800;font-size:15.5px;border:2px solid #F3B7C2;border-radius:999px;padding:12px 26px;min-height:50px;cursor:pointer;font-family:var(--font)}
.tool-btn-ghost:hover{border-color:var(--red);background:#FFF5F6}
.dropzone{border:2.5px dashed #F0A6B4;border-radius:18px;padding:30px 20px;text-align:center;background:#FFF5F6;margin-top:18px}
.dropzone .dz-ic{width:64px;height:64px;margin:0 auto 12px;border-radius:50%;background:linear-gradient(135deg,#E60023,#FF5A3C);display:flex;align-items:center;justify-content:center;box-shadow:0 12px 26px rgba(230,0,35,.3)}
.dropzone p{font-size:16px;color:var(--ink-2)}
.dropzone .sub{font-size:13.5px;color:var(--muted);margin-top:12px;line-height:1.5}
.calc ul{list-style:none;margin:14px 0 0;padding:0}
.calc ul li{background:var(--cream);border:1.5px solid #F6DCC8;border-radius:13px;padding:12px 15px;margin:9px 0;font-size:15px;line-height:1.55;color:#5A3220}
.calc ul:empty{margin:0}
#bhChecklist li{background:#FFF1F2;border-color:#FECDD3;color:#7F1D2D}
#bhResults>p{background:#FFF9F2;border:1.5px solid var(--line);border-radius:15px;padding:13px 15px;margin:10px 0}
#bhResults>p:first-child{background:none;border:0;padding:0;margin:18px 0 4px;font-size:16px}
#bhResults .chipbtn{min-height:46px;font-size:15.5px;border-color:#F3B7C2;color:var(--ink)}
#bhResults .chipbtn.on{background:linear-gradient(120deg,#C40020,#FF5A3C);border-color:transparent;color:#fff}
#bhResults .sub{font-size:13.5px;color:var(--muted);font-weight:600}
.calc .note{font-size:13.5px;color:var(--muted);margin-top:14px;line-height:1.6}
.tool-privacy{display:flex;gap:10px;align-items:flex-start;background:#FFF5F6;border:1.5px solid #F3B7C2;border-radius:14px;padding:13px 16px;margin-top:18px;font-size:14px;line-height:1.55;color:#7F1D2D;font-weight:600}
.tool-privacy svg{flex:0 0 auto;margin-top:2px}
/* tools hub cards */
.toolgrid{display:grid;grid-template-columns:1fr 1fr;gap:16px;margin:24px 0 8px}
.toolcard{display:block;background:#fff;border:1.5px solid var(--line);border-radius:20px;padding:22px;box-shadow:0 14px 34px rgba(120,30,20,.10)}
.toolcard:hover{text-decoration:none;transform:translateY(-3px);border-color:#F0A6B4}
.toolcard .tc-ic{width:56px;height:56px;border-radius:16px;display:flex;align-items:center;justify-content:center;margin-bottom:14px;box-shadow:0 10px 22px rgba(120,30,20,.22)}
.toolcard h3{font-size:19px;color:var(--ink);margin:0 0 7px;line-height:1.3}
.toolcard p{font-size:14.5px;color:var(--ink-2);line-height:1.55;margin:0}
.toolcard .go{display:inline-block;margin-top:14px;background:linear-gradient(120deg,#C40020,#FF5A3C);color:#fff;font-weight:800;font-size:14.5px;padding:10px 20px;border-radius:999px}
@media(max-width:680px){.calc .row,.calc .out,.toolgrid{grid-template-columns:1fr}.tool-head{padding:20px}.tool-body{padding:6px 18px 20px}.tool-btn{width:100%}.tool-name{font-size:21px}}
.faq{margin:34px 0}
.faq details{background:#fff;border:1px solid var(--line);border-radius:12px;padding:16px 20px;margin-bottom:10px}
.faq summary{font-weight:700;cursor:pointer;font-size:16.5px}
.faq details p{margin-top:10px;color:var(--ink-2)}
.related{padding:10px 0 60px}
/* tools hub: big heading, prominent cards */
.tools-page .page-head{max-width:920px;margin:0 auto;text-align:center;padding:56px 0 4px}
.tools-page .page-head h1{font-size:clamp(46px,8vw,76px);line-height:1.04;letter-spacing:-.015em;background:linear-gradient(115deg,#A8001B,#E60023 52%,#FF5A3C);-webkit-background-clip:text;background-clip:text;color:transparent}
.tools-page .page-head p{font-size:19px;max-width:760px;margin:16px auto 0}
.tools-page .prose{max-width:1080px}
.tools-page .prose>p,.tools-page .prose h2{max-width:800px}
.tools-page .toolgrid{grid-template-columns:repeat(auto-fit,minmax(300px,1fr));gap:20px;margin:30px 0 10px}
.tools-page .toolcard{padding:28px;border-radius:24px;position:relative}
.tools-page .toolcard.featured{border:2.5px solid #F0A6B4;background:linear-gradient(180deg,#FFF1F2,#fff 55%)}
.tools-page .toolcard h3{font-size:22px}
.tools-page .toolcard p{font-size:15.5px}
.tc-badge{display:inline-block;background:linear-gradient(120deg,#C40020,#FF5A3C);color:#fff;font-weight:800;font-size:12px;letter-spacing:.06em;text-transform:uppercase;padding:5px 12px;border-radius:999px;margin-bottom:12px}
.tc-chips{display:flex;gap:7px;flex-wrap:wrap;margin-top:14px}
.tc-chips i{font-style:normal;background:var(--cream);border:1.5px solid #F3D9C8;color:var(--red-dark);font-weight:800;font-size:12px;padding:4px 11px;border-radius:999px}
.trust-strip{display:flex;gap:12px;flex-wrap:wrap;margin:22px 0 6px}
.trust-strip span{flex:1 1 240px;background:#fff;border:1.5px solid var(--line);border-radius:16px;padding:15px 18px;font-size:14.5px;color:var(--ink-2);box-shadow:var(--shadow)}
.trust-strip strong{color:var(--ink)}
@media(max-width:680px){.tools-page .toolgrid{grid-template-columns:1fr}.tools-page .page-head{padding:38px 0 2px}.tools-page .toolcard{padding:23px}}
/* page (static) */
.page-head{padding:44px 0 6px;max-width:800px}
.page-head h1{font-family:var(--serif);font-size:clamp(30px,4.6vw,42px);line-height:1.15}
.page-head p{color:var(--ink-2);font-size:18px;margin-top:10px}
/* search */
.searchbox{display:flex;gap:10px;max-width:640px;margin:26px auto}
.searchbox input{flex:1;padding:15px 20px;border:1.5px solid var(--line);border-radius:999px;font-size:17px;background:#fff;font-family:var(--font)}
.searchbox input:focus{outline:2px solid var(--red);border-color:transparent}
.result{background:#fff;border:1px solid var(--line);border-radius:14px;padding:20px 22px;margin-bottom:12px;box-shadow:var(--shadow);display:block}
.result:hover{text-decoration:none;transform:translateY(-2px)}
.result .cat{font-size:12px;font-weight:800;letter-spacing:.1em;text-transform:uppercase;color:var(--red)}
.result h3{color:var(--ink);font-size:19px;margin:5px 0}
.result p{color:var(--ink-2);font-size:15px}
.chips{display:flex;gap:9px;flex-wrap:wrap;justify-content:center;margin:6px 0 30px}
.chipbtn{border:1.5px solid var(--line);background:#fff;padding:9px 17px;border-radius:999px;font-weight:600;font-size:14.5px;cursor:pointer;font-family:var(--font);color:var(--ink-2)}
.chipbtn.on{background:var(--red);border-color:var(--red);color:#fff}
/* contact form */
form.mailto{max-width:560px;background:#fff;border:1px solid var(--line);border-radius:16px;padding:26px;box-shadow:var(--shadow)}
form.mailto label{display:block;font-weight:700;font-size:14.5px;margin:14px 0 6px}
form.mailto label:first-child{margin-top:0}
form.mailto input,form.mailto textarea{width:100%;padding:12px 14px;border:1.5px solid var(--line);border-radius:10px;font-family:var(--font);font-size:16px}
form.mailto button{margin-top:18px;background:var(--red);color:#fff;border:0;padding:13px 24px;border-radius:999px;font-weight:700;font-size:16px;cursor:pointer}
form.mailto button:hover{background:var(--red-dark)}
/* footer */
footer.site{background:#1C1210;color:#D8C7BC;margin-top:40px}
footer.site .cols{display:grid;grid-template-columns:1.4fr 1fr 1fr 1fr 1fr;gap:34px;padding:52px 0 34px}
footer.site .fhead{color:#fff;font-size:15px;letter-spacing:.08em;text-transform:uppercase;margin-bottom:14px;font-weight:700}
footer.site a{color:#D8C7BC;display:block;padding:4px 0;font-size:15px}
footer.site a:hover{color:#fff}
footer.site .brand p{font-size:15px;max-width:300px;margin-top:10px}
footer.site .legal{border-top:1px solid rgba(255,255,255,.12);padding:20px 0 26px;font-size:13.5px;display:flex;gap:14px;flex-wrap:wrap;justify-content:space-between}
#toTop{position:fixed;right:20px;bottom:20px;width:46px;height:46px;border-radius:50%;background:var(--ink);color:#fff;border:0;cursor:pointer;display:none;align-items:center;justify-content:center;box-shadow:var(--shadow-lg);z-index:90}
.err404{text-align:center;padding:90px 0}
.err404 .big{font-family:var(--serif);font-size:92px;color:var(--red);line-height:1}
@media(max-width:960px){
  .grid.c3{grid-template-columns:repeat(2,1fr)}
  .layout{grid-template-columns:1fr}
  .toc{position:static}
  footer.site .cols{grid-template-columns:1fr 1fr}
  .steps,.statgrid{grid-template-columns:1fr}
}
@media(max-width:680px){
  .logo{font-size:16px;flex-shrink:0}
  .logo>span:last-child{white-space:nowrap}
  .logo small{display:none}
  .logo .mark{width:34px;height:34px;border-radius:10px}
  nav.main{display:none;position:absolute;top:68px;left:0;right:0;background:#FFF9F4;border-bottom:1px solid var(--line);flex-direction:column;padding:12px 20px 18px;gap:2px}
  nav.main.open{display:flex}
  .iconbtn{display:block}
  .nav .cta{display:none}
  .grid.c3,.grid.c2{grid-template-columns:1fr}
  .hero{padding:48px 0 16px}
  body{font-size:16px}
  .band{padding:32px 24px}
}
"""

# ---------------------------------------------------------------- JS
JS = r"""
(function(){
  var y=document.getElementById('yr'); if(y) y.textContent=new Date().getFullYear();
  var burger=document.getElementById('burger'), nav=document.getElementById('mainnav');
  if(burger&&nav){burger.addEventListener('click',function(){nav.classList.toggle('open');});}
  var bar=document.getElementById('progress'), top=document.getElementById('toTop');
  window.addEventListener('scroll',function(){
    var h=document.documentElement, sc=h.scrollTop, max=h.scrollHeight-h.clientHeight;
    if(bar&&max>0) bar.style.width=(sc/max*100)+'%';
    if(top) top.style.display=sc>600?'flex':'none';
  },{passive:true});
  if(top) top.addEventListener('click',function(){window.scrollTo({top:0,behavior:'smooth'});});
  // guide filter chips
  var chips=document.querySelectorAll('.chipbtn[data-filter]');
  if(chips.length){
    chips.forEach(function(ch){ch.addEventListener('click',function(){
      chips.forEach(function(c){c.classList.remove('on');}); ch.classList.add('on');
      var f=ch.getAttribute('data-filter');
      document.querySelectorAll('[data-cat]').forEach(function(card){
        card.style.display=(f==='all'||card.getAttribute('data-cat')===f)?'':'none';
      });
    });});
  }
  // search page
  var input=document.getElementById('q'), results=document.getElementById('results');
  if(input&&results){
    var idx=[];
    fetch('search-index.json').then(function(r){return r.json();}).then(function(d){
      idx=d; run();
    }).catch(function(){results.innerHTML='<p>Search index could not be loaded.</p>';});
    function run(){
      var q=(input.value||'').trim().toLowerCase();
      if(!q){results.innerHTML='<p style="color:var(--muted)">Start typing to search '+idx.length+' guides and pages.</p>';return;}
      var hits=idx.filter(function(it){
        return (it.title+' '+it.text+' '+it.category).toLowerCase().indexOf(q)>-1;
      }).slice(0,20);
      if(!hits.length){results.innerHTML='<p>No results for &ldquo;'+q.replace(/</g,'&lt;')+'&rdquo;. Try a different keyword — for example &ldquo;impressions&rdquo; or &ldquo;seo&rdquo;.</p>';return;}
      results.innerHTML=hits.map(function(it){
        return '<a class="result" href="'+it.url+'"><span class="cat">'+it.category+'</span><h3>'+it.title+'</h3><p>'+it.excerpt+'</p></a>';
      }).join('');
    }
    input.addEventListener('input',run);
    var params=new URLSearchParams(location.search); var q0=params.get('q');
    if(q0){input.value=q0;}
    input.focus();
  }
  // video embeds: click-to-load facade -> youtube-nocookie iframe
  document.querySelectorAll('.videoembed button.vplay').forEach(function(btn){
    btn.addEventListener('click',function(){
      var id=btn.getAttribute('data-yt'); if(!id) return;
      var f=document.createElement('iframe');
      f.src='https://www.youtube-nocookie.com/embed/'+id+'?autoplay=1&rel=0';
      f.title=btn.getAttribute('data-title')||'YouTube video';
      f.setAttribute('allow','accelerometer; autoplay; encrypted-media; picture-in-picture');
      f.setAttribute('allowfullscreen','');
      f.setAttribute('loading','lazy');
      btn.parentNode.replaceChild(f,btn);
    });
  });
  // Pinterest rate calculator (client-side only; nothing is sent anywhere)
  var calc=document.getElementById('pinCalc');
  if(calc){
    var ids=['cImp','cSaves','cPinClicks','cComments','cOut'];
    function num(id){var v=parseFloat(document.getElementById(id).value);return isNaN(v)||v<0?0:v;}
    function pct(x){return (x*100).toFixed(2)+'%';}
    function run(){
      var imp=num('cImp'), eng=num('cSaves')+num('cPinClicks')+num('cComments'), out=num('cOut');
      var er=document.getElementById('cEngRate'), orr=document.getElementById('cOutRate');
      var es=document.getElementById('cEngSub'), os=document.getElementById('cOutSub');
      if(imp<=0){er.textContent='—';orr.textContent='—';es.textContent='Enter impressions above 0.';os.textContent='Enter impressions above 0.';return;}
      er.textContent=pct(eng/imp); orr.textContent=pct(out/imp);
      es.textContent=eng.toLocaleString()+' engagements ÷ '+imp.toLocaleString()+' impressions';
      os.textContent=out.toLocaleString()+' outbound clicks ÷ '+imp.toLocaleString()+' impressions';
    }
    ids.forEach(function(id){document.getElementById(id).addEventListener('input',run);});
    run();
  }
  // contact mailto form
  var form=document.getElementById('contactForm');
  if(form){form.addEventListener('submit',function(e){
    e.preventDefault();
    var n=document.getElementById('cf-name').value, em=document.getElementById('cf-email').value, m=document.getElementById('cf-msg').value;
    var addr=form.getAttribute('data-mail');
    location.href='mailto:'+addr+'?subject='+encodeURIComponent('Website enquiry from '+n)+'&body='+encodeURIComponent(m+'\n\n— '+n+' ('+em+')');
  });}
})();
"""

GRADIENTS = {
    "pinterest-growth": "linear-gradient(135deg,#E60023,#FF7A45)",
    "pinterest-analytics": "linear-gradient(135deg,#123C4B,#2E86AB)",
    "pinterest-seo": "linear-gradient(135deg,#7A2E0E,#E8A33D)",
    "pinterest-strategy": "linear-gradient(135deg,#0E5B3C,#35B26F)",
    "pinterest-earning": "linear-gradient(135deg,#5B2A86,#B565D8)",
}

# ---------------------------------------------------------------- templates
def head(title, description, path, og_type="website", extra_jsonld=None, canonical=True, robots="index, follow"):
    can = f'<link rel="canonical" href="{url(path)}">' if canonical else ""
    ld = {
        "@context": "https://schema.org",
        "@type": "WebSite",
        "name": SITE["name"],
        "url": BASE + "/",
        "potentialAction": {"@type": "SearchAction",
                            "target": {"@type": "EntryPoint", "urlTemplate": BASE + "/search/?q={search_term_string}"},
                            "query-input": "required name=search_term_string"},
    }
    blocks = [f'<script type="application/ld+json">{json.dumps(ld)}</script>']
    if extra_jsonld:
        if isinstance(extra_jsonld, dict):
            extra_jsonld = [extra_jsonld]
        for item in extra_jsonld:
            blocks.append(f'<script type="application/ld+json">{json.dumps(item)}</script>')
    ga4 = SITE.get("ga4_id", "")
    ga_snippet = ""
    if ga4:
        ga_snippet = (
            f'<script async src="https://www.googletagmanager.com/gtag/js?id={ga4}"></script>\n'
            "<script>window.dataLayer = window.dataLayer || [];"
            "function gtag(){dataLayer.push(arguments);}"
            f"gtag('js', new Date());gtag('config', '{ga4}');</script>"
        )
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{esc(title)}</title>
<meta name="description" content="{esc(description)}">
{can}
<meta name="robots" content="{robots}">
<meta name="google-adsense-account" content="ca-pub-8761432561530307">
<meta name="google-site-verification" content="t8rdoQBjCVY2Jb-P57JwH_wZ-nXgP2Lu_mn71L5xcRE">
<meta name="p:domain_verify" content="5186115618aebc16831ab61c4e76bcb2"/>
<script async src="https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js?client=ca-pub-8761432561530307" crossorigin="anonymous"></script>
{ga_snippet}
<meta property="og:type" content="{og_type}">
<meta property="og:site_name" content="{esc(SITE['name'])}">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(description)}">
<meta property="og:url" content="{url(path)}">
<meta property="og:image" content="{BASE}/og-image.png">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{esc(title)}">
<meta name="twitter:description" content="{esc(description)}">
<meta name="twitter:image" content="{BASE}/og-image.png">
<link rel="icon" type="image/svg+xml" href="/favicon.svg">
<link rel="alternate" type="application/rss+xml" title="{esc(SITE['name'])} — latest guides" href="/feed.xml">
<link rel="stylesheet" href="/assets/style.css">
{''.join(blocks)}
</head>"""

def header(active=""):
    links = [("/", "Home", ""), ("/start-here/", "Start Here", ""), ("/guides/", "Guides", ""),
             ("/tools/", "Free Tools", "tools-pill"), ("/faq/", "FAQ", ""),
             ("/resources/", "Resources", "nav-optional"), ("/about/", "About", "nav-optional")]
    items = "".join(f'<a href="{h}"' + (f' class="{c}"' if c else "") + f'>{t}</a>' for h, t, c in links)
    cats = "".join(f'<a href="/{c["slug"]}/">{esc(c["name"].replace("Pinterest ", ""))}</a>' for c in content.CATEGORIES)
    return f"""<body>
<a class="skip" href="#main">Skip to content</a>
<div class="progress" id="progress"></div>
<header class="site"><div class="wrap nav">
  <a class="logo" href="/"><span class="mark">{icon('pin', 21)}</span><span>Pinterest Earning Method<small>Learn · Pin · Grow</small></span></a>
  <nav class="main" id="mainnav" aria-label="Main">{items}</nav>
  <a class="searchbtn" href="/search/" aria-label="Search the site">{icon('search', 21)}</a>
  <a class="cta" href="/guides/pinterest-keyword-title-generator/">Keyword Tool</a>
  <button class="iconbtn" id="burger" aria-label="Open menu"><svg width="26" height="26" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><path d="M4 6h16M4 12h16M4 18h16"/></svg></button>
</div></header>
<main id="main">"""

def footer():
    cats = "".join(f'<a href="/{c["slug"]}/">{esc(c["name"])}</a>' for c in content.CATEGORIES)
    guides = "".join(f'<a href="/guides/{g["slug"]}/">{esc(g["title"].split(":")[0])}</a>' for g in GUIDES[:6])
    return f"""</main>
<footer class="site"><div class="wrap">
  <div class="cols">
    <div class="brand">
      <a class="logo" href="/" style="color:#fff"><span class="mark">{icon('pin', 21)}</span><span>Pinterest Earning Method</span></a>
      <p>{esc(SITE['description'])}</p>
    </div>
    <div><p class="fhead">Growth Topics</p>{cats}</div>
    <div><p class="fhead">Popular Guides</p>{guides}</div>
    <div><p class="fhead">Site</p>
      <a href="/start-here/">Start Here</a><a href="/guides/">All Guides</a><a href="/tools/">Free Tools</a><a href="/faq/">FAQ</a><a href="/resources/">Resources</a>
      <a href="/about/">About</a><a href="/contact/">Contact</a><a href="/search/">Search</a>
    </div>
    <div><p class="fhead">Follow</p>
      <a href="/feed.xml">RSS feed — new guides</a>
      <a href="https://www.pinterest.com/wexontech/" target="_blank" rel="noopener">Pinterest — @wexontech</a>
      <a href="https://www.youtube.com/@EarnMoneyOnlineGuides" target="_blank" rel="noopener">YouTube — Earn Money Online Guides</a>
      <a href="https://www.facebook.com/earn.money.834008" target="_blank" rel="noopener">Facebook — Earn Money</a>
      <a href="https://www.instagram.com/thedigitalofficeservice19" target="_blank" rel="noopener">Instagram — @thedigitalofficeservice19</a>
    </div>
  </div>
  <div class="legal">
    <span>© <span id="yr">2026</span> Pinterest Earning Method. Educational content only — no earnings are guaranteed. Not affiliated with Pinterest, Inc. Published by Digital Office Services.</span>
    <span><a href="/privacy-policy/" style="display:inline">Privacy Policy</a> · <a href="/terms/" style="display:inline">Terms</a> · <a href="/affiliate-disclosure/" style="display:inline">Affiliate Disclosure</a></span>
  </div>
</div></footer>
<button id="toTop" aria-label="Back to top"><svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round"><path d="M12 19V5"/><path d="m5 12 7-7 7 7"/></svg></button>
<script src="/assets/app.js" defer></script>
</body></html>"""

# ---------------------------------------------------------------- rendering blocks
LINK_RE = re.compile(r"\[([^\]]+)\]\((https?://[^)\s]+|mailto:[^)\s]+|/[^)\s]*)\)")

def linkify(escaped_text):
    """Turn [label](/path/) or [label](https://...) in already-escaped text into anchors."""
    def rep(m):
        label, href = m.group(1), m.group(2)
        if href.startswith("http"):
            return f'<a href="{href}" target="_blank" rel="noopener">{label}</a>'
        return f'<a href="{href}">{label}</a>'
    return LINK_RE.sub(rep, escaped_text)

def faq_answer_html(text):
    """FAQ answers may contain [label](/path/) links — render them as real anchors.
    Used for both the visible <details> HTML and the FAQPage JSON-LD answer text
    (Google accepts <a> tags in FAQ answer text). Fixes F-1 (6 Dec 2026 postmortem):
    FAQ answers previously showed raw markdown syntax to readers and in schema."""
    return linkify(esc(text))

def render_blocks(blocks):
    out = []
    for b in blocks:
        kind = b[0]
        if kind == "p":
            out.append(f"<p>{linkify(esc(b[1]))}</p>")
        elif kind == "h3":
            out.append(f"<h3>{esc(b[1])}</h3>")
        elif kind in ("ul", "ol"):
            items = "".join(f"<li>{linkify(esc(i))}</li>" for i in b[1])
            out.append(f"<{kind}>{items}</{kind}>")
        elif kind == "callout":
            out.append(f'<div class="callout"><b>{esc(b[1])}</b><p>{linkify(esc(b[2]))}</p></div>')
        elif kind == "table":
            thead = "".join(f"<th>{linkify(esc(h))}</th>" for h in b[1])
            rows = "".join("<tr>" + "".join(f"<td>{linkify(esc(cell))}</td>" for cell in r) + "</tr>" for r in b[2])
            out.append(f'<div class="tblwrap"><table><thead><tr>{thead}</tr></thead><tbody>{rows}</tbody></table></div>')
        elif kind == "img":
            out.append(f'<figure><img src="{esc(b[1])}" alt="{esc(b[2])}" loading="lazy"><figcaption>{linkify(esc(b[3]))}</figcaption></figure>')
        elif kind == "video":
            # ("video", youtube_id, title, caption) — click-to-load facade; iframe is
            # only created by app.js after a click (youtube-nocookie, no tracking before).
            play = ('<svg width="26" height="26" viewBox="0 0 24 24" fill="#fff" aria-hidden="true">'
                    '<path d="M8 5v14l11-7z"/></svg>')
            out.append(
                f'<figure class="videoembed"><div class="vframe short">'
                f'<button type="button" class="vplay" data-yt="{esc(b[1])}" data-title="{esc(b[2])}" '
                f'aria-label="Play video: {esc(b[2])}"><span class="pbtn">{play}</span>'
                f'<span class="vt">{esc(b[2])}</span><span class="vs">Our own video — tap to play (YouTube)</span></button>'
                f'</div><figcaption>{linkify(esc(b[3]))}</figcaption></figure>')
        elif kind == "html":
            # ("html", raw_html) — trusted, author-written HTML only (calculator etc.)
            out.append(b[1])
    return "\n".join(out)

def guide_card(g):
    cat = CATS[g["category"]]
    return f"""<a class="gcard" href="/guides/{g['slug']}/" data-cat="{g['category']}">
  <div class="thumb" style="background:{GRADIENTS[g['category']]}"><span class="ticon">{icon(cat['icon'], 30)}</span><b>{esc(g['title'].split(':')[0])}</b></div>
  <div class="body"><span class="cat">{esc(cat['name'])}</span><p>{esc(g['excerpt'])}</p>
  <span class="meta"><span>{g['read_mins']} min read</span><span>Guide</span></span></div></a>"""

def cat_card(c):
    n = len([g for g in GUIDES if g["category"] == c["slug"]])
    return f"""<a class="catcard" href="/{c['slug']}/">
  <span class="chip">{icon(c['icon'], 26)}</span>
  <h3>{esc(c['name'])}</h3><p>{esc(c['tagline'])}</p>
  <span class="go">{n} guide{'s' if n != 1 else ''} — start learning {icon('arrow', 16)}</span></a>"""

# ---------------------------------------------------------------- pages
def page_home():
    featured = [GUIDE_BY_SLUG[s] for s in ["how-to-grow-on-pinterest", "pinterest-seo-guide", "pinterest-analytics-explained"]]
    latest = [g for g in GUIDES if g not in featured]
    cats = "".join(cat_card(c) for c in content.CATEGORIES)
    feat = "".join(guide_card(g) for g in featured)
    lat = "".join(guide_card(g) for g in latest[:9])
    body = f"""
<section class="hero"><div class="wrap">
  <span class="eyebrow">{icon('pin', 14)} Grow on Pinterest — with real data</span>
  <h1>Grow on Pinterest with <em>real data</em>, not hype</h1>
  <p class="lede">15 free Pinterest tools plus honest guides on impressions, pin clicks, outbound clicks, Pinterest SEO and niche research — every number from our own beginner account, shown with screenshots. No income claims, ever.</p>
  <p class="sub">Published by Digital Office Services and run on our own Pinterest account, <a href="https://www.pinterest.com/wexontech/" target="_blank" rel="noopener">@wexontech</a> — the same account every screenshot and number on this site comes from. <a href="/about/">About this site</a>.</p>
  <div class="actions"><a class="btn" href="/guides/pinterest-keyword-title-generator/">Free Keyword &amp; Title Generator {icon('arrow', 17)}</a><a class="btn ghost" href="/start-here/">Start Here</a><a class="btn ghost" href="/tools/">All Free Tools</a></div>
  <div class="trustrow">
    <span>{icon('check', 16)} Real account numbers, with screenshots</span>
    <span>{icon('check', 16)} Official rules, cited honestly</span>
    <span>{icon('check', 16)} Free — no course to buy</span>
    <span>{icon('check', 16)} Beginner-first, step by step</span>
  </div>
</div></section>
<section class="block" style="padding-top:34px;padding-bottom:6px"><div class="wrap">
  <p class="kicker">Free tools — no sign-up, nothing uploaded</p>
  <h2 class="title">Tools first: fix your pin in seconds</h2>
  <p class="sub">All 15 free tools run in your browser. Guides teach the system; tools do the mechanical work. Start with the flagship Keyword &amp; Pin Title Generator, then check, resize and measure — every tool runs in your browser.</p>
  <div class="home-tools">
    <a class="toolcard" href="/guides/pinterest-keyword-title-generator/"><div class="tc-ic" style="background:linear-gradient(135deg,#A8001B,#E60023 55%,#FF5A3C)"><svg width="30" height="30" viewBox="0 0 24 24" fill="none" stroke="#fff" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="10.5" cy="10.5" r="6.5"/><line x1="15.5" y1="15.5" x2="21" y2="21"/><path d="M8 10.5h5M10.5 8v5"/></svg></div><h3>Keyword &amp; Pin Title Generator</h3><p>Topic in — keyword phrases, pin titles and a description out.</p><span class="go">Open tool →</span></a>
    <a class="toolcard" href="/guides/pinterest-pin-maker/"><div class="tc-ic" style="background:linear-gradient(135deg,#A8001B,#E60023 55%,#FF5A3C)"><svg width="30" height="30" viewBox="0 0 24 24" fill="none" stroke="#fff" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="4" y="2.5" width="16" height="19" rx="2.5"/><circle cx="9.5" cy="8.5" r="1.8"/><path d="M4 17l5-5 3.5 3.5L16 12l4 4"/></svg></div><h3>Free Pinterest Pin Maker</h3><p>Design a 1000 × 1500 pin with your photo and download it — no watermark.</p><span class="go">Open tool →</span></a>
    <a class="toolcard" href="/guides/pinterest-bulk-pin-maker/"><div class="tc-ic" style="background:linear-gradient(135deg,#A8001B,#E60023 55%,#FF5A3C)"><svg width="30" height="30" viewBox="0 0 24 24" fill="none" stroke="#fff" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="7" y="2.5" width="13" height="16" rx="2.5"/><path d="M4 6v13.5A2 2 0 0 0 6 21.5h11"/></svg></div><h3>Bulk Pin Maker</h3><p>Paste headlines, download up to 50 matching pins in one batch.</p><span class="go">Open tool →</span></a>
    <a class="toolcard" href="/guides/pinterest-collage-maker/"><div class="tc-ic" style="background:linear-gradient(135deg,#C40020,#FF5A3C)"><svg width="30" height="30" viewBox="0 0 24 24" fill="none" stroke="#fff" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="3" y="3" width="18" height="18" rx="2.5"/><path d="M3 12h18M12 12v9"/></svg></div><h3>Pinterest Collage Maker</h3><p>Combine 2–6 photos into one tall collage pin.</p><span class="go">Open tool →</span></a>
    <a class="toolcard" href="/guides/pinterest-board-cover-maker/"><div class="tc-ic" style="background:linear-gradient(135deg,#B8001C,#FF7A45)"><svg width="30" height="30" viewBox="0 0 24 24" fill="none" stroke="#fff" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="3" y="3" width="8" height="8" rx="1.5"/><rect x="13" y="3" width="8" height="8" rx="1.5"/><rect x="3" y="13" width="8" height="8" rx="1.5"/><rect x="13" y="13" width="8" height="8" rx="1.5"/></svg></div><h3>Board Cover Maker</h3><p>Matching 1000 × 1000 covers for all your boards at once.</p><span class="go">Open tool →</span></a>
    <a class="toolcard" href="/guides/pin-title-description-checker/"><div class="tc-ic" style="background:linear-gradient(135deg,#C40020,#FF5A3C)"><svg width="30" height="30" viewBox="0 0 24 24" fill="none" stroke="#fff" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="12" cy="12" r="9"/><path d="M8 12.5l2.7 2.7L16.5 9"/></svg></div><h3>Pin Title &amp; Description Checker</h3><p>Score your pin text out of 100, one fix per point lost.</p><span class="go">Open tool →</span></a>
    <a class="toolcard" href="/guides/pin-image-size-checker/"><div class="tc-ic" style="background:linear-gradient(135deg,#C40020,#FF7A45)"><svg width="30" height="30" viewBox="0 0 24 24" fill="none" stroke="#fff" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="3" y="4" width="18" height="16" rx="2.5"/><circle cx="9" cy="9.5" r="1.8"/><path d="M4 18l5-5 3.5 3.5L16 13l4 4"/></svg></div><h3>Pin Image Size Checker</h3><p>Check any pin image and download it at 1000 × 1500.</p><span class="go">Open tool →</span></a>
    <a class="toolcard" href="/guides/pinterest-board-name-generator/"><div class="tc-ic" style="background:linear-gradient(135deg,#A8001B,#E60023)"><svg width="30" height="30" viewBox="0 0 24 24" fill="none" stroke="#fff" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="3" y="3.5" width="18" height="17" rx="2.5"/><line x1="9" y1="3.5" x2="9" y2="20.5"/><line x1="15" y1="3.5" x2="15" y2="20.5"/><line x1="3" y1="10" x2="9" y2="10"/><line x1="15" y1="14" x2="21" y2="14"/></svg></div><h3>Board Name Generator</h3><p>Keyword-first board names plus a description draft.</p><span class="go">Open tool →</span></a>
    <a class="toolcard" href="/guides/pinterest-engagement-calculator/"><div class="tc-ic" style="background:linear-gradient(135deg,#B8001C,#FF5A3C)"><svg width="30" height="30" viewBox="0 0 24 24" fill="none" stroke="#fff" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="5" y="2.5" width="14" height="19" rx="2.5"/><line x1="8.5" y1="7" x2="15.5" y2="7"/><line x1="8.5" y1="18.6" x2="15.5" y2="18.6"/></svg></div><h3>Engagement Calculator</h3><p>Your Pinterest rates, compared with our real numbers.</p><span class="go">Open tool →</span></a>
    <a class="toolcard" href="/guides/pinterest-pin-description-generator/"><div class="tc-ic" style="background:linear-gradient(135deg,#C40020,#FF5A3C)"><svg width="30" height="30" viewBox="0 0 24 24" fill="none" stroke="#fff" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 3h11l3 3v15H5z"/><path d="M8.5 9h7M8.5 13h7M8.5 17h4.5"/></svg></div><h3>Pin Description Generator</h3><p>Five keyword-first pin descriptions, counted against the 800-character limit.</p><span class="go">Open tool →</span></a>
    <a class="toolcard" href="/guides/pinterest-hashtag-generator/"><div class="tc-ic" style="background:linear-gradient(135deg,#A8001B,#E60023)"><svg width="30" height="30" viewBox="0 0 24 24" fill="none" stroke="#fff" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M9 3L7 21M17 3l-2 18M4 8.5h17M3 15.5h17"/></svg></div><h3>Pinterest Hashtag Generator</h3><p>Small, relevant hashtag sets from your topic — keywords first, tags second.</p><span class="go">Open tool →</span></a>
    <a class="toolcard" href="/guides/pinterest-bio-generator/"><div class="tc-ic" style="background:linear-gradient(135deg,#B8001C,#FF7A45)"><svg width="30" height="30" viewBox="0 0 24 24" fill="none" stroke="#fff" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="12" cy="8" r="4"/><path d="M4.5 20.5c1.6-3.6 4.4-5 7.5-5s5.9 1.4 7.5 5"/></svg></div><h3>Pinterest Bio Generator</h3><p>Keyword-first profile bios with character counts, short first line included.</p><span class="go">Open tool →</span></a>
    <a class="toolcard" href="/guides/pinterest-username-generator/"><div class="tc-ic" style="background:linear-gradient(135deg,#C40020,#FF5A3C)"><svg width="30" height="30" viewBox="0 0 24 24" fill="none" stroke="#fff" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="12" cy="12" r="4"/><path d="M16 12v1.5a2.5 2.5 0 0 0 5 0V12a9 9 0 1 0-3.5 7.2"/></svg></div><h3>Pinterest Username Generator</h3><p>Format-valid handle ideas from your brand and niche, plus a format checker.</p><span class="go">Open tool →</span></a>
    <a class="toolcard" href="/guides/pinterest-content-calendar-template/"><div class="tc-ic" style="background:linear-gradient(135deg,#A8001B,#E60023)"><svg width="30" height="30" viewBox="0 0 24 24" fill="none" stroke="#fff" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="3.5" y="5" width="17" height="16" rx="2.5"/><path d="M3.5 10h17M8 3v4M16 3v4"/></svg></div><h3>Content Calendar Template</h3><p>A dated fresh-pin plan with rotating themes, seasonal notes and CSV download.</p><span class="go">Open tool →</span></a>
    <a class="toolcard" href="/guides/pinterest-utm-link-builder/"><div class="tc-ic" style="background:linear-gradient(135deg,#B8001C,#FF7A45)"><svg width="30" height="30" viewBox="0 0 24 24" fill="none" stroke="#fff" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M10 14a4 4 0 0 0 5.7 0l3-3a4 4 0 1 0-5.7-5.7l-1.5 1.5"/><path d="M14 10a4 4 0 0 0-5.7 0l-3 3a4 4 0 1 0 5.7 5.7l1.5-1.5"/></svg></div><h3>Pinterest UTM Link Builder</h3><p>Tracked pin links for GA4, with bulk mode — stop losing Pinterest inside Direct.</p><span class="go">Open tool →</span></a>
  </div>
  <p style="text-align:center;margin-top:20px"><a class="btn ghost" href="/tools/">See all free tools {icon('arrow', 16)}</a></p>
</div></section>
<section class="block"><div class="wrap">
  <p class="kicker">Our first month, in numbers</p>
  <h2 class="title">142 → 2,183 impressions. 0 → 9 website visits.</h2>
  <p class="sub">One beginner account, 30 days, steady fresh pins. Small numbers, honestly labelled — see the full record with screenshots on <a href="/guides/our-pinterest-results/">Our Pinterest Results</a> (updated monthly; figures below are pins linking to this website, 30 days to 25 November 2026).</p>
  <div class="statgrid">
    <div class="stat"><span class="num">142 → 2,183</span><h3>Impressions</h3><p>15 pins on 12 November 2026 grew to 36 pins by 25 November. Whole account, same period: 10,637 impressions (30 Oct–29 Nov 2026).</p></div>
    <div class="stat"><span class="num">74</span><h3>Pin clicks</h3><p>People who opened a pin — a 3.39% engagement rate on the 25 November figures. Impressions flatter; pin clicks show real interest.</p></div>
    <div class="stat"><span class="num">9</span><h3>Outbound clicks</h3><p>Actual visits to this website — a 0.41% outbound click rate. This is the number every guide on this site is built to grow.</p></div>
  </div>
  <p class="sub" style="margin-top:26px">These are our own Pinterest Analytics screens — one beginner account, first month. Small numbers, dated, and updated monthly on <a href="/guides/our-pinterest-results/">Our Pinterest Results</a>.</p>
  <div class="grid c2 proofgrid" style="margin-top:18px">
    <figure><a href="/guides/our-pinterest-results/"><img src="/assets/img/pinterest-analytics-overview.png" alt="Pinterest Analytics overview for @wexontech, last 30 days: 10.64k impressions, 363 engagements, 24 outbound clicks, 1 save, 415 total audience, 19 engaged audience." loading="lazy"></a><figcaption>Analytics overview, 30 October – 29 November 2026. Impressions 10,637; engagements 363; outbound clicks 24; saves 1; total audience 415; engaged audience 19.</figcaption></figure>
    <figure><a href="/guides/our-pinterest-results/"><img src="/assets/img/funnel-our-numbers.svg" alt="Funnel diagram of our numbers for pins to this website, 30 days to 25 November 2026: 2,183 impressions, 74 pin clicks (3.39%), 9 outbound clicks (0.41%), 0 saves." loading="lazy"></a><figcaption>The funnel behind the totals above: 36 pins, 30 days to 25 November 2026. Each step is a small fraction of the one before — that is normal early-account behaviour.</figcaption></figure>
  </div>
  <div class="grid c3" style="margin-top:26px">{feat}</div>
</div></section>
<section class="block" style="padding-top:6px"><div class="wrap">
  <p class="kicker">Choose your topic</p>
  <h2 class="title">Growth first. Earning after traffic.</h2>
  <p class="sub">Every earning route needs outbound clicks first. Learn growth, measure honestly, then add one earning route — in that order.</p>
  <div class="grid c3">{cats}</div>
</div></section>
<section class="block" style="padding-top:6px"><div class="wrap">
  <div class="band"><h2>New here? Follow the roadmap.</h2>
  <p>The biggest beginner mistake is trying everything at once. Our Start Here path gives you one step at a time, in the right order.</p>
  <div class="steps">
    <div class="step"><span class="n">1</span><h3>Set up + check demand</h3><p>Free business account, claimed website, and a niche validated in Pinterest Trends — before you create anything.</p></div>
    <div class="step"><span class="n">2</span><h3>Learn Pinterest SEO</h3><p>Keywords are the engine under every result. One guide teaches the whole system.</p></div>
    <div class="step"><span class="n">3</span><h3>Publish for 90 days</h3><p>Consistent, fresh pins. Review analytics monthly and double down on what earns clicks.</p></div>
  </div>
  <p style="margin-top:26px"><a class="btn" href="/start-here/">Open the Start Here roadmap {icon('arrow', 17)}</a></p>
  </div>
</div></section>
<section class="block"><div class="wrap">
  <p class="kicker">How this site works</p>
  <h2 class="title">Real account, official rules, no hype</h2>
  <p class="sub">Every guide here is written from one beginner Pinterest account we run ourselves, checked against Pinterest's own help pages and the official terms of every program we mention. Where we show numbers, they are ours — small, dated and screenshot-backed. Where a rule matters, we link the official source so you can confirm it yourself. Some links on this site are affiliate links, disclosed where they appear — see our <a href="/affiliate-disclosure/">Affiliate Disclosure</a>. Start with <a href="/start-here/">Start Here</a>, check the evidence on <a href="/guides/our-pinterest-results/">Our Pinterest Results</a>, or browse the <a href="/resources/">official references</a> behind every guide.</p>
</div></section>
<section class="block"><div class="wrap">
  <p class="kicker">Latest guides</p>
  <h2 class="title">Fresh from the library</h2>
  <p class="sub">Practical, structured and honest — every guide covers what it is, how it works, the steps, the rules and the mistakes, with our real data where we have it.</p>
  <div class="grid c3">{lat}</div>
  <p style="text-align:center;margin-top:34px"><a class="btn ghost" href="/guides/">See all {len(GUIDES)} guides {icon('arrow', 16)}</a></p>
</div></section>"""
    return head(SITE["name"] + " — Grow on Pinterest With Real Data", HOME_DESCRIPTION, "/") + header() + body + footer()

def page_category(c):
    guides = [g for g in GUIDES if g["category"] == c["slug"]]
    cards = "".join(guide_card(g) for g in guides)
    points = "".join(f"<li>{esc(p)}</li>" for p in c["points"])
    keep = c.get("keep_learning")
    if keep:
        related = [GUIDE_BY_SLUG[s] for s in keep if s in GUIDE_BY_SLUG]
    else:
        related = [g for g in GUIDES if g["category"] != c["slug"]][:3]
    rel = "".join(guide_card(g) for g in related)
    prose_html = ""
    if c.get("sections"):
        parts = []
        for heading, blocks in c["sections"]:
            parts.append(f'<h2 id="{slugify(heading)}">{esc(heading)}</h2>\n{render_blocks(blocks)}')
        prose_html = '<article class="prose" style="max-width:760px">' + "\n".join(parts) + "</article>"
    faq_html, faq_ld = "", None
    if c.get("faqs"):
        items = "".join(f"<details><summary>{esc(q)}</summary><p>{faq_answer_html(a)}</p></details>" for q, a in c["faqs"])
        faq_html = f'<div class="faq" style="max-width:760px"><h2 style="font-family:var(--serif);font-size:26px;margin-bottom:14px">Frequently asked questions</h2>{items}</div>'
        faq_ld = {"@context": "https://schema.org", "@type": "FAQPage",
                  "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": faq_answer_html(a)}} for q, a in c["faqs"]]}
    ld = {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "Home", "item": BASE + "/"},
        {"@type": "ListItem", "position": 2, "name": c["name"], "item": url("/" + c["slug"] + "/")}]}
    extra_ld = [ld] + ([faq_ld] if faq_ld else [])
    body = f"""
<div class="wrap">
  <p class="crumbs"><a href="/">Home</a> › {esc(c['name'])}</p>
  <div class="page-head">
    <span class="eyebrow" style="display:inline-flex;gap:8px;align-items:center;background:#fff;border:1px solid var(--line);color:var(--red-dark);font-weight:700;font-size:13px;letter-spacing:.08em;text-transform:uppercase;padding:8px 15px;border-radius:999px">{icon(c['icon'], 15)} Topic</span>
    <h1>{esc(c['name'])}</h1>
    <p>{esc(c['description'])}</p>
  </div>
  <div class="takeaways" style="max-width:760px"><h2 class="boxhead">What you'll learn here</h2><ul>{points}</ul></div>
  {prose_html}
  {faq_html}
  <section class="block" style="padding-top:20px">
    <div class="grid c3">{cards}</div>
  </section>
  <section class="related"><h2 class="title" style="text-align:left;margin-left:0">Keep learning</h2>
  <div class="grid c3" style="margin-top:22px">{rel}</div></section>
</div>"""
    return head(c.get("meta_title") or f"{c['name']}: Guides & Tutorials", c["description"],
                "/" + c["slug"] + "/", extra_jsonld=extra_ld) + header() + body + footer()

def page_guide(g):
    cat = CATS[g["category"]]
    toc_items, sections_html = [], []
    for heading, blocks in g["sections"]:
        anchor = slugify(heading)
        toc_items.append(f'<a href="#{anchor}">{esc(heading)}</a>')
        sections_html.append(f'<h2 id="{anchor}">{esc(heading)}</h2>\n{render_blocks(blocks)}')
    takeaways = ""
    if g["key_takeaways"]:
        items = "".join(f"<li>{esc(t)}</li>" for t in g["key_takeaways"])
        takeaways = f'<div class="takeaways"><h2 class="boxhead">Key takeaways</h2><ul>{items}</ul></div>'
    faq_html, faq_ld = "", None
    if g["faqs"]:
        items = "".join(f"<details><summary>{esc(q)}</summary><p>{faq_answer_html(a)}</p></details>" for q, a in g["faqs"])
        faq_html = f'<div class="faq"><h2 style="font-family:var(--serif);font-size:26px;margin-bottom:14px">Frequently asked questions</h2>{items}</div>'
        faq_ld = {"@context": "https://schema.org", "@type": "FAQPage",
                  "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": faq_answer_html(a)}} for q, a in g["faqs"]]}
    related = [x for x in GUIDES if x["category"] == g["category"] and x["slug"] != g["slug"]]
    if len(related) < 3:
        related += [x for x in GUIDES if x["category"] != g["category"] and x not in related][:3 - len(related)]
    rel = "".join(guide_card(x) for x in related[:3])
    sources_html = ""
    if g.get("sources"):
        items = "".join(f'<li><a href="{esc(u)}" target="_blank" rel="noopener">{esc(label)}</a></li>' for label, u in g["sources"])
        sources_html = (f'<div class="sources"><h2 class="boxhead">Official sources & further reading</h2><ul>{items}</ul>'
                        f'<p>Program terms and platform features change over time — always confirm the details on the official page before acting on them.</p><p>All <a href="/resources/">official sources and references</a> for this guide are collected on the Resources page.</p></div>')
    article_ld = {"@context": "https://schema.org", "@type": "Article",
                  "headline": g["title"], "description": g["description"],
                  "author": {"@type": "Organization", "name": SITE["name"]},
                  "publisher": {"@type": "Organization", "name": SITE["name"],
                                "sameAs": ["https://www.pinterest.com/wexontech/",
                                           "https://www.youtube.com/@EarnMoneyOnlineGuides",
                                           "https://www.facebook.com/earn.money.834008",
                                           "https://www.instagram.com/thedigitalofficeservice19"]},
                  "dateModified": page_lastmod("/guides/" + g["slug"] + "/"),
                  "mainEntityOfPage": url("/guides/" + g["slug"] + "/")}
    crumb_ld = {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "Home", "item": BASE + "/"},
        {"@type": "ListItem", "position": 2, "name": cat["name"], "item": url("/" + cat["slug"] + "/")},
        {"@type": "ListItem", "position": 3, "name": g["title"].split(":")[0], "item": url("/guides/" + g["slug"] + "/")}]}
    body = f"""
<div class="wrap">
  <p class="crumbs"><a href="/">Home</a> › <a href="/{cat['slug']}/">{esc(cat['name'])}</a> › Guide</p>
  <div class="article-head">
    <span class="cat">{esc(cat['name'])}</span>
    <h1>{esc(g['title'])}</h1>
    <p class="excerpt">{esc(g['excerpt'])}</p>
    <div class="meta"><span>{g['read_mins']} min read</span><span>By the {esc(SITE['name'])} team</span><span>Last reviewed: {esc(g.get('last_reviewed') or REVIEW_LABEL)}</span><span>Educational guide — no earnings guaranteed</span></div>
  </div>
  <div class="layout">
    <aside class="toc"><p class="tochead">In this guide</p>{''.join(toc_items)}</aside>
    <article class="prose">
      {''.join(sections_html)}
      {takeaways}
      {faq_html}
      {sources_html}
      <div class="callout"><b>Keep learning</b><p>Read the other guides in <a href="/{cat['slug']}/">{esc(cat['name'])}</a>, or follow the <a href="/start-here/">Start Here roadmap</a> if you're building your first 90-day plan.</p></div>
    </article>
  </div>
  <section class="related"><h2 class="title" style="text-align:left;margin-left:0">Related guides</h2>
  <div class="grid c3" style="margin-top:22px">{rel}</div></section>
</div>"""
    html = head(g["meta_title"], g["description"], "/guides/" + g["slug"] + "/",
                og_type="article", extra_jsonld=[article_ld, crumb_ld])
    if faq_ld:
        html = html.replace("</head>", f'<script type="application/ld+json">{json.dumps(faq_ld)}</script></head>')
    return html + header() + body + footer()

def page_static(slug):
    p = content.PAGES[slug]
    crumb_ld = {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "Home", "item": BASE + "/"},
        {"@type": "ListItem", "position": 2, "name": p["title"], "item": url("/" + slug + "/")}]}
    secs = "".join(f'<h2 id="{slugify(h)}">{esc(h)}</h2>{render_blocks(b)}' for h, b in p["sections"])
    extra = ""
    if slug == "contact":
        extra = f"""
<form class="mailto" id="contactForm" data-mail="{esc(SITE['contact_email'])}">
  <label for="cf-name">Your name</label><input id="cf-name" required autocomplete="name">
  <label for="cf-email">Your email</label><input id="cf-email" type="email" required autocomplete="email">
  <label for="cf-msg">Message</label><textarea id="cf-msg" rows="5" required></textarea>
  <button type="submit">Send via your email app</button>
  <p style="font-size:13.5px;color:var(--muted);margin-top:10px">This opens your own email program with the message addressed to us — nothing is stored by this website.</p>
</form>"""
    faq_html, faq_ld = "", None
    if p.get("faqs"):
        items = "".join(f"<details><summary>{esc(q)}</summary><p>{faq_answer_html(a)}</p></details>" for q, a in p["faqs"])
        faq_html = f'<div class="faq" style="max-width:760px"><h2 style="font-family:var(--serif);font-size:26px;margin-bottom:14px">Frequently asked questions</h2>{items}</div>'
        faq_ld = {"@context": "https://schema.org", "@type": "FAQPage",
                  "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": faq_answer_html(a)}} for q, a in p["faqs"]]}
    wrap_cls = "wrap tools-page" if slug == "tools" else "wrap"
    body = f"""
<div class="{wrap_cls}">
  <p class="crumbs"><a href="/">Home</a> › {esc(p['title'])}</p>
  <div class="page-head"><h1>{esc(p['title'])}</h1><p>{esc(p['description'])}</p></div>
  <article class="prose" style="padding-bottom:40px">{secs}{extra}{faq_html}</article>
</div>"""
    extra_ld = [crumb_ld] + ([faq_ld] if faq_ld else [])
    return head(p["meta_title"], p["description"], "/" + slug + "/", extra_jsonld=extra_ld) + header() + body + footer()

def page_guides_index():
    chips = '<button class="chipbtn on" data-filter="all">All guides</button>' + "".join(
        f'<button class="chipbtn" data-filter="{c["slug"]}">{esc(c["name"].replace("Pinterest ", ""))}</button>' for c in content.CATEGORIES)
    cards = "".join(guide_card(g) for g in GUIDES)
    body = f"""
<div class="wrap">
  <div class="page-head" style="text-align:center;margin:0 auto">
    <h1>All Guides</h1>
    <p>Every guide on the site — structured, practical and honest. Filter by topic, or <a href="/search/">search the library</a>.</p>
    <p style="margin-top:10px">New here? Start with the <a href="/start-here/">Start Here roadmap</a> — it puts these guides in the right order for your first 90 days.</p>
  </div>
  <div class="chips">{chips}</div>
  <div class="grid c3" style="padding-bottom:50px">{cards}</div>
</div>"""
    return head(f"All Guides | {SITE['name']}",
                "Browse every Pinterest growth guide: impressions, analytics, SEO, keywords, niches, strategy and the honest earning routes that follow traffic.",
                "/guides/") + header() + body + footer()

def page_search():
    body = f"""
<div class="wrap">
  <div class="page-head" style="text-align:center;margin:0 auto">
    <h1>Search the library</h1>
    <p>Search all {len(GUIDES)} guides and pages by keyword — try “impressions”, “seo”, “trends”, “analytics”…</p>
  </div>
  <form class="searchbox" onsubmit="return false"><input id="q" type="search" placeholder="What do you want to learn?" aria-label="Search guides"></form>
  <div id="results" style="max-width:760px;margin:0 auto;padding-bottom:56px"></div>
</div>"""
    return head(f"Search | {SITE['name']}", "Search all Pinterest Earning Method guides and pages.",
                "/search/", canonical=True, robots="noindex, follow") + header() + body + footer()

def page_404():
    body = """
<div class="wrap"><div class="err404">
  <div class="big">404</div>
  <h1 style="font-family:var(--serif);font-size:32px;margin:10px 0">This pin fell off the board</h1>
  <p style="color:var(--ink-2)">The page you're looking for doesn't exist. Try the <a href="/guides/">guides library</a>, <a href="/search/">search</a>, or the <a href="/start-here/">Start Here roadmap</a>.</p>
</div></div>"""
    return head("Page Not Found | " + SITE["name"], "The page you requested could not be found.",
                "/404.html", canonical=False, robots="noindex, follow") + header() + body + footer()

FAVICON = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24"><rect width="24" height="24" rx="6" fill="#E60023"/><path d="M12 4a8 8 0 0 0-2.9 15.4c-.1-.8-.2-2 .1-2.9l1.2-5s-.3-.6-.3-1.5c0-1.4.8-2.4 1.8-2.4.9 0 1.3.6 1.3 1.4 0 .9-.6 2.2-.9 3.4-.2 1 .5 1.9 1.6 1.9 1.9 0 3.3-2 3.3-4.9 0-2.5-1.8-4.3-4.4-4.3a4.6 4.6 0 0 0-4.8 4.6c0 .9.4 1.9.8 2.4.1.1.1.2.1.3l-.3 1.2c0 .2-.2.2-.4.1-1.3-.6-2.2-2.5-2.2-4 0-3.3 2.4-6.3 6.9-6.3 3.6 0 6.4 2.6 6.4 6s-2 6.8-5.4 6.8c-1.1 0-2.1-.6-2.4-1.2l-.7 2.5c-.2.9-.9 2-1.3 2.7A8 8 0 1 0 12 4z" fill="#fff"/></svg>"""

# ---------------------------------------------------------------- build
def write(path, text):
    full = os.path.join(DIST, path)
    os.makedirs(os.path.dirname(full), exist_ok=True)
    with open(full, "w", encoding="utf-8") as f:
        f.write(text)
    print("  wrote", path)

def build_og_image():
    try:
        from PIL import Image, ImageDraw, ImageFont
        W, H = 1200, 630
        img = Image.new("RGB", (W, H), (28, 18, 16))
        d = ImageDraw.Draw(img)
        for x in range(W):
            t = x / W
            c = tuple(int(a + (b - a) * t) for a, b in zip((46, 16, 10), (230, 0, 35)))
            d.line([(x, 0), (x, H)], fill=tuple(int(v * 0.55) for v in c))
        bold = "/usr/share/fonts/truetype/noto/NotoSans-Bold.ttf"
        reg = "/usr/share/fonts/truetype/noto/NotoSans-Regular.ttf"
        d.rounded_rectangle([70, 70, 150, 150], radius=22, fill=(230, 0, 35))
        d.text((110, 110), "P", font=ImageFont.truetype(bold, 52), fill=(255, 255, 255), anchor="mm")
        d.text((70, 210), "Pinterest Earning Method", font=ImageFont.truetype(bold, 66), fill=(255, 255, 255))
        d.text((72, 300), "Grow on Pinterest with real data —", font=ImageFont.truetype(reg, 34), fill=(255, 224, 200))
        d.text((72, 348), "impressions, clicks, SEO and honest analytics.", font=ImageFont.truetype(reg, 34), fill=(255, 224, 200))
        d.text((72, 520), "REAL NUMBERS · REAL SCREENSHOTS · NO INCOME HYPE", font=ImageFont.truetype(bold, 24), fill=(255, 190, 150))
        img.save(os.path.join(DIST, "og-image.png"))
        print("  wrote og-image.png")
    except Exception as e:
        print("  og-image skipped:", e)

def main():
    if os.path.exists(DIST):
        shutil.rmtree(DIST)
    os.makedirs(os.path.join(DIST, "assets"))
    write("assets/style.css", CSS)
    write("assets/app.js", JS)
    # screenshots / images from src/assets -> dist/assets/img
    assets_src = os.path.join(HERE, "assets")
    if os.path.isdir(assets_src):
        for fn in sorted(os.listdir(assets_src)):
            if fn.lower().endswith((".png", ".jpg", ".jpeg", ".webp", ".svg")):
                dst = os.path.join(DIST, "assets", "img", fn)
                os.makedirs(os.path.dirname(dst), exist_ok=True)
                shutil.copyfile(os.path.join(assets_src, fn), dst)
                print("  copied assets/img/" + fn)
    # Sveltia CMS admin panel: static files from ../admin copied as-is to
    # dist/admin/ (served at /admin/). Deliberately NOT added to the sitemap.
    admin_src = os.path.join(HERE, "..", "admin")
    if os.path.isdir(admin_src):
        for fn in sorted(os.listdir(admin_src)):
            srcf = os.path.join(admin_src, fn)
            if os.path.isfile(srcf):
                dst = os.path.join(DIST, "admin", fn)
                os.makedirs(os.path.dirname(dst), exist_ok=True)
                shutil.copyfile(srcf, dst)
                print("  copied admin/" + fn)
    write("favicon.svg", FAVICON)
    write("index.html", page_home())
    for c in content.CATEGORIES:
        write(f"{c['slug']}/index.html", page_category(c))
    for g in GUIDES:
        write(f"guides/{g['slug']}/index.html", page_guide(g))
    write("guides/index.html", page_guides_index())
    for slug in content.PAGES:
        write(f"{slug}/index.html", page_static(slug))
    write("search/index.html", page_search())
    write("404.html", page_404())
    # search index
    idx = [{"title": g["title"], "url": f"/guides/{g['slug']}/", "category": CATS[g["category"]]["name"],
            "excerpt": g["excerpt"],
            "text": " ".join([g["title"], g["excerpt"]] + [h for h, _ in g["sections"]] +
                             [str(b) for _, bs in g["sections"] for b in bs if b[0] != "html"])}
           for g in GUIDES]
    idx += [{"title": c["name"], "url": f"/{c['slug']}/", "category": "Topic",
             "excerpt": c["description"], "text": c["name"] + " " + c["description"]} for c in content.CATEGORIES]
    idx += [{"title": p["title"], "url": f"/{s}/", "category": "Page", "excerpt": p["description"],
             "text": p["title"] + " " + p["description"]} for s, p in content.PAGES.items()]
    write("search/search-index.json", json.dumps(idx, indent=1))
    # NOTE: app.js fetches 'search-index.json' relative to /search/ — matches this path.
    # sitemap + robots
    paths = ["/", "/start-here/", "/guides/", "/tools/", "/faq/", "/resources/", "/about/", "/contact/",
             "/privacy-policy/", "/terms/", "/affiliate-disclosure/"]
    paths += [f"/{c['slug']}/" for c in content.CATEGORIES]
    paths += [f"/guides/{g['slug']}/" for g in GUIDES]
    sm = ['<?xml version="1.0" encoding="UTF-8"?>',
          '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
    for p in paths:
        pr = "1.0" if p == "/" else ("0.9" if p.startswith("/guides/") and p != "/guides/" else "0.8")
        sm.append(f"  <url><loc>{BASE}{p}</loc><lastmod>{sitemap_lastmod(p)}</lastmod><changefreq>monthly</changefreq><priority>{pr}</priority></url>")
    sm.append("</urlset>")
    write("sitemap.xml", "\n".join(sm))
    # Netlify redirects for URLs removed in the reposition (301 to closest live page).
    write("_redirects", "\n".join(f"{old} {new} 301" for old, new in REDIRECTS) + "\n")
    write("robots.txt", f"User-agent: *\nAllow: /\n\n"
          "User-agent: GPTBot\nAllow: /\n\n"
          "User-agent: OAI-SearchBot\nAllow: /\n\n"
          "User-agent: ClaudeBot\nAllow: /\n\n"
          "User-agent: PerplexityBot\nAllow: /\n\n"
          "User-agent: Google-Extended\nAllow: /\n\n"
          "User-agent: CCBot\nAllow: /\n\n"
          f"Sitemap: {BASE}/sitemap.xml\n")
    write("ads.txt", "google.com, pub-8761432561530307, DIRECT, f08c47fec0942fa0\n")
    write("googlef55dbc27ad241704.html", "google-site-verification: googlef55dbc27ad241704.html")
    # llms.txt — GEO: a plain-language map of the site for AI search/answer engines.
    llms = ["# Pinterest Earning Method", "",
            "> Free, beginner-first guides on growing on Pinterest: impressions, pin clicks, "
            "outbound clicks, Pinterest SEO, keyword research, niche research with Pinterest "
            "Trends, and honest analytics — every number from the publisher's own beginner "
            "account (@wexontech), published with screenshots. Earning routes (affiliate "
            "marketing, AdSense, digital products) are taught as processes after traffic "
            "exists. Published by Digital Office Services. No guaranteed-income claims.", "",
            "## Key facts",
            "- Publisher: Digital Office Services. Account: WEXON (@wexontech), a beginner Pinterest business account.",
            "- This website was claimed on Pinterest on 11 November 2026; the new address pinterest-earning-method.pages.dev was claimed on 7 December 2026.",
            "- Headline numbers (own Pinterest Analytics, dated on the results page): 142 impressions (15 pins, 12 Nov 2026) to 2,183 impressions, 74 pin clicks, 9 outbound clicks (36 pins, 25 Nov 2026); engagement rate 3.39%, outbound click rate 0.41%; whole account 10,637 impressions (30 Oct-29 Nov 2026). No income figures are claimed anywhere on this site; Pinterest pays $0 per view.",
            "- Free tools on this site (hub: /tools/): fifteen tools: a keyword & pin title generator (flagship), a pin maker, a bulk pin maker (up to 50 pins per batch), a collage maker, a board cover maker, pin description and hashtag generators, a pin title & description checker, a pin image size checker & resizer (1000x1500), board name, bio and username generators, a content calendar generator, a UTM link builder, and an engagement/outbound click rate calculator. All run entirely in the visitor's browser; nothing is uploaded.", "",
            "## Start here",
            f"- [Start Here roadmap]({BASE}/start-here/): the step-by-step path for a complete beginner.",
            f"- [Guides library]({BASE}/guides/): all guides in one place, filterable by category.",
            f"- [Pinterest FAQ]({BASE}/faq/): direct answers to the top beginner questions, each linked to its full guide.",
            f"- [Free Pinterest tools]({BASE}/tools/): fifteen tools — keyword & pin title generator, pin maker, bulk pin maker, collage maker, board cover maker, description/hashtag/bio/username generators, pin checker, image resizer, board name generator, content calendar, UTM builder and rate calculator — free, in-browser, nothing uploaded.", "",
            "## Categories"]
    llms += [f"- [{c['name']}]({BASE}/{c['slug']}/): {c['description']}" for c in content.CATEGORIES]
    llms += ["", "## Guides"]
    llms += [f"- [{g['title']}]({BASE}/guides/{g['slug']}/): {g['excerpt']}" for g in GUIDES]
    llms += ["", "## About this site",
             f"- [About]({BASE}/about/): who publishes this site and how its content is checked.",
             f"- [Affiliate Disclosure]({BASE}/affiliate-disclosure/): how affiliate links on this site work.",
             f"- [Contact]({BASE}/contact/): how to reach the publisher.", ""]
    write("llms.txt", "\n".join(llms))
    # feed.xml — RSS 2.0 feed of the guides (required by blog directories/aggregators).
    from datetime import date as _date
    _pub = _date.fromisoformat(NEW_DATE).strftime("%a, %d %b %Y 00:00:00 +0000")
    feed = ['<?xml version="1.0" encoding="UTF-8"?>',
            '<rss version="2.0" xmlns:atom="http://www.w3.org/2005/Atom">',
            "<channel>",
            f"<title>{esc(SITE['name'])}</title>",
            f"<link>{BASE}/</link>",
            f'<atom:link href="{BASE}/feed.xml" rel="self" type="application/rss+xml"/>',
            f"<description>{esc(HOME_DESCRIPTION)}</description>",
            "<language>en</language>",
            f"<lastBuildDate>{_pub}</lastBuildDate>"]
    for g in GUIDES:
        feed += ["<item>",
                 f"<title>{esc(g['title'])}</title>",
                 f"<link>{BASE}/guides/{g['slug']}/</link>",
                 f'<guid isPermaLink="true">{BASE}/guides/{g["slug"]}/</guid>',
                 f"<description>{esc(g['excerpt'])}</description>",
                 f"<pubDate>{_pub}</pubDate>",
                 "</item>"]
    feed += ["</channel>", "</rss>"]
    write("feed.xml", "\n".join(feed))
    build_og_image()
    print(f"BUILD COMPLETE — {len(paths)} sitemap URLs")

if __name__ == "__main__":
    main()
