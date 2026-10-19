/** Plain language for the figures a project manager reads. Points are not hours. */

export const glossary: Record<string, string> = {
  forecast: "The size the plan recorded before the work was done, not a count of hours.",
  actual: "What the sprint report recorded after the work, in the same unit as the forecast.",
  tokens: "Model tokens the report attributes to the sprint. Not a bill.",
  "tokens per point": "Tokens divided by the points the plan recorded. A rate, not a target.",
  "minutes per point": "Minutes divided by the points the plan recorded.",
  "points delivered": "The agreed size of the work that finished, not hours.",
  points: "The agreed size of a piece of work, not hours.",
  minutes: "Minutes the report attributes to the sprint.",
  "wall-clock span": "The time from the run opening to the run closing.",
  money: "Tokens priced from a table or a snapshot. Always an estimate.",
  band: "The DORA performance band for this figure, beside the mapping the project used.",
  mapping: "How this project counts the DORA figure. Two mappings are not one scale.",
  "deployment frequency":
    "How often a change reached the branch this project treats as a deployment.",
  "lead time for changes": "How long a change took to reach that branch.",
  "change failure rate": "The share of those deployments that failed. Not measured is not zero.",
  "time to restore": "How long a failed deployment stayed failed. Not measured is not zero.",
  "criterion not checked": "The story is marked done and its check does not support that.",
  "reviewer is the author": "The person who wrote the change also recorded the review.",
};

export function glossaryEntry(name: string): string | undefined {
  return glossary[name.trim().toLowerCase()];
}
