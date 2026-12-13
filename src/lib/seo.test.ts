import { describe, expect, it } from "vitest";
import { existsSync } from "node:fs";
import { resolve } from "node:path";
import {
  createSeoHead,
  localizedPageSeo,
  localizedPageUrl,
  SEO_LOCALES,
  SEO_PAGES,
} from "#/lib/seo";
import { buildSitemap } from "#/lib/sitemap";

describe("localized SEO metadata", () => {
  it("maps each locale to its public route prefix", () => {
    expect(localizedPageUrl("/features", "pt")).toBe(
      "https://vectora.company/features",
    );
    expect(localizedPageUrl("/features", "fr")).toBe(
      "https://vectora.company/fr/features",
    );
    expect(localizedPageUrl("/", "ru")).toBe("https://vectora.company/ru");
  });

  it("uses a page and locale specific banner with complete social metadata", () => {
    for (const locale of SEO_LOCALES) {
      const seo = localizedPageSeo("features", locale);
      const head = createSeoHead(seo);
      const meta = head.meta as {
        name?: string;
        property?: string;
        content?: string;
      }[];
      const links = head.links as {
        rel?: string;
        hrefLang?: string;
        href?: string;
      }[];

      expect(meta.find((item) => item.name === "description")?.content).toBe(
        seo.description,
      );
      expect(meta.find((item) => item.property === "og:image")?.content).toBe(
        `https://vectora.company/social-cards/features-${locale}.png`,
      );
      expect(meta.find((item) => item.name === "twitter:card")?.content).toBe(
        "summary_large_image",
      );
      const structuredData = JSON.parse(
        String(
          (head.scripts as { children?: string }[]).find((item) =>
            item.children?.includes('"@type":"Organization"'),
          )?.children,
        ),
      ) as { "@graph": { "@type": string; logo?: string }[] };
      expect(
        structuredData["@graph"].find(
          (item) => item["@type"] === "Organization",
        )?.logo,
      ).toBe("https://vectora.company/vectora.svg");
      expect(links).toContainEqual({
        rel: "canonical",
        href: localizedPageUrl("/features", locale),
      });
      expect(links).toHaveLength(SEO_LOCALES.length + 2);
    }
  });

  it("ships every localized social card referenced by public routes", () => {
    for (const page of SEO_PAGES) {
      for (const locale of SEO_LOCALES) {
        const asset = resolve(
          process.cwd(),
          `public/social-cards/${page.id}-${locale}.png`,
        );
        expect(existsSync(asset)).toBe(true);
      }
    }
  });

  it("builds a sitemap for every public route and locale with reciprocal alternates", () => {
    const sitemap = buildSitemap();
    const urlCount = (sitemap.match(/<url>/g) ?? []).length;

    expect(urlCount).toBe(SEO_PAGES.length * SEO_LOCALES.length);
    expect(sitemap).toContain("https://vectora.company/features");
    expect(sitemap).toContain("https://vectora.company/en/downloads");
    expect(sitemap).toContain('hreflang="pt-BR"');
    expect(sitemap).toContain('hreflang="x-default"');
    expect(
      sitemap.match(/<lastmod>\d{4}-\d{2}-\d{2}<\/lastmod>/g),
    ).toHaveLength(urlCount);
  });
});
