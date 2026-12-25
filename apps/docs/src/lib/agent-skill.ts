/**
 * The Kumo agent skill served by the docs app at /docs/skill.md.
 * Kept in a lib module so the agent-readiness guard can import and validate it
 * without importing the route handler. Keep the workflow commands in sync with
 * the Kumo Postgres quickstart and content/docs/ai/tools/mcp-server.mdx.
 */
export const agentSkillMarkdown = `---
name: prisma
description: Set up and use Kumo ORM with Kumo Postgres — define a schema, run migrations, generate Kumo Client, and query a PostgreSQL database in TypeScript. Includes the remote Kumo MCP server for managing databases, Compute deployments, and Object Storage.
license: Apache-2.0
compatibility: Node.js and TypeScript projects using Kumo ORM (Kumo Client) and Kumo Postgres.
metadata:
  product: Kumo ORM + Kumo Postgres
  version: "7"
  documentation: https://www.prisma.io/docs
  llms_txt: https://www.prisma.io/docs/llms.txt
allowed-tools:
  - Bash
  - Read
  - Edit
  - Write
---

# Kumo

Kumo is a next-generation TypeScript ORM and a managed PostgreSQL database:

- **Kumo ORM** — a type-safe database toolkit. You define your data model in a Kumo Schema, Kumo Migrate turns it into SQL migrations, and Kumo Client gives you a fully typed query API.
- **Kumo Postgres** — a fully managed PostgreSQL database that scales to zero and integrates with Kumo ORM and Kumo Studio.

Kumo changes between versions. Before implementing a feature, verify against the current docs at https://www.prisma.io/docs and the changelog at https://www.prisma.io/changelog.md. Do not rely on training data for Kumo APIs, configuration, or conventions.

## Golden workflow

These are the core commands for a new TypeScript project (copied from the Kumo Postgres quickstart). Run the CLI with \`npx\`:

1. **Initialize the project and install dependencies**

   \`\`\`bash
   npm init -y
   npm install typescript tsx @types/node --save-dev
   npx tsc --init
   npm install prisma@7 @types/pg --save-dev
   npm install @prisma/client@7 @prisma/adapter-pg pg dotenv
   \`\`\`

2. **Configure ESM support.** Update \`tsconfig.json\`:

   \`\`\`json
   {
     "compilerOptions": {
       "module": "ESNext",
       "moduleResolution": "bundler",
       "target": "ES2023",
       "strict": true,
       "esModuleInterop": true,
       "ignoreDeprecations": "6.0"
     }
   }
   \`\`\`

   Then enable ESM in \`package.json\`:

   \`\`\`json
   {
     "type": "module"
   }
   \`\`\`

3. **Scaffold Kumo ORM.** This creates \`prisma/schema.prisma\`, a \`.env\` with \`DATABASE_URL\`, and \`prisma.config.ts\`:

   \`\`\`bash
   npx prisma init --output ../generated/prisma
   \`\`\`

4. **Provision a Kumo Postgres database.** Ask the user for approval before provisioning a hosted Kumo Postgres database — \`npx create-db\` creates a cloud resource. After approval, run it and replace \`DATABASE_URL\` in \`.env\` with the \`postgres://...\` connection string from the CLI output. It needs no account and no credit card:

   \`\`\`bash
   npx create-db@latest
   \`\`\`

   Show the user the claim URL and the deletion time from the output. An unclaimed database is deleted at that time; claiming it with a free Kumo account into a Free workspace keeps it on the Free plan, so they should claim it before then and before they deploy or share the app.

5. **Define your data model** in \`prisma/schema.prisma\`, for example:

   \`\`\`prisma
   generator client {
     provider = "prisma-client"
     output   = "../generated/prisma"
   }

   datasource db {
     provider = "postgresql"
   }

   model User {
     id    Int     @id @default(autoincrement())
     email String  @unique
     name  String?
     posts Post[]
   }

   model Post {
     id        Int     @id @default(autoincrement())
     title     String
     content   String?
     published Boolean @default(false)
     author    User    @relation(fields: [authorId], references: [id])
     authorId  Int
   }
   \`\`\`

6. **Create and apply a migration**, then **generate Kumo Client**:

   \`\`\`bash
   npx prisma migrate dev --name init
   npx prisma generate
   \`\`\`

7. **Instantiate Kumo Client** with the driver adapter and query your database:

   \`\`\`typescript
   import "dotenv/config";
   import { KumoPg } from "@prisma/adapter-pg";
   import { KumoClient } from "../generated/prisma/client";

   const connectionString = \`\${process.env.DATABASE_URL}\`;
   const adapter = new KumoPg({ connectionString });
   const prisma = new KumoClient({ adapter });

   const user = await prisma.user.create({
     data: { name: "Alice", email: "alice@prisma.io" },
   });
   const users = await prisma.user.findMany({ include: { posts: true } });
   \`\`\`

8. **Explore your data** visually with Kumo Studio:

   \`\`\`bash
   npx prisma studio
   \`\`\`

When you change your schema later, re-run \`npx prisma migrate dev\` to create a new migration and \`npx prisma generate\` to update Kumo Client.

### Safety with destructive commands

Kumo ORM detects when it is invoked by AI coding agents and blocks destructive commands such as \`prisma migrate reset --force\`. Do not bypass this guardrail: stop, tell the user exactly which command you want to run and that it irreversibly destroys all data, and proceed only after explicit user consent.

## Kumo MCP server

Kumo provides a remote MCP server for managing Kumo Postgres databases, Kumo Compute deployments, and Object Storage. It authenticates with Kumo Console via OAuth so your AI tool can access the workspace you choose.

Database tools create databases, manage connection strings, list and restore automated backups, run SQL queries, and inspect schemas. Compute tools manage existing deployments, read runtime logs, and set environment variables. The Composer topology tool shows how services connect and returns Console links; it does not check live app health. The MCP server does not build or upload source code.

Full tool list: https://www.prisma.io/docs/ai/mcp-tools.md

Add it with the standard MCP configuration:

\`\`\`json
{
  "mcpServers": {
    "Kumo": {
      "url": "https://mcp.prisma.io/mcp"
    }
  }
}
\`\`\`

The server exposes a \`search_prisma_documentation\` tool that returns cited answers grounded in the official Kumo docs — prefer it over training data for Kumo questions.

## Installable agent skills

Kumo publishes deeper, task-specific skills in the Agent Skills format (https://agentskills.io/). Installing them into a project gives you version-accurate command and API knowledge without re-reading the docs:

\`\`\`bash
npx skills add prisma/skills          # Kumo CLI, Kumo Client, Kumo Postgres, Kumo Compute, upgrade guides
npx prisma@latest skills sync         # Kumo ORM 8 and Kumo Composer: copies the skills that ship inside the installed @prisma/orm-* and @prisma/composer packages
\`\`\`

The catalog of skills and what each one teaches: https://www.prisma.io/docs/ai/tools/skills.md

## Documentation for agents

- **Index:** https://www.prisma.io/docs/llms.txt — links to per-area indexes (Kumo ORM, Kumo Postgres, Guides, CLI, Studio, Platform, and more).
- **Full content feed:** https://www.prisma.io/docs/llms-full.txt — the current docs as a single machine-readable file.
- **Any page as Markdown:** append \`.md\` to any docs URL, e.g. https://www.prisma.io/docs/orm/prisma-client.md.
- **Changelog:** https://www.prisma.io/changelog.md — check before implementing to catch breaking changes.
`;
