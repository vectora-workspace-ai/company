#!/usr/bin/env python3
"""Gera os banners localizados da campanha do Vectora em SVG 4:5."""

from __future__ import annotations

from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parent
OUTPUT = ROOT / "banners"
ASSETS = ROOT / "assets"
WIDTH = 1080
HEIGHT = 1350

ART_POSTS = {
    1: {
        "asset": "workspace-abstract.png",
        "titles": {
            "pt": ["Seu projeto.", "Seu workspace.", "Seu agente."],
            "en": ["Your project.", "Your workspace.", "Your agent."],
        },
        "descriptions": {
            "pt": "Código, arquivos, terminal, Git e ferramentas de IA no ambiente de desenvolvimento da Vectora.",
            "en": "Code, files, terminal, Git, and AI tools in Vectora’s development environment.",
        },
        "topic": {"pt": "WORKSPACE DE DESENVOLVIMENTO", "en": "DEVELOPMENT WORKSPACE"},
    },
    3: {
        "asset": "project-context.png",
        "titles": {
            "pt": ["Código, terminal,", "Git e contexto"],
            "en": ["Code, terminal,", "Git, and context"],
        },
        "descriptions": {
            "pt": "Acompanhe o projeto e trabalhe com o agente no mesmo workspace.",
            "en": "Follow your project and work with an agent in the same workspace.",
        },
        "topic": {"pt": "FERRAMENTAS NO MESMO FLUXO", "en": "TOOLS IN ONE WORKFLOW"},
    },
    5: {
        "asset": "provider-routing.png",
        "titles": {
            "pt": ["Escolha como", "conectar a IA"],
            "en": ["Choose how", "AI connects"],
        },
        "descriptions": {
            "pt": "Configure providers locais ou remotos e veja os modelos disponíveis no seu ambiente.",
            "en": "Configure local or remote providers and see which models are available in your environment.",
        },
        "topic": {"pt": "PROVIDERS E MODELOS", "en": "PROVIDERS AND MODELS"},
    },
    7: {
        "asset": "open-source-book.png",
        "titles": {
            "pt": ["Código aberto.", "AGPL-3.0."],
            "en": ["Open source.", "AGPL-3.0."],
        },
        "descriptions": {
            "pt": "Consulte o código, estude a implementação e leia os termos da licença.",
            "en": "Read Vectora’s code, study its implementation, and review the license terms.",
        },
        "topic": {"pt": "SOFTWARE LIVRE", "en": "OPEN SOURCE SOFTWARE"},
    },
    10: {
        "asset": "get-started.png",
        "titles": {
            "pt": ["Traga seu projeto", "para a Vectora"],
            "en": ["Bring your project", "to Vectora"],
        },
        "descriptions": {
            "pt": "Explore o workspace, configure um provider e experimente ferramentas de desenvolvimento com IA.",
            "en": "Explore the workspace, configure a provider, and try AI development tools on your project.",
        },
        "topic": {"pt": "COMECE PELO SEU PROJETO", "en": "START WITH YOUR PROJECT"},
    },
}

SCREEN_POSTS = {
    2: {
        "titles": {
            "pt": ["O agente em", "uma tarefa real"],
            "en": ["An agent at work", "on a real task"],
        },
        "descriptions": {
            "pt": "Ações, arquivos e resultados no mesmo workspace.",
            "en": "Actions, files, and results in the same workspace.",
        },
        "topic": {"pt": "DO PEDIDO AO DIFF", "en": "FROM REQUEST TO DIFF"},
    },
    4: {
        "titles": {
            "pt": ["Pergunte sobre", "o código do projeto"],
            "en": ["Ask about your", "project’s code"],
        },
        "descriptions": {
            "pt": "Encontre contexto e confira as referências no repositório.",
            "en": "Find context and verify references in the repository.",
        },
        "topic": {"pt": "CONTEXTO DO PROJETO", "en": "PROJECT CONTEXT"},
    },
    6: {
        "titles": {"pt": ["Terminal + Git"], "en": ["Terminal + Git"]},
        "descriptions": {
            "pt": "Revise o diff. Rode os testes. Decida o que fica.",
            "en": "Review the diff. Run the tests. Decide what stays.",
        },
        "topic": {"pt": "ALTERAÇÕES REVISÁVEIS", "en": "REVIEWABLE CHANGES"},
    },
    8: {
        "titles": {
            "pt": ["Navegador no", "contexto da tarefa"],
            "en": ["Browser in the", "task context"],
        },
        "descriptions": {
            "pt": "Consulte referências ou confira um preview no workspace.",
            "en": "Check a reference or preview inside your workspace.",
        },
        "topic": {"pt": "PESQUISE E CONSTRUA", "en": "RESEARCH AND BUILD"},
    },
    9: {
        "titles": {
            "pt": ["Configure", "providers e modelos"],
            "en": ["Configure", "providers and models"],
        },
        "descriptions": {
            "pt": "Conexões locais ou remotas, conforme o seu fluxo.",
            "en": "Local or remote connections, configured for your workflow.",
        },
        "topic": {"pt": "PROVIDER ROUTING", "en": "PROVIDER ROUTING"},
    },
}


