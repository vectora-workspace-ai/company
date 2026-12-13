#!/usr/bin/env python3
"""Generate localized, route-specific social cards for vectora.company."""

from __future__ import annotations

import json
import re
import shutil
import subprocess
from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
MESSAGES = ROOT / "messages"
OUTPUT = ROOT / "public" / "social-cards"
ART = OUTPUT / "art"
BRAND_MARK = ROOT / "public" / "vectora.svg"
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


def _estimated_width(value: str, font_size: int, *, bold: bool = False) -> float:
    average = 0.72 if bold else 0.62
    width = 0.0
    for char in value:
        factor = 0.55 if char in " il.,'`:;!|" else 1.35 if char in "MW@%" else 1
        width += font_size * average * factor
    return width


def _lines(
    value: str,
    max_width: int,
    count: int,
    *,
    font_size: int,
    page: str,
    locale: str,
    field: str,
    bold: bool = False,
) -> list[str]:
    lines: list[str] = []
    current = ""
    for word in re.findall(r"\S+", value):
        candidate = f"{current} {word}".strip()
        if current and _estimated_width(candidate, font_size, bold=bold) > max_width:
            lines.append(current)
            current = word
        else:
            current = candidate
        if _estimated_width(current, font_size, bold=bold) > max_width:
            raise ValueError(
                f"SEO card {page} ({locale}): {field} has an unbreakable token "
                f"wider than {max_width}px: {word!r}"
            )
    if current:
        lines.append(current)
    if not lines:
        lines = [""]
    if len(lines) > count:
        raise ValueError(
            f"SEO card {page} ({locale}): {field} needs {len(lines)} lines; "
            f"the layout supports {count}; shorten the source copy or expand the layout"
        )
    return lines


def _page_art(page: str) -> str:
    if page not in PAGES:
        raise ValueError(f"Unknown SEO page: {page}")
    return (
        f'<image href="art/{page}.png" x="680" y="112" width="470" '
        'height="430" preserveAspectRatio="xMidYMid meet"/>'
    )


def card_svg(
    page: str,
    locale: str,
    title: str,
    description: str,
    accent: str,
) -> str:
    title_font_size = 36
    title_lines = _lines(
        title,
        580,
        3,
        font_size=title_font_size,
        page=page,
        locale=locale,
        field="title",
        bold=True,
    )
    description_lines = _lines(
        description,
        580,
        4,
        font_size=21,
        page=page,
        locale=locale,
        field="description",
    )
    title_text = "".join(
        f'<text x="68" y="{230 + index * 58}" class="title">{escape(line)}</text>'
        for index, line in enumerate(title_lines)
    )
    description_y = 245 + len(title_lines) * 48
    description_text = "".join(
        f'<text x="72" y="{description_y + index * 31}" class="description">{escape(line)}</text>'
        for index, line in enumerate(description_lines)
    )
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="630" viewBox="0 0 1200 630" role="img" aria-labelledby="title description">
  <defs>
    <linearGradient id="background" x1="0" y1="0" x2="1" y2="1"><stop stop-color="#080d18"/><stop offset="1" stop-color="#111b2c"/></linearGradient>
    <radialGradient id="glow"><stop stop-color="{accent}" stop-opacity=".25"/><stop offset="1" stop-color="{accent}" stop-opacity="0"/></radialGradient>
    <style>.title{{fill:#f8fafc;font:700 {title_font_size}px Arial,sans-serif}}.description{{fill:#aebbd0;font:400 21px Arial,sans-serif}}.brand{{fill:#f8fafc;font:700 22px Arial,sans-serif;letter-spacing:1px}}</style>
  </defs>
  <title id="title">{escape(title)} | Vectora</title><desc id="description">{escape(description)}</desc>
  <rect width="1200" height="630" fill="url(#background)"/><ellipse cx="850" cy="300" rx="400" ry="360" fill="url(#glow)"/>
  <image href="art/vectora-mark.png" x="64" y="46" width="54" height="54"/>
  <text x="132" y="81" class="brand">VECTORA</text>
  {title_text}{description_text}{_page_art(page)}
  <path d="M68 565h1064" stroke="#26364e"/><text x="72" y="600" fill="#8090a8" font-family="Arial,sans-serif" font-size="18">vectora.company</text>
</svg>"""


def generate() -> int:
    renderer = shutil.which("rsvg-convert")
    if renderer is None:
        raise RuntimeError("rsvg-convert is required to generate PNG social cards")
    missing_art = [page for page in PAGES if not (ART / f"{page}.png").is_file()]
    if missing_art:
        raise FileNotFoundError(f"Missing generated SEO art: {', '.join(missing_art)}")
    if not BRAND_MARK.is_file():
        raise FileNotFoundError(f"Official Vectora mark not found: {BRAND_MARK}")

    OUTPUT.mkdir(parents=True, exist_ok=True)
    ART.mkdir(parents=True, exist_ok=True)
    subprocess.run(  # noqa: S603
        [
            renderer,
            "-w",
            "600",
            "-h",
            "600",
            "-o",
            str(ART / "vectora-mark.png"),
            str(BRAND_MARK),
        ],
        check=True,
        cwd=ROOT,
    )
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
