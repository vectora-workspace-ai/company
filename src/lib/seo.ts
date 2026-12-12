import { m } from "#/paraglide/messages";

export const SITE_ORIGIN = "https://vectora.company";
export const SEO_LOCALES = ["pt", "en", "es", "fr", "it", "de", "ru"] as const;
export type SeoLocale = (typeof SEO_LOCALES)[number];

export const SEO_PAGES = [
  { id: "home", path: "/", priority: "1.0", changefreq: "weekly" },
  { id: "features", path: "/features", priority: "0.9", changefreq: "monthly" },
  {
    id: "downloads",
    path: "/downloads",
    priority: "0.8",
    changefreq: "weekly",
  },
  { id: "faq", path: "/faq", priority: "0.7", changefreq: "monthly" },
  { id: "support", path: "/support", priority: "0.6", changefreq: "monthly" },
  { id: "roadmap", path: "/roadmap", priority: "0.5", changefreq: "monthly" },
  { id: "privacy", path: "/privacy", priority: "0.3", changefreq: "yearly" },
  { id: "terms", path: "/terms", priority: "0.3", changefreq: "yearly" },
] as const;

type SeoPage = (typeof SEO_PAGES)[number]["id"];

const OPEN_GRAPH_LOCALE: Record<SeoLocale, string> = {
  pt: "pt_BR",
  en: "en_US",
  es: "es_ES",
  fr: "fr_FR",
  it: "it_IT",
  de: "de_DE",
  ru: "ru_RU",
};

const HREFLANG: Record<SeoLocale, string> = {
  pt: "pt-BR",
  en: "en",
  es: "es",
  fr: "fr",
  it: "it",
  de: "de",
  ru: "ru",
};

export function localizedPageUrl(path: string, locale: SeoLocale): string {
  const localizedPath =
    locale === "pt" ? path : `/${locale}${path === "/" ? "" : path}`;
  return new URL(localizedPath || "/", SITE_ORIGIN).toString();
}

export function createSeoHead({
  page,
  locale,
  title,
  description,
  additionalStructuredData = [],
}: {
  page: SeoPage;
  locale: SeoLocale;
  title: string;
  description: string;
  additionalStructuredData?: Record<string, unknown>[];
}) {
  const route = SEO_PAGES.find((item) => item.id === page);
  if (!route) throw new Error(`SEO page is not registered: ${page}`);

  const canonicalUrl = localizedPageUrl(route.path, locale);
  const imagePath = `/social-cards/${page}-${locale}.png`;
  const imageUrl = new URL(imagePath, SITE_ORIGIN).toString();
  const imageAlt = `${title} — ${m.site_title()}`;
  const alternates = SEO_LOCALES.filter((item) => item !== locale).map(
    (item) => OPEN_GRAPH_LOCALE[item],
  );

  const graph: Record<string, unknown>[] = [
    {
      "@type": "Organization",
      "@id": `${SITE_ORIGIN}/#organization`,
      name: "Vectora Ltda.",
      url: SITE_ORIGIN,
      logo: new URL("/Assistant-Icon.png", SITE_ORIGIN).toString(),
    },
    {
      "@type": "WebSite",
      "@id": `${SITE_ORIGIN}/#website`,
      url: SITE_ORIGIN,
      name: m.site_title(),
      inLanguage: SEO_LOCALES.map((item) => HREFLANG[item]),
      publisher: { "@id": `${SITE_ORIGIN}/#organization` },
    },
    {
      "@type": "WebPage",
      "@id": `${canonicalUrl}#webpage`,
      url: canonicalUrl,
      name: title,
      description,
      inLanguage: HREFLANG[locale],
      isPartOf: { "@id": `${SITE_ORIGIN}/#website` },
      primaryImageOfPage: {
        "@type": "ImageObject",
        url: imageUrl,
        width: 1200,
        height: 630,
      },
    },
  ];

  if (route.path !== "/") {
    graph.push({
      "@type": "BreadcrumbList",
      itemListElement: [
        {
          "@type": "ListItem",
          position: 1,
          name: m.site_title(),
          item: localizedPageUrl("/", locale),
        },
        {
          "@type": "ListItem",
          position: 2,
          name: title,
          item: canonicalUrl,
        },
      ],
    });
  }

  graph.push(...additionalStructuredData);

  return {
    meta: [
      { title },
      { name: "description", content: description },
      { name: "robots", content: "index, follow, max-image-preview:large" },
      { property: "og:type", content: "website" },
      { property: "og:site_name", content: m.site_title() },
      { property: "og:title", content: title },
      { property: "og:description", content: description },
      { property: "og:url", content: canonicalUrl },
      { property: "og:image", content: imageUrl },
      { property: "og:image:secure_url", content: imageUrl },
      { property: "og:image:type", content: "image/png" },
      { property: "og:image:width", content: "1200" },
      { property: "og:image:height", content: "630" },
      { property: "og:image:alt", content: imageAlt },
      { property: "og:locale", content: OPEN_GRAPH_LOCALE[locale] },
      ...alternates.map((value) => ({
        property: "og:locale:alternate",
        content: value,
        key: `og-locale-alternate-${value}`,
      })),
      { name: "twitter:card", content: "summary_large_image" },
      { name: "twitter:title", content: title },
      { name: "twitter:description", content: description },
      { name: "twitter:image", content: imageUrl },
      { name: "twitter:image:alt", content: imageAlt },
    ],
    links: [
      { rel: "canonical", href: canonicalUrl },
      ...SEO_LOCALES.map((item) => ({
        rel: "alternate",
        hrefLang: HREFLANG[item],
        href: localizedPageUrl(route.path, item),
      })),
      {
        rel: "alternate",
        hrefLang: "x-default",
        href: localizedPageUrl(route.path, "pt"),
      },
    ],
    scripts: [
      {
        type: "application/ld+json",
        children: JSON.stringify({
          "@context": "https://schema.org",
          "@graph": graph,
        }),
      },
    ],
  };
}

export function localizedPageSeo(page: SeoPage, locale: SeoLocale) {
  const messageKeys = {
    home: [m.page_home_title, m.page_home_desc],
    features: [m.page_features_title, m.page_features_desc],
    downloads: [m.page_downloads_title, m.page_downloads_desc],
    faq: [m.page_faq_title, m.page_faq_desc],
    support: [m.page_support_title, m.page_support_desc],
    roadmap: [m.page_roadmap_title, m.page_roadmap_desc],
    privacy: [m.page_privacy_title, m.page_privacy_desc],
    terms: [m.page_terms_title, m.page_terms_desc],
  } satisfies Record<SeoPage, [() => string, () => string]>;

  const [title, description] = messageKeys[page];
  return { page, locale, title: title(), description: description() };
}