def text_lines(
    lines: list[str], x: int, y: int, size: int, leading: int, *, weight: int = 650
) -> str:
    spans = "".join(
        f'<tspan x="{x}" dy="{0 if index == 0 else leading}">{escape(line)}</tspan>'
        for index, line in enumerate(lines)
    )
    return f'<text x="{x}" y="{y}" fill="#F4F8FF" font-family="Inter,Manrope,Arial,sans-serif" font-size="{size}" font-weight="{weight}" letter-spacing="-2">{spans}</text>'


def wrap_description(value: str, limit: int = 39) -> list[str]:
    words = value.split()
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
    if len(lines) > 4:
        raise ValueError(f"Descrição não cabe em quatro linhas ({len(lines)}): {value}")
    return lines


def logo_and_header(locale: str, topic: str) -> str:
    return f"""<g aria-label="Vectora">
  <image href="../../../frontend/public/vectora.svg" x="76" y="58" width="54" height="54"/>
  <text x="145" y="96" fill="#F4F8FF" font-family="Inter,Arial,sans-serif" font-size="25" font-weight="700" letter-spacing="1">VECTORA</text>
</g>
<text x="78" y="155" fill="#7FC8FF" font-family="Inter,Arial,sans-serif" font-size="16" font-weight="700" letter-spacing="2.4">{escape(topic[locale])}</text>
<rect x="78" y="177" width="80" height="4" rx="2" fill="#7FC8FF"/>"""


def common_svg(title: str, locale: str, topic: str, inner: str) -> str:
    return f'''<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="{WIDTH}" height="{HEIGHT}" viewBox="0 0 {WIDTH} {HEIGHT}" role="img" aria-label="{escape(title)}">
<defs>
  <linearGradient id="background" x1="0" y1="0" x2="1" y2="1"><stop stop-color="#0A1020"/><stop offset="0.58" stop-color="#101D34"/><stop offset="1" stop-color="#0A1222"/></linearGradient>
  <radialGradient id="halo"><stop stop-color="#1679A8" stop-opacity=".48"/><stop offset="1" stop-color="#0A1020" stop-opacity="0"/></radialGradient>
  <linearGradient id="edge" x1="0" y1="0" x2="1" y2="1"><stop stop-color="#7FC8FF" stop-opacity=".9"/><stop offset="1" stop-color="#33D6D0" stop-opacity=".5"/></linearGradient>
  <filter id="shadow" x="-40%" y="-40%" width="180%" height="180%"><feGaussianBlur stdDeviation="28"/></filter>
  {inner.split("<defs-extra>")[1].split("</defs-extra>")[0] if "<defs-extra>" in inner else ""}
</defs>
<rect width="1080" height="1350" fill="url(#background)"/>
<ellipse cx="840" cy="790" rx="500" ry="470" fill="url(#halo)"/>
<circle cx="1000" cy="270" r="210" fill="#7FC8FF" opacity=".035"/>
<path d="M0 1170 C220 1080 350 1280 565 1200 S920 1050 1080 1130 V1350 H0Z" fill="#0B1527" opacity=".7"/>
{logo_and_header(locale, topic)}
{inner.replace("<defs-extra>" + inner.split("<defs-extra>")[1].split("</defs-extra>")[0] + "</defs-extra>", "") if "<defs-extra>" in inner else inner}
<path d="M78 1272 H1002" stroke="#25344A" stroke-width="2"/>
<text x="78" y="1312" fill="#9CB0CA" font-family="Inter,Arial,sans-serif" font-size="19" font-weight="500">vectora.company</text>
<text x="1002" y="1312" fill="#526782" font-family="Inter,Arial,sans-serif" font-size="14" font-weight="600" text-anchor="end" letter-spacing="2">{locale.upper()}</text>
</svg>'''.replace(
        f'<text x="1002" y="1312" fill="#526782" font-family="Inter,Arial,sans-serif" font-size="14" font-weight="600" text-anchor="end" letter-spacing="2">{locale.upper()}</text>',
        "",
    )


