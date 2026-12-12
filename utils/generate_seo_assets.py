#!/usr/bin/env python3
"""Generate localized, route-specific social cards for vectora.company."""

from __future__ import annotations

import json
import shutil
import subprocess
import textwrap
from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
MESSAGES = ROOT / "messages"
OUTPUT = ROOT / "public" / "social-cards"
LOCALES = ("pt", "en", "es", "fr", "it", "de", "ru")
PAGES = {
    "home": ("page_home_title", "page_home_desc", "#45adff"),
    "features": ("page_features_title", "page_features_desc", "#a78bfa"),
    "downloads": ("page_downloads_title", "page_downloads_desc", "#34d399"),
    "faq": ("page_faq_title", "page_faq_desc", "#fbbf24"),
    "support": ("page_support_title", "page_support_desc", "#fb7185"),
    "roadmap": ("page_roadmap_title", "page_roadmap_desc", "#38bdf8"),
    "privacy": ("page_privacy_title", "page_privacy_desc", "#2dd4bf"),
    "terms": ("page_terms_title", "page_terms_desc", "#f97316"),
}


def _lines(value: str, width: int, count: int) -> list[str]:
    return textwrap.wrap(value, width=width, break_long_words=True)[:count] or [""]


def _page_art(page: str, accent: str) -> str:
    art = {
        "home": '<path d="M690 255h70l35 35-35 35h-70m210 0h-70l-35-35 35-35h70"/><circle cx="835" cy="290" r="95"/>',
        "features": '<circle cx="835" cy="290" r="34"/><circle cx="710" cy="205" r="20"/><circle cx="960" cy="205" r="20"/><circle cx="710" cy="375" r="20"/><circle cx="960" cy="375" r="20"/><path d="m738 224 70 48m54 0 70-48m-194 132 70-48m54 0 70 48"/>',
        "downloads": '<path d="M835 185v170m-65-65 65 65 65-65M715 365v55h240v-55"/><circle cx="835" cy="290" r="150"/>',
        "faq": '<path d="M765 235a72 72 0 1 1 110 61c-25 16-40 32-40 59m0 44v4"/><circle cx="835" cy="290" r="150"/>',
        "support": '<path d="M715 305v-35a120 120 0 0 1 240 0v35m-240 0h35v90h-35zm205 0h35v90h-35zm-170 90c20 40 55 60 105 60h35"/><circle cx="835" cy="290" r="150"/>',
        "roadmap": '<path d="M710 380c65-5 52-160 125-160s52 115 125 115"/><circle cx="710" cy="380" r="20"/><circle cx="835" cy="220" r="20"/><circle cx="960" cy="335" r="20"/>',
        "privacy": '<path d="m835 165 115 45v90c0 75-45 130-115 175-70-45-115-100-115-175v-90zm-55 135 38 38 75-82"/>',
        "terms": '<path d="M760 165h115l65 65v215H760zm115 0v70h65m-140 45h100m-100 45h100m-100 45h75"/>',
    }
    return f'<g transform="translate(95 0)" fill="none" stroke="{accent}" stroke-width="9" stroke-linecap="round" stroke-linejoin="round" opacity=".9">{art[page]}</g>'


def card_svg(page: str, locale: str, title: str, description: str, accent: str) -> str:
    title_lines = _lines(title, 27, 3)
    description_lines = _lines(description, 57, 3)
    title_font_size = 40 if len(title_lines) == 3 else 46
    title_text = "".join(
        f'<text x="68" y="{230 + index * 58}" class="title">{escape(line)}</text>'
        for index, line in enumerate(title_lines)
    )
    description_y = max(435, 245 + len(title_lines) * 58)
    description_text = "".join(
        f'<text x="72" y="{description_y + index * 31}" class="description">{escape(line)}</text>'
        for index, line in enumerate(description_lines)
    )
    language_label = {
        "pt": "PORTUGUÊS",
        "en": "ENGLISH",
        "es": "ESPAÑOL",
        "fr": "FRANÇAIS",
        "it": "ITALIANO",
        "de": "DEUTSCH",
        "ru": "РУССКИЙ",
    }[locale]
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="630" viewBox="0 0 1200 630" role="img" aria-labelledby="title description">
  <defs>
    <linearGradient id="background" x1="0" y1="0" x2="1" y2="1"><stop stop-color="#080d18"/><stop offset="1" stop-color="#111b2c"/></linearGradient>
    <radialGradient id="glow"><stop stop-color="{accent}" stop-opacity=".25"/><stop offset="1" stop-color="{accent}" stop-opacity="0"/></radialGradient>
    <style>.title{{fill:#f8fafc;font:700 {title_font_size}px Arial,sans-serif}}.description{{fill:#aebbd0;font:400 21px Arial,sans-serif}}.brand{{fill:#f8fafc;font:700 22px Arial,sans-serif;letter-spacing:1px}}.locale{{fill:{accent};font:700 15px Arial,sans-serif;letter-spacing:2px}}</style>
  </defs>
  <title id="title">{escape(title)} | Vectora</title><desc id="description">{escape(description)}</desc>
  <rect width="1200" height="630" fill="url(#background)"/><ellipse cx="850" cy="300" rx="400" ry="360" fill="url(#glow)"/>
  <circle cx="91" cy="73" r="26" fill="{accent}"/><path d="M78 73c9-8 19-10 27-8-4 5-9 8-16 9 7 1 12 4 16 9-10 2-19-2-27-10zm4-3c3-3 7-5 12-6m-11 15c4 3 8 5 13 5" fill="none" stroke="#08111f" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/>
  <text x="132" y="81" class="brand">VECTORA</text><text x="1134" y="79" text-anchor="end" class="locale">{language_label}</text>
  {title_text}{description_text}{_page_art(page, accent)}
  <path d="M68 565h1064" stroke="#26364e"/><text x="72" y="600" fill="#8090a8" font-family="Arial,sans-serif" font-size="18">vectora.company</text>
  <text x="1128" y="600" text-anchor="end" fill="#8090a8" font-family="Arial,sans-serif" font-size="16">{page.upper()}</text>
</svg>"""


def generate() -> int:
    renderer = shutil.which("rsvg-convert")
    if renderer is None:
        raise RuntimeError("rsvg-convert is required to generate PNG social cards")

    OUTPUT.mkdir(parents=True, exist_ok=True)
    count = 0
    for locale in LOCALES:
        messages = json.loads((MESSAGES / f"{locale}.json").read_text(encoding="utf-8"))
        for page, (title_key, description_key, accent) in PAGES.items():
            title = messages[title_key]
            description = messages[description_key]
            stem = f"{page}-{locale}"
            svg_path = OUTPUT / f"{stem}.svg"
            png_path = OUTPUT / f"{stem}.png"
            svg_path.write_text(
                card_svg(page, locale, title, description, accent) + "\n",
                encoding="utf-8",
            )
            # The executable is resolved from PATH and all renderer flags are fixed.
            subprocess.run(  # noqa: S603
                [
                    renderer,
                    "-w",
                    "1200",
                    "-h",
                    "630",
                    "-o",
                    str(png_path),
                    str(svg_path),
                ],
                check=True,
                cwd=ROOT,
            )
            count += 1
    return count


if __name__ == "__main__":
    print(f"Generated {generate()} localized page cards in {OUTPUT.relative_to(ROOT)}")
