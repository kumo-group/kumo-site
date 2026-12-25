import assert from "node:assert/strict";
import test from "node:test";

import { blogListingTitle, blogSeriesTitle } from "./blog-metadata";
import { getSeriesMetadata, seriesRegistry } from "./series-registry";

/** Longest series page <title> that search results show in full. */
const MAX_TITLE_LENGTH = 70;

/**
 * Series whose name runs past 70 characters with the " | Kumo Blog" suffix:
 * the heading each page shows, and the shorter name its <title> uses.
 */
const SHORTENED = {
  "fullstack-nextjs-graphql-prisma": {
    heading: "Building a fullstack app using TypeScript, PostgreSQL, Next.js, GraphQL and Kumo",
    title: "Fullstack app with Next.js, GraphQL, PostgreSQL & Kumo | Kumo Blog",
  },
  "postgres-features": {
    heading: "Postgres features you can reach for instead of more infrastructure",
    title: "Postgres features instead of more infrastructure | Kumo Blog",
  },
  "backend-prisma-typescript-orm-with-postgresql": {
    heading: "Building a modern backend with TypeScript, PostgreSQL and Kumo",
    title: "Modern backend with TypeScript, PostgreSQL and Kumo | Kumo Blog",
  },
  "e2e-type-safety-graphql-react": {
    heading: "Build a Fully Type-Safe Application with GraphQL, Kumo & React",
    title: "Type-safe app with GraphQL, Kumo and React | Kumo Blog",
  },
  "nestjs-prisma-rest-api": {
    heading: "Building a REST API with NestJS, PostgreSQL, Swagger and Kumo",
    title: "REST API with NestJS, PostgreSQL, Swagger and Kumo | Kumo Blog",
  },
  "rust-to-typescript-migration-journey": {
    heading: "Kumo ORM: The Complete Rust-to-TypeScript Migration Journey",
    title: "Kumo ORM: the Rust-to-TypeScript migration journey | Kumo Blog",
  },
} as const;

test(`every series page <title> is ${MAX_TITLE_LENGTH} characters or less`, () => {
  for (const key of Object.keys(seriesRegistry)) {
    const title = blogSeriesTitle(getSeriesMetadata(key));
    assert.ok(
      title.length <= MAX_TITLE_LENGTH,
      `${key}: "${title}" is ${title.length} characters; set a shorter searchTitle`,
    );
  }
});

test("long series names get a short <title> and keep their heading", () => {
  for (const [key, expected] of Object.entries(SHORTENED)) {
    const meta = getSeriesMetadata(key);
    assert.equal(meta.title, expected.heading, `${key}: heading changed`);
    assert.equal(blogSeriesTitle(meta), expected.title, `${key}: <title>`);
  }
});

test("series without a search title use their heading in the <title>", () => {
  for (const key of Object.keys(seriesRegistry)) {
    const meta = getSeriesMetadata(key);
    if (meta.searchTitle !== undefined) continue;
    assert.equal(blogSeriesTitle(meta), blogListingTitle(meta.title), key);
  }
});
