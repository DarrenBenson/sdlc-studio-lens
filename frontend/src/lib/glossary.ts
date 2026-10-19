/** Plain language for the figures a project manager reads. Points are not hours. */

export const glossary: Record<string, string> = {
  forecast: "The size the plan recorded before the work was done, not a count of hours.",
  actual: "What the sprint report recorded after the work, in the same unit as the forecast.",
  tokens: "Model tokens the report attributes to the sprint. Not a bill.",
  "tokens per point": "Tokens divided by the points the plan recorded. A rate, not a target.",
  "minutes per point": "Minutes divided by the points the plan recorded.",
  "points delivered": "The agreed size of the work that finished, not hours.",
  points: "The agreed size of a piece of work, not hours.",
  Money: "Tokens priced from a table or a snapshot. Always an estimate.",
  Band: "The DORA performance band for this figure, beside the mapping the project used.",
  mapping: "How this project counts the DORA figure. Two mappings are not one scale.",
  "deployment frequency":
    "How often a change reached the branch this project treats as a deployment.",
  "criterion not checked": "The story is marked done and its check does not support that.",
  "reviewer is the author": "The person who wrote the change also recorded the review.",
};
