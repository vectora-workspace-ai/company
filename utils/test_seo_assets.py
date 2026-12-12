import importlib.util
import json
from pathlib import Path

MODULE_PATH = Path(__file__).with_name("generate_seo_assets.py")
SPEC = importlib.util.spec_from_file_location("generate_seo_assets", MODULE_PATH)
assert SPEC is not None and SPEC.loader is not None
SEO_ASSETS = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(SEO_ASSETS)


def test_card_svg_contains_page_and_localized_metadata() -> None:
    svg = SEO_ASSETS.card_svg(
        "faq", "pt", "Dúvidas & respostas", "Ajuda para o Vectora.", "#fbbf24"
    )

    assert 'width="1200" height="630"' in svg
    assert "Dúvidas &amp; respostas" in svg
    assert "Ajuda para o Vectora." in svg
    assert "FAQ" in svg


def test_every_public_page_has_all_locales_and_translated_copy() -> None:
    for locale in SEO_ASSETS.LOCALES:
        messages = json.loads(
            (SEO_ASSETS.MESSAGES / f"{locale}.json").read_text(encoding="utf-8")
        )
        for title_key, description_key, _accent in SEO_ASSETS.PAGES.values():
            assert messages[title_key].strip()
            assert messages[description_key].strip()
