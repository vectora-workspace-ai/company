#!/usr/bin/env python3
"""Generate localized 4:5 Vectora campaign banners as editable SVG files."""

from __future__ import annotations

import base64
import html
import shutil
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CAMPAIGN = Path(__file__).resolve().parent
OUTPUT = CAMPAIGN / "banners"
ASSETS = CAMPAIGN / "assets"
SCREENSHOTS = CAMPAIGN / "screenshots"
WIDTH, HEIGHT = 1080, 1350
NAVY = "#0b1424"
NAVY_LIGHT = "#111e32"
SKY = "#7fc8ff"
WHITE = "#f3f6fa"
MUTED = "#b5c1d1"

POSTS = [
    {
        "id": "01-workspace",
        "kind": "art",
        "asset": "01-workspace.png",
        "titles": {
            "pt": ["Seu projeto.", "Seu workspace.", "Seu agente."],
            "en": ["Your project.", "Your workspace.", "Your agent."],
        },
        "descriptions": {
            "pt": "Código, arquivos, terminal, Git e ferramentas de IA no ambiente de desenvolvimento da Vectora.",
            "en": "Code, files, terminal, Git, and AI tools in Vectora’s development environment.",
        },
        "accent": "#7fc8ff",
        "asset_alt": {
            "pt": "Mesa de trabalho com caderno de projeto, livros e laptop",
            "en": "Work desk with project notebook, books, and laptop",
        },
    },
    {
        "id": "02-agent-task",
        "kind": "screenshot",
        "titles": {
            "pt": ["O agente em uma", "tarefa real"],
            "en": ["An agent at work", "on a real task"],
        },
        "descriptions": {
            "pt": "Ações, arquivos e resultados no mesmo workspace.",
            "en": "Actions, files, and results in the same workspace.",
        },
        "accent": "#8cb9e1",
    },
    {
        "id": "03-project-tools",
        "kind": "art",
        "asset": "03-project-tools.png",
        "titles": {
            "pt": ["Código, terminal,", "Git e contexto"],
            "en": ["Code, terminal,", "Git, and context"],
        },
        "descriptions": {
            "pt": "Acompanhe o projeto e trabalhe com o agente no mesmo workspace.",
            "en": "Follow your project and work with an agent in the same workspace.",
        },
        "accent": "#91b58d",
        "asset_alt": {
            "pt": "Pastas de projeto, teclado e rascunhos",
            "en": "Project folders, keyboard, and drafts",
        },
    },
    {
        "id": "04-project-context",
        "kind": "screenshot",
        "titles": {
            "pt": ["Pergunte sobre", "o código do projeto"],
            "en": ["Ask about your", "project’s code"],
        },
        "descriptions": {
            "pt": "Encontre contexto e confira as referências no repositório.",
            "en": "Find context and verify references in the repository.",
        },
        "accent": "#c8a5d7",
    },
    {
        "id": "05-providers",
        "kind": "art",
        "asset": "05-providers.png",
        "titles": {
            "pt": ["Escolha como", "conectar a IA"],
            "en": ["Choose how AI", "connects to your workflow"],
        },
        "descriptions": {
            "pt": "Configure providers locais ou remotos e veja os modelos disponíveis no seu ambiente.",
            "en": "Configure local or remote providers and see which models are available in your environment.",
        },
        "accent": "#d3b078",
        "asset_alt": {
            "pt": "Laptop fechado, caderno e cartões que representam conexões locais e remotas",
            "en": "Closed laptop, notebook, and tokens representing local and remote connections",
        },
    },
    {
        "id": "06-terminal-git",
        "kind": "screenshot",
        "titles": {"pt": ["Terminal + Git"], "en": ["Terminal + Git"]},
        "descriptions": {
            "pt": "Revise o diff. Rode os testes. Decida o que fica.",
            "en": "Review the diff. Run the tests. Decide what stays.",
        },
        "accent": "#e1ae79",
    },
    {
        "id": "07-open-source",
        "kind": "art",
        "asset": "07-open-source.png",
        "titles": {
            "pt": ["Código aberto.", "AGPL-3.0."],
            "en": ["Open source.", "AGPL-3.0."],
        },
        "descriptions": {
            "pt": "Consulte o código, estude a implementação e leia os termos da licença.",
            "en": "Read Vectora’s code, study its implementation, and review the license terms.",
        },
        "accent": "#8eb6d7",
        "asset_alt": {
            "pt": "Caderno aberto com fluxos e rascunhos de projeto",
            "en": "Open notebook with project flows and sketches",
        },
    },
    {
        "id": "08-browser",
        "kind": "screenshot",
        "titles": {
            "pt": ["Navegador no", "contexto da tarefa"],
            "en": ["Browser in the", "task context"],
        },
        "descriptions": {
            "pt": "Consulte referências ou confira um preview no workspace.",
            "en": "Check a reference or preview inside your workspace.",
        },
        "accent": "#8cb9e1",
    },
    {
        "id": "09-provider-settings",
        "kind": "screenshot",
        "titles": {
            "pt": ["Configure providers", "e modelos"],
            "en": ["Configure providers", "and models"],
        },
        "descriptions": {
            "pt": "Conexões locais ou remotas, conforme o seu fluxo.",
            "en": "Local or remote connections, configured for your workflow.",
        },
        "accent": "#d3b078",
    },
    {
        "id": "10-bring-project",
        "kind": "art",
        "asset": "10-share-project.png",
        "titles": {
            "pt": ["Traga seu projeto", "para a Vectora"],
            "en": ["Bring your project", "to Vectora"],
        },
        "descriptions": {
            "pt": "Explore o workspace, configure um provider e experimente ferramentas de desenvolvimento com IA.",
            "en": "Explore the workspace, configure a provider, and try AI development tools on your project.",
        },
        "accent": "#d98976",
        "asset_alt": {
            "pt": "Materiais de um projeto organizados para compartilhar",
            "en": "Project materials arranged for sharing",
        },
    },
]


