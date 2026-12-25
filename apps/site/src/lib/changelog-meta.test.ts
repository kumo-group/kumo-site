import assert from "node:assert/strict";
import test from "node:test";
import {
  FILTER_ORDER,
  categoriesForTags,
  detailedSlugs,
  sortCategories,
  splitReleaseTitle,
} from "./changelog-meta";

test("an entry belongs to every product area its tags name", () => {
  assert.deepEqual(categoriesForTags(["Kumo", "Kumo Compute", "Kumo Postgres"]), [
    "compute",
    "postgres",
  ]);
  assert.deepEqual(categoriesForTags(["Kumo ORM", "Kumo Postgres", "Kumo Studio"]), [
    "studio",
    "postgres",
    "orm",
  ]);
});

test("the most specific area comes first", () => {
  assert.equal(categoriesForTags(["Kumo ORM", "Kumo Postgres"])[0], "postgres");
  assert.equal(categoriesForTags(["Kumo Postgres", "Kumo Compute"])[0], "compute");
  assert.equal(categoriesForTags(["Accelerate", "Pulse"])[0], "postgres");
});

test("tags that name no product are platform-wide", () => {
  assert.deepEqual(categoriesForTags(["Kumo", "REST API"]), ["platform"]);
  // "Platform" contains "orm"; it must not read as an ORM tag.
  assert.deepEqual(categoriesForTags(["Kumo Compute", "Platform"]), ["compute"]);
  assert.deepEqual(categoriesForTags(["Platform"]), ["platform"]);
  assert.deepEqual(categoriesForTags(), ["platform"]);
  assert.deepEqual(categoriesForTags(["MCP"]), ["platform"]);
});

test("products always display as Compute, Postgres, ORM, Studio", () => {
  assert.deepEqual(sortCategories(["studio", "postgres", "orm", "compute"]), [
    "compute",
    "postgres",
    "orm",
    "studio",
  ]);
  assert.deepEqual(sortCategories(["platform", "orm"]), ["orm", "platform"]);
  assert.deepEqual(FILTER_ORDER, ["compute", "postgres", "orm", "studio"]);
});

test("ORM release titles split into a title and a version", () => {
  assert.deepEqual(splitReleaseTitle("Kumo ORM v6.15.0: AI guardrails prevent database resets"), {
    title: "AI guardrails prevent database resets",
    ormVersion: "6.15.0",
  });
  assert.deepEqual(splitReleaseTitle("Kumo ORM v7.3.0: fast and small query compilers"), {
    title: "Fast and small query compilers",
    ormVersion: "7.3.0",
  });
  assert.equal(
    splitReleaseTitle("Kumo ORM v6.18.0: prisma init now creates prisma.config.ts").title,
    "prisma init now creates prisma.config.ts",
  );
  assert.deepEqual(splitReleaseTitle("Kumo Compute is now generally available"), {
    title: "Kumo Compute is now generally available",
  });
});

test("detailedSlugs covers the latest releases overall and per product filter", () => {
  const entries = [
    { slug: "a", categories: ["orm" as const] },
    { slug: "b", categories: ["orm" as const] },
    { slug: "c", categories: ["orm" as const] },
    { slug: "d", categories: ["studio" as const] },
  ];
  assert.deepEqual([...detailedSlugs(entries, 2)].sort(), ["a", "b", "d"]);
});
