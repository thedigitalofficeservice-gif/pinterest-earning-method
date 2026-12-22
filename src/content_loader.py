# -*- coding: utf-8 -*-
"""JSON content loader for Pinterest Earning Method.

Reads the per-item JSON files in src/content/ (the files Sveltia CMS edits at
/admin) and exposes SITE, CATEGORIES, GUIDES and PAGES in exactly the same
shapes as the legacy src/content.py module — including tuple-based sections,
blocks, FAQs and sources — so build.py renders byte-identical output.

build.py imports this module when src/content/guides/ exists; otherwise it
falls back to the legacy content.py. To regenerate the JSON files from
content.py, run src/convert_to_json.py (one-time migration tool).
"""
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))
CONTENT_DIR = os.path.join(HERE, "content")


def _load(path):
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def _load_dir(subdir):
    d = os.path.join(CONTENT_DIR, subdir)
    items = [_load(os.path.join(d, fn)) for fn in sorted(os.listdir(d))
             if fn.endswith(".json")]
    items.sort(key=lambda o: o.get("order", 0))
    return items


def _block_to_tuple(b):
    kind = b["type"]
    if kind == "p":
        return ("p", b["text"])
    if kind == "h3":
        return ("h3", b["text"])
    if kind == "ul":
        return ("ul", list(b["items"]))
    if kind == "ol":
        return ("ol", list(b["items"]))
    if kind == "callout":
        return ("callout", b["title"], b["text"])
    if kind == "table":
        return ("table", list(b["headers"]), [list(r) for r in b["rows"]])
    if kind == "img":
        return ("img", b["src"], b["alt"], b["caption"])
    if kind == "video":
        return ("video", b["youtube_id"], b["title"], b["caption"])
    if kind == "html":
        return ("html", b["html"])
    raise ValueError(f"unknown block type in JSON content: {kind!r}")


def _sections(sections):
    return [(s["heading"], [_block_to_tuple(b) for b in s["blocks"]])
            for s in sections]


def _faqs(faqs):
    return [(f["question"], f["answer"]) for f in faqs]


SITE = _load(os.path.join(CONTENT_DIR, "site.json"))

CATEGORIES = []
for _c in _load_dir("categories"):
    CATEGORIES.append({
        "slug": _c["slug"],
        "name": _c["name"],
        "tagline": _c["tagline"],
        "description": _c["description"],
        "meta_title": _c["meta_title"],
        "icon": _c["icon"],
        "points": list(_c.get("points", [])),
        "sections": _sections(_c.get("sections", [])),
        "faqs": _faqs(_c.get("faqs", [])),
        "keep_learning": list(_c.get("keep_learning", [])),
    })

GUIDES = []
for _g in _load_dir("guides"):
    GUIDES.append({
        "slug": _g["slug"],
        "category": _g["category"],
        "title": _g["title"],
        "meta_title": _g["meta_title"],
        "description": _g["description"],
        "excerpt": _g["excerpt"],
        "read_mins": _g["read_mins"],
        "sections": _sections(_g.get("sections", [])),
        "faqs": _faqs(_g.get("faqs", [])),
        "key_takeaways": list(_g.get("key_takeaways", [])),
        "sources": [(s["label"], s["url"]) for s in _g.get("sources", [])],
        "last_reviewed": _g.get("last_reviewed"),
    })

PAGES = {}
for _p in _load_dir("pages"):
    PAGES[_p["slug"]] = {
        "title": _p["title"],
        "meta_title": _p["meta_title"],
        "description": _p["description"],
        "sections": _sections(_p.get("sections", [])),
        "faqs": _faqs(_p.get("faqs", [])),
    }
