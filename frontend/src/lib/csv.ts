/** CSV of the figures a page is already showing. */

function cell(value: string): string {
  return `"${value.replaceAll('"', '""')}"`;
}

export function rowsToCsv(headers: string[], rows: string[][]): string {
  return [headers, ...rows].map((row) => row.map(cell).join(",")).join("\n");
}

export function reportTableCsv(input: {
  estimates: { measure: string; forecast: string; actual: string; ratio: string }[];
  tokensByModel: { model: string; tokens: string }[];
  tokensPerPoint: string;
  minutesPerPoint: string;
  pointsDelivered: string;
  moneyLabel: string;
  moneyLines: { model: string; amount: string }[];
  dora: { key: string; display: string; band: string; mapping: string }[];
  quality: { doc_id: string; note: string }[];
}): string {
  const rows = [
    ...input.estimates.map((row) => [row.measure, row.forecast, row.actual, row.ratio]),
    ...input.tokensByModel.map((row) => [row.model, row.tokens, "tokens", ""]),
    ["tokens per point", input.tokensPerPoint, "", ""],
    ["minutes per point", input.minutesPerPoint, "", ""],
    ["points delivered", input.pointsDelivered, "", ""],
    ["Money", input.moneyLabel, "", ""],
    ...input.moneyLines.map((row) => [row.model, row.amount, "money", ""]),
    ...input.dora.map((row) => [row.key, row.display, row.band, row.mapping]),
    ...input.quality.map((row) => [row.doc_id, row.note, "", ""]),
  ];
  return rowsToCsv(["label", "value", "extra", "mapping"], rows);
}

export function portfolioTableCsv(
  tiles: {
    name: string;
    tile: string;
    last_run_id?: string;
    goal_verdict?: string;
    dora_headline?: string;
    dora_mapping?: string;
    open_known_issues?: number;
    unsigned_reports?: number;
    skill_version?: string | null;
    schema_version?: string | null;
    last_synced_at?: string | null;
  }[],
): string {
  return rowsToCsv(
    [
      "name",
      "tile",
      "last_run_id",
      "goal_verdict",
      "dora_headline",
      "dora_mapping",
      "open_known_issues",
      "unsigned_reports",
      "skill_version",
      "schema_version",
      "last_synced_at",
    ],
    tiles.map((tile) => [
      tile.name,
      tile.tile,
      tile.last_run_id ?? "",
      tile.goal_verdict ?? "",
      tile.dora_headline ?? "",
      tile.dora_mapping ?? "",
      String(tile.open_known_issues ?? ""),
      String(tile.unsigned_reports ?? ""),
      tile.skill_version ?? "",
      tile.schema_version ?? "",
      tile.last_synced_at ?? "",
    ]),
  );
}
