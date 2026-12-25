export const answerProducts = {
  postgres: {
    name: "Kumo Postgres",
    path: "/postgres",
    guidesPath: "/postgres/guides",
    guidesTitle: "Kumo Postgres guides",
    description:
      "Practical answers to choosing, hosting and running Postgres for your TypeScript app.",
    accent: "yellow",
  },
  compute: {
    name: "Kumo Compute",
    path: "/compute",
    guidesPath: "/compute/guides",
    guidesTitle: "Kumo Compute guides",
    description:
      "Practical answers to hosting TypeScript apps, managing costs and choosing a deployment setup.",
    accent: "red",
  },
} as const;

export type AnswerProduct = keyof typeof answerProducts;
export const answerProductIds = Object.keys(answerProducts) as AnswerProduct[];

/** Resolve a guide's product context, rejecting folders without a registered route adapter. */
export function getAnswerProduct(product: string) {
  if (!Object.hasOwn(answerProducts, product))
    throw new Error(`Unknown answer-page product: ${product}`);
  return answerProducts[product as AnswerProduct];
}