def text_lines(
    lines: list[str],
    x: int,
    y: int,
    size: int,
    line_height: int,
    *,
    weight: int = 700,
    fill: str = WHITE,
) -> str:
    spans = "".join(
        f'<tspan x="{x}" dy="{0 if i == 0 else line_height}">{html.escape(line)}</tspan>'
        for i, line in enumerate(lines)
    )
    return f'<text x="{x}" y="{y}" font-family="Inter, Arial, sans-serif" font-size="{size}" font-weight="{weight}" fill="{fill}">{spans}</text>'


def wrap_description(text: str, limit: int = 39) -> list[str]:
    words = text.split()
    lines: list[str] = []
    current = ""
    for word in words:
        candidate = f"{current} {word}".strip()
        if len(candidate) > limit and current:
            lines.append(current)
            current = word
        else:
            current = candidate
    if current:
        lines.append(current)
    return lines


def logo_data_uri() -> str:
    logo = (ROOT / "public/vectora.svg").read_bytes()
    return "data:image/svg+xml;base64," + base64.b64encode(logo).decode("ascii")


def screenshot_slot(post_id: str, locale: str, accent: str) -> str:
    screenshot_name = f"{post_id}-{locale}.png"
    # The path is intentionally a handoff point: add a real, sanitized product
    # capture here later. The SVG does not fabricate an interface preview.
    x, y, w, h = 54, 690, 972, 575
    mask_id = f"capture-{post_id}-{locale}"
    shape = (
        f"M {x + 33} {y + 16} Q {x + 155} {y - 2} {x + 300} {y + 7} "
        f"L {x + w - 42} {y + 22} Q {x + w + 4} {y + 28} {x + w - 3} {y + 94} "
        f"L {x + w - 21} {y + h - 66} Q {x + w - 28} {y + h + 1} {x + w - 99} {y + h - 8} "
        f"L {x + 68} {y + h - 23} Q {x - 5} {y + h - 28} {x + 3} {y + h - 105} Z"
    )
    label = "CAPTURA REAL A INSERIR" if locale == "pt" else "INSERT REAL SCREENSHOT"
    return f'''<defs>
    <clipPath id="{mask_id}"><path d="{shape}"/></clipPath>
  </defs>
  <path d="{shape}" fill="#111e32"/>
  <g pointer-events="none" fill="{MUTED}" opacity=".64" text-anchor="middle">
    <text x="540" y="967" font-size="19" letter-spacing="2" font-weight="600">{label}</text>
    <text x="540" y="1003" font-size="15">{screenshot_name}</text>
  </g>
  <image href="../screenshots/{screenshot_name}" xlink:href="../screenshots/{screenshot_name}" data-capture-slot="../screenshots/{screenshot_name}" x="{x}" y="{y}" width="{w}" height="{h}" preserveAspectRatio="xMidYMid slice" clip-path="url(#{mask_id})"/>
  <path d="{shape}" fill="none" stroke="{accent}" stroke-opacity=".8" stroke-width="3"/>
  <path d="{shape}" fill="none" stroke="#f3f6fa" stroke-opacity=".12" stroke-width="1" transform="translate(0 9)"/>'''


