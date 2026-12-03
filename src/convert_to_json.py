#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""One-time converter: src/content.py  ->  src/content/*.json

Exports SITE, CATEGORIES, GUIDES and PAGES from the legacy Python module into
per-item JSON files that Sveltia CMS can edit and src/content_loader.py can read
back into exactly the same Python structures build.py expects.

Representation choices (documented in the CMS conversion changelog):
- Guides/categories/pages become one JSON file each, with an integer `order`
  field preserving the original list order (build output depends on it).
- Sections become [{"heading": ..., "blocks": [...]}, ...].
- Blocks become typed objects ({"type": "p", "text": ...}) so Sveltia's
  variable-type List widget can edit them. The loader converts them back to
  the exact tuples build.py renders, so build output is unchanged.
- FAQs become [{"question": ..., "answer": ...}]; sources become
  [{"label": ..., "url": ...}].

Run:  python3 src/convert_to_json.py
"""
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import content  # noqa: E402  (legacy source of truth being converted)

OUT = os.path.join(HERE, "content")


def block_to_obj(b):
    kind = b[0]
    if kind == "p":
        return {"type": "p", "text": b[1]}
    if kind == "h3":
        return {"type": "h3", "text": b[1]}
    if kind == "ul":
        return {"type": "ul", "items": list(b[1])}
    if kind == "ol":
        return {"type": "ol", "items": list(b[1])}
    if kind == "callout":
        return {"type": "callout", "title": b[1], "text": b[2]}
    if kind == "table":
        return {"type": "table", "headers": list(b[1]),
                "rows": [list(r) for r in b[2]]}
    if kind == "img":
        return {"type": "img", "src": b[1], "alt": b[2], "caption": b[3]}
    if kind == "video":
        return {"type": "video", "youtube_id": b[1], "title": b[2], "caption": b[3]}
    if kind == "html":
        return {"type": "html", "html": b[1]}
    raise ValueError(f"unknown block type: {kind!r}")


def sections_to_obj(sections):
    return [{"heading": h, "blocks": [block_to_obj(b) for b in blocks]}
            for h, blocks in sections]


def faqs_to_obj(faqs):
    return [{"question": q, "answer": a} for q, a in faqs]


def write_json(path, data):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
        f.write("\n")
    print("  wrote", os.path.relpath(path, HERE))


def main():
    # --- SITE ---
    write_json(os.path.join(OUT, "site.json"), dict(content.SITE))

    # --- CATEGORIES ---
    for i, c in enumerate(content.CATEGORIES):
        obj = {
            "order": i,
            "slug": c["slug"],
            "name": c["name"],
            "tagline": c["tagline"],
            "description": c["description"],
            "meta_title": c["meta_title"],
            "icon": c["icon"],
            "points": list(c["points"]),
            "sections": sections_to_obj(c["sections"]),
            "faqs": faqs_to_obj(c["faqs"]),
            "keep_learning": list(c["keep_learning"]),
        }
        write_json(os.path.join(OUT, "categories", c["slug"] + ".json"), obj)

    # --- GUIDES ---
    for i, g in enumerate(content.GUIDES):
        obj = {
            "order": i,
            "slug": g["slug"],
            "category": g["category"],
            "title": g["title"],
            "meta_title": g["meta_title"],
            "description": g["description"],
            "excerpt": g["excerpt"],
            "read_mins": g["read_mins"],
            "sections": sections_to_obj(g["sections"]),
            "faqs": faqs_to_obj(g["faqs"]),
            "key_takeaways": list(g["key_takeaways"]),
            "sources": [{"label": label, "url": url} for label, url in g["sources"]],
        }
        write_json(os.path.join(OUT, "guides", g["slug"] + ".json"), obj)

    # --- PAGES ---
    for i, (slug, p) in enumerate(content.PAGES.items()):
        obj = {
            "order": i,
            "slug": slug,
            "title": p["title"],
            "meta_title": p["meta_title"],
            "description": p["description"],
            "sections": sections_to_obj(p["sections"]),
        }
        write_json(os.path.join(OUT, "pages", slug + ".json"), obj)

    print(f"CONVERTED — site + {len(content.CATEGORIES)} categories + "
          f"{len(content.GUIDES)} guides + {len(content.PAGES)} pages")


if __name__ == "__main__":
    main()
