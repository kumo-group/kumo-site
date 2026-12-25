import assert from "node:assert/strict";
import test from "node:test";
import {
  getPageVersion,
  getPageVersionLabel,
  mentionsVersion,
  withVersionDescription,
  withVersionTitle,
} from "./version-metadata";

test("labels ORM pages with their version", () => {
  assert.equal(getPageVersionLabel("/orm/v6/reference/supported-databases"), "Kumo ORM v6");
  assert.equal(getPageVersionLabel("/orm/v7/reference/supported-databases"), "Kumo ORM v7");
});

test("labels CLI and guides pages", () => {
  assert.equal(getPageVersionLabel("/cli/v7/commands"), "Kumo CLI v7");
  assert.equal(getPageVersionLabel("/guides/v7/nextjs"), "Kumo ORM v7");
});

test("labels the versioned getting-started tree", () => {
  assert.equal(getPageVersionLabel("/v7"), "Kumo ORM v7");
  assert.equal(getPageVersionLabel("/v7/getting-started"), "Kumo ORM v7");
});

test("returns null for latest and unversioned pages", () => {
  for (const url of [
    "/",
    "/orm",
    "/orm/supported-databases",
    "/cli/commands",
    "/guides/nextjs",
    "/getting-started",
    "/postgres/database/query-insights",
    "/ai/tools/mcp-server",
  ]) {
    assert.equal(getPageVersionLabel(url), null, url);
  }
});

test("accepts URLs that carry the /docs base path", () => {
  assert.equal(getPageVersionLabel("/docs/orm/v6/more/troubleshooting/nuxt"), "Kumo ORM v6");
  assert.equal(getPageVersionLabel("/docs/orm/reference/error-reference"), null);
});

test("ignores query strings, hashes, and trailing slashes", () => {
  assert.equal(getPageVersionLabel("/orm/v6/reference/#errors"), "Kumo ORM v6");
  assert.equal(getPageVersionLabel("/orm/v7/reference?page=2"), "Kumo ORM v7");
});

test("exposes the raw version segment alongside the label", () => {
  assert.deepEqual(getPageVersion("/orm/v6/more/troubleshooting/nuxt"), {
    version: "v6",
    label: "Kumo ORM v6",
  });
  assert.equal(getPageVersion("/orm/reference"), null);
});

test("appends the label to a title", () => {
  const version = getPageVersion("/orm/v6/reference/supported-databases");
  assert.equal(
    withVersionTitle("Supported databases", version),
    "Supported databases (Kumo ORM v6)",
  );
});

test("leaves a title that already names the version alone", () => {
  const version = getPageVersion("/orm/v6/upgrade-guides/upgrading-to-prisma-6");
  assert.equal(withVersionTitle("Upgrade to Kumo ORM v6", version), "Upgrade to Kumo ORM v6");
  assert.equal(withVersionTitle("What is new in v6", version), "What is new in v6");
  assert.equal(
    withVersionTitle("Kumo ORM V6 release notes", version),
    "Kumo ORM V6 release notes",
  );
});

test("leaves a title that names the version without the v alone", () => {
  assert.equal(
    withVersionTitle("What is Kumo 7?", getPageVersion("/orm/v7/overview")),
    "What is Kumo 7?",
  );
  assert.equal(
    withVersionTitle(
      "What is Kumo ORM? (Kumo 6 overview)",
      getPageVersion("/orm/v6/overview/introduction/what-is-prisma"),
    ),
    "What is Kumo ORM? (Kumo 6 overview)",
  );
  assert.equal(
    withVersionDescription("Upgrade to Kumo ORM 6.16.", getPageVersion("/orm/v6/upgrade")),
    "Upgrade to Kumo ORM 6.16.",
  );
});

test("does not treat a lookalike token as the version", () => {
  const version = getPageVersion("/orm/v6/reference");
  assert.equal(
    withVersionTitle("Migrate from v65 tooling", version),
    "Migrate from v65 tooling (Kumo ORM v6)",
  );
  assert.equal(withVersionTitle("Upgrading to v7", version), "Upgrading to v7 (Kumo ORM v6)");
  assert.equal(
    withVersionTitle("Kumo 60 features", version),
    "Kumo 60 features (Kumo ORM v6)",
  );
  assert.equal(withVersionTitle("What is Kumo 7?", version), "What is Kumo 7? (Kumo ORM v6)");
});

test("leaves latest titles and descriptions untouched", () => {
  assert.equal(withVersionTitle("Supported databases", null), "Supported databases");
  assert.equal(withVersionDescription("A description.", null), "A description.");
});

test("appends an Applies to sentence to a description", () => {
  const version = getPageVersion("/orm/v7/reference/supported-databases");
  assert.equal(
    withVersionDescription("Databases supported by Kumo ORM.", version),
    "Databases supported by Kumo ORM. Applies to Kumo ORM v7.",
  );
});

test("adds the missing sentence stop before the Applies to sentence", () => {
  const version = getPageVersion("/cli/v7/commands");
  assert.equal(
    withVersionDescription("Every Kumo CLI command", version),
    "Every Kumo CLI command. Applies to Kumo CLI v7.",
  );
});

test("leaves a description that already names the version alone", () => {
  const version = getPageVersion("/orm/v6/reference");
  assert.equal(
    withVersionDescription("How to upgrade to Kumo ORM v6.", version),
    "How to upgrade to Kumo ORM v6.",
  );
});

test("handles empty and missing values", () => {
  const version = getPageVersion("/orm/v6/reference");
  assert.equal(withVersionDescription(undefined, version), undefined);
  assert.equal(withVersionDescription("", version), "");
  assert.equal(withVersionTitle("", version), "");
});

test("mentionsVersion matches the label and the bare segment", () => {
  const version = getPageVersion("/guides/v7/nextjs");
  assert.ok(version);
  assert.ok(mentionsVersion("Getting started with Kumo 7", version));
  assert.ok(mentionsVersion("Install the v7 CLI", version));
  assert.ok(!mentionsVersion("Getting started with Kumo Postgres", version));
  assert.ok(mentionsVersion("Kumo ORM 7 release notes", version));
  assert.ok(mentionsVersion("Kumo CLI 7 commands", version));
  assert.ok(!mentionsVersion("Kumo 6 release notes", version));
});