def banner(post: dict, locale: str) -> str:
    title = post["titles"][locale]
    description = wrap_description(post["descriptions"][locale])
    accent = post["accent"]
    logo = logo_data_uri()
    title_size = 69 if max(map(len, title)) <= 23 else 62
    title_svg = text_lines(title, 72, 312, title_size, 82)
    desc_y = 312 + (len(title) - 1) * 82 + 98
    desc_svg = text_lines(description, 76, desc_y, 28, 42, weight=400, fill=MUTED)
    tag_y = desc_y + len(description) * 42 + 28
    kicker = (
        "UM WORKSPACE PARA PROJETOS REAIS"
        if locale == "pt"
        else "A WORKSPACE FOR REAL PROJECTS"
    )
    artwork = ""
    if post["kind"] == "art":
        art_y = min(max(tag_y + 42, 680), 780)
        art_h = 1282 - art_y
        asset_href = f"../assets/{post['asset']}"
        artwork = f'''<image href="{asset_href}" xlink:href="{asset_href}" x="55" y="{art_y}" width="970" height="{art_h}" preserveAspectRatio="xMidYMid meet" role="img" aria-label="{html.escape(post["asset_alt"][locale], quote=True)}"/>'''
    else:
        artwork = screenshot_slot(post["id"], locale, accent)
    title_text = html.escape(" ".join(title))
    description_text = html.escape(post["descriptions"][locale])
    return f'''<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="{WIDTH}" height="{HEIGHT}" viewBox="0 0 {WIDTH} {HEIGHT}" font-family="Inter, Arial, sans-serif" role="img" aria-labelledby="title desc" data-post="{post["id"]}" data-locale="{locale}">
  <title id="title">{title_text} — Vectora</title>
  <desc id="desc">{description_text}</desc>
  <defs>
    <linearGradient id="background" x1="0" y1="0" x2="1" y2="1"><stop stop-color="{NAVY}"/><stop offset="1" stop-color="#101a2b"/></linearGradient>
    <radialGradient id="soft-light"><stop stop-color="{accent}" stop-opacity=".12"/><stop offset="1" stop-color="{accent}" stop-opacity="0"/></radialGradient>
  </defs>
  <rect width="{WIDTH}" height="{HEIGHT}" fill="url(#background)"/>
  <ellipse cx="887" cy="824" rx="470" ry="430" fill="url(#soft-light)"/>
  <path d="M 0 1190 C 200 1150 270 1250 470 1216 S 812 1125 1080 1203 V1350 H0Z" fill="#101b2d" opacity=".62"/>
  <image href="{logo}" x="70" y="64" width="66" height="66"/>
  <text x="154" y="108" fill="{WHITE}" font-size="28" font-weight="700" letter-spacing="1.7">VECTORA</text>
  <rect x="72" y="169" width="48" height="4" rx="2" fill="{accent}"/>
  <text x="136" y="177" fill="{MUTED}" font-size="15" font-weight="600" letter-spacing="1.6">{kicker}</text>
  {title_svg}
  {desc_svg}
  <text x="76" y="{tag_y}" fill="{accent}" font-size="16" font-weight="600" letter-spacing="1.3">VECTORA.COMPANY</text>
  {artwork}
  <path d="M 72 1298 H1008" stroke="#7fc8ff" stroke-opacity=".18"/>
  <text x="72" y="1327" fill="#91a1b6" font-size="14" letter-spacing=".4">VECTORA.COMPANY</text>
  <circle cx="1004" cy="1321" r="4" fill="{accent}"/>
</svg>'''


def renderable_svg(svg: str) -> str:
    """Inline linked PNGs only for raster export; keep editable SVGs portable."""
    for folder, relative in ((ASSETS, "../assets"), (SCREENSHOTS, "../screenshots")):
        for image_path in folder.glob("*.png"):
            uri = "data:image/png;base64," + base64.b64encode(
                image_path.read_bytes()
            ).decode("ascii")
            linked_path = f"{relative}/{image_path.name}"
            svg = svg.replace(f'href="{linked_path}"', f'href="{uri}"')
            svg = svg.replace(f'xlink:href="{linked_path}"', f'xlink:href="{uri}"')
    return svg


def render_exports(svg: str, target: Path, renderer: str, ffmpeg: str) -> None:
    png_path = target.with_suffix(".png")
    webp_path = target.with_suffix(".webp")
    subprocess.run(
        [
            renderer,
            "--format=png",
            f"--width={WIDTH}",
            f"--height={HEIGHT}",
            f"--output={png_path}",
            "-",
        ],
        input=renderable_svg(svg),
        text=True,
        check=True,
    )
    subprocess.run(
        [
            ffmpeg,
            "-hide_banner",
            "-loglevel",
            "error",
            "-y",
            "-i",
            str(png_path),
            "-c:v",
            "libwebp",
            "-quality",
            "92",
            str(webp_path),
        ],
        check=True,
    )


def main() -> None:
    renderer = shutil.which("rsvg-convert")
    if renderer is None:
        raise RuntimeError("rsvg-convert is required to export PNG campaign banners")
    ffmpeg = shutil.which("ffmpeg")
    if ffmpeg is None:
        raise RuntimeError(
            "ffmpeg with libwebp is required to export WebP campaign banners"
        )
    OUTPUT.mkdir(parents=True, exist_ok=True)
    ASSETS.mkdir(parents=True, exist_ok=True)
    SCREENSHOTS.mkdir(parents=True, exist_ok=True)
    for post in POSTS:
        for locale in ("pt", "en"):
            target = OUTPUT / f"{post['id']}-{locale}.svg"
            svg = banner(post, locale)
            target.write_text(svg + "\n", encoding="utf-8")
            render_exports(svg, target, renderer, ffmpeg)
    count = len(POSTS) * 2
    print(f"Generated {count} SVG, PNG, and WebP banners in {OUTPUT}")


if __name__ == "__main__":
    main()
