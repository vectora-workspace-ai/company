import importlib.util
import json
import re
from html import unescape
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
    assert '<text x="1128"' not in svg
    assert 'href="art/vectora-mark.png"' in svg
    assert 'href="art/faq.png"' in svg
    assert '<circle cx="91"' not in svg
    assert 'class="locale"' not in svg
    assert "PORTUGUÊS" not in svg


def test_generator_requires_one_generated_illustration_per_page() -> None:
    for page in SEO_ASSETS.PAGES:
        assert f'href="art/{page}.png"' in SEO_ASSETS._page_art(page)


def test_generated_page_art_and_official_brand_source_are_shipped() -> None:
    assert SEO_ASSETS.BRAND_MARK.is_file()
    for page in SEO_ASSETS.PAGES:
        assert (SEO_ASSETS.ART / f"{page}.png").is_file()


def test_every_public_page_has_all_locales_and_translated_copy() -> None:
    for locale in SEO_ASSETS.LOCALES:
        messages = json.loads(
            (SEO_ASSETS.MESSAGES / f"{locale}.json").read_text(encoding="utf-8")
        )
        for title_key, description_key, _accent in SEO_ASSETS.PAGES.values():
            assert messages[title_key].strip()
            assert messages[description_key].strip()
        assert len(messages["page_home_desc"]) <= 155
        for key in ("page_downloads_desc", "page_faq_desc"):
            assert 120 <= len(messages[key]) <= 155

        for page, (title_key, description_key, accent) in SEO_ASSETS.PAGES.items():
            svg = SEO_ASSETS.card_svg(
                page,
                locale,
                messages[title_key],
                messages[description_key],
                accent,
            )
            rendered_text = " ".join(
                unescape(" ".join(re.findall(r"<text[^>]*>(.*?)</text>", svg)))
                .replace("&amp;", "&")
                .split()
            )
            assert " ".join(messages[title_key].split()) in rendered_text
            assert " ".join(messages[description_key].split()) in rendered_text


def test_text_that_exceeds_layout_fails_with_page_locale_and_field() -> None:
    try:
        SEO_ASSETS.card_svg("home", "pt", "x " * 100, "description", "#45adff")
    except ValueError as error:
        assert "home (pt)" in str(error)
        assert "title" in str(error)
    else:
        raise AssertionError("overflowing title should fail instead of being cut")
