import { SEO_LOCALES, SEO_PAGES, localizedPageUrl } from "#/lib/seo";

const LAST_MODIFIED = new Date().toISOString().slice(0, 10);

function escapeXml(value: string) {
  return value
    .replaceAll("&", "&amp;")
    .replaceAll("<", "&lt;")
    .replaceAll('"', "&quot;");
}

export function buildSitemap() {
  const urls = SEO_PAGES.flatMap((page) =>
    SEO_LOCALES.map((locale) => {
      const alternates = SEO_LOCALES.map(
        (item) =>
          `\n      <xhtml:link rel="alternate" hreflang="${item === "pt" ? "pt-BR" : item}" href="${escapeXml(localizedPageUrl(page.path, item))}"/>`,
      ).join("");
      const defaultAlternate = `\n      <xhtml:link rel="alternate" hreflang="x-default" href="${escapeXml(localizedPageUrl(page.path, "pt"))}"/>`;

      return `\n  <url>\n    <loc>${escapeXml(localizedPageUrl(page.path, locale))}</loc>${alternates}${defaultAlternate}\n    <lastmod>${LAST_MODIFIED}</lastmod>\n    <changefreq>${page.changefreq}</changefreq>\n    <priority>${page.priority}</priority>\n  </url>`;
    }),
  ).join("");

  return `<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">${urls}\n</urlset>`;
}