def art_svg(post_number: int, post: dict, locale: str) -> str:
    title_lines = post["titles"][locale]
    title = "\n".join(title_lines)
    title_size = 76 if post_number == 1 else 82
    leading = 88
    title_svg = text_lines(title_lines, 78, 285, title_size, leading)
    description_y = 300 + len(title_lines) * leading + 20
    description_svg = text_lines(
        wrap_description(post["descriptions"][locale]),
        82,
        description_y,
        26,
        39,
        weight=430,
    ).replace('letter-spacing="-2"', 'letter-spacing="0"')
    image_y = max(
        620,
        description_y + len(wrap_description(post["descriptions"][locale])) * 39 + 32,
    )
    image_h = 680
    image_w = 680
    content = f'''<g>
  {title_svg}
  <text x="82" y="{description_y}" opacity="0">.</text>
  {description_svg}
  <circle cx="730" cy="930" r="350" fill="url(#halo)" opacity=".9"/>
  <image href="../assets/{escape(post["asset"])}" x="330" y="{image_y}" width="{image_w}" height="{image_h}" preserveAspectRatio="xMidYMid meet"/>
</g>'''
    return common_svg(title, locale, post["topic"], content)


def screenshot_svg(post_number: int, post: dict, locale: str) -> str:
    title_lines = post["titles"][locale]
    title = "\n".join(title_lines)
    title_svg = text_lines(title_lines, 78, 292, 78, 88)
    description = wrap_description(post["descriptions"][locale], limit=42)
    description_y = 310 + len(title_lines) * 88
    description_svg = text_lines(
        description, 82, description_y, 25, 37, weight=430
    ).replace('letter-spacing="-2"', 'letter-spacing="0"')
    # A forma assimétrica faz parte da composição: a captura será cortada por ela,
    # em vez de aparecer como um screenshot retangular solto.
    capture_path = "M177 560 C245 510 340 520 420 545 L946 525 Q1000 525 1002 590 L985 1030 Q980 1090 918 1096 L254 1150 Q183 1154 164 1093 L140 655 Q136 590 177 560Z"
    capture = f'''<defs-extra><clipPath id="capture-mask"><path d="{capture_path}"/></clipPath></defs-extra>
<path d="{capture_path}" fill="#111D30" stroke="url(#edge)" stroke-width="5"/>
<g clip-path="url(#capture-mask)" data-capture-slot="screenshots/post-{post_number:02d}-{locale}.png">
  <rect x="130" y="500" width="900" height="680" fill="#14243A"/>
  <path d="M160 645 L1000 590 M150 1110 L1000 1040" stroke="#7FC8FF" stroke-opacity=".12" stroke-width="2"/>
  <text x="570" y="815" text-anchor="middle" fill="#9FB2CC" font-family="Inter,Arial,sans-serif" font-size="22" letter-spacing="2">CAPTURE CROP</text>
  <text x="570" y="854" text-anchor="middle" fill="#667D9A" font-family="Inter,Arial,sans-serif" font-size="17">REPLACE THIS LAYER WITH THE REAL SCREENSHOT</text>
</g>
<path d="{capture_path}" fill="none" stroke="#B7E3FF" stroke-opacity=".42" stroke-width="2"/>
<circle cx="186" cy="604" r="5" fill="#7FC8FF"/><circle cx="205" cy="604" r="5" fill="#4A6E91"/><circle cx="224" cy="604" r="5" fill="#4A6E91"/>'''
    content = f"""{title_svg}
{description_svg}
{capture}"""
    return common_svg(title, locale, post["topic"], content)


def main() -> None:
    OUTPUT.mkdir(parents=True, exist_ok=True)
    for number, post in ART_POSTS.items():
        for locale in ("pt", "en"):
            (OUTPUT / f"post-{number:02d}-{locale}.svg").write_text(
                art_svg(number, post, locale), encoding="utf-8"
            )
    for number, post in SCREEN_POSTS.items():
        for locale in ("pt", "en"):
            (OUTPUT / f"post-{number:02d}-{locale}.svg").write_text(
                screenshot_svg(number, post, locale), encoding="utf-8"
            )
    print(f"Generated {len(ART_POSTS | SCREEN_POSTS) * 2} SVG banners in {OUTPUT}")


if __name__ == "__main__":
    main()
