import { createFileRoute } from "@tanstack/react-router";
import { buildSitemap } from "#/lib/sitemap";

export const Route = createFileRoute("/sitemap.xml")({
  // Served as a plain text/xml response via a loader
  loader: () => {
    return new Response(buildSitemap(), {
      headers: {
        "Content-Type": "application/xml; charset=utf-8",
        "Cache-Control": "public, max-age=86400",
      },
    });
  },
  component: () => null,
});
