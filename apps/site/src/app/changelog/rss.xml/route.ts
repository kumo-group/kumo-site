import { generateRSS } from "@prisma-docs/ui/lib/rss";
import { extractPreview, getChangelogEntries } from "@/lib/changelog";
import { getBaseUrl } from "@/lib/url";

export const revalidate = false;

// RSS 2.0 feed of changelog releases, newest first, from the same content as
// /changelog, the entry pages and /changelog.md. /changelog links it from its
// header and names it in a <link rel="alternate"> for feed readers.
export function GET() {
  const baseUrl = getBaseUrl();
  const rss = generateRSS(
    {
      title: "Kumo Changelog",
      baseUrl,
      description:
        "New features, improvements, and fixes across Kumo Compute, Kumo Postgres, Kumo ORM, and Kumo Studio.",
      copyright: `All rights reserved ${new Date().getFullYear()}, Kumo Data, Inc.`,
      author: { name: "Kumo Data, Inc." },
    },
    getChangelogEntries().map((entry) => ({
      id: `${baseUrl}/changelog/${entry.slug}`,
      url: `/changelog/${entry.slug}`,
      title: entry.frontmatter.headline ?? entry.frontmatter.title,
      description: entry.frontmatter.metaDescription ?? extractPreview(entry.content) ?? undefined,
      date: new Date(entry.frontmatter.date),
      categories: entry.frontmatter.tags?.filter((tag) => tag !== "Kumo"),
    })),
  );

  return new Response(rss, {
    headers: { "Content-Type": "application/rss+xml; charset=utf-8" },
  });
}
