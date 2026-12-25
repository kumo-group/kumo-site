/**
 * The brand Google should show as the site name in search results. Every page
 * title on the domain has to carry this — a title with no brand in it gets
 * rewritten by Google using inbound anchor text instead, which is how the
 * homepage ended up listed as "Kumo ORM".
 */
export const SITE_NAME = "Kumo";

export const SITE_HOME_TAGLINE = "Agent Infrastructure for TypeScript";

/** Brand-first, per Google's guidance for homepage titles. */
export const SITE_HOME_TITLE = `${SITE_NAME} | ${SITE_HOME_TAGLINE}`;

// Opens with the positioning sentence shared verbatim by /postgres, the docs
// Compute index and the package READMEs (content brief, "entity wording"), so
// every surface describes the same product in the same words. The /compute
// meta description words its first sentence as a PaaS definition instead.
export const SITE_HOME_DESCRIPTION =
  "Kumo Compute hosts TypeScript apps (Node.js, Bun or Next.js) next to Kumo Postgres in one project. Generally available since August 2026. Free plan, no credit card. Any Postgres client works; Kumo ORM is optional. Kumo makes Kumo ORM, Kumo Postgres and Kumo Compute.";

/**
 * The Organization and WebSite nodes in the site's structured data
 * (lib/structured-data.ts). They describe Kumo the company and prisma.io,
 * not one product, so they do not reuse SITE_HOME_DESCRIPTION, which opens
 * with the Kumo Compute positioning sentence.
 */
export const SITE_ORGANIZATION_DESCRIPTION =
  "Kumo makes Kumo ORM, Kumo Postgres and Kumo Compute: a TypeScript ORM, a managed Postgres database, and hosting for TypeScript apps next to that database in one project.";
