/** CSV of the figures a page is already showing. */

function cell(value: string): string {
  return `"${value.replaceAll('"', '""')}"`;
}

export function rowsToCsv(headers: string[], rows: string[][]): string {
  return [headers, ...rows].map((row) => row.map(cell).join(",")).join("\n");
}

export function reportTableCsv(input: {
  estimates: { measure: string; forecast: string; actual: string }[];
  dora: { key: string; display: string; band: string; mapping: string }[];
  quality: { doc_id: string; note: string }[];
}): string {
  const rows = [
    ...input.estimates.map((row) => [row.measure, row.forecast, row.actual, ""]),
    ...input.dora.map((row) => [row.key, row.display, row.band, row.mapping]),
    ...input.quality.map((row) => [row.doc_id, row.note, "", ""]),
  ];
  return rowsToCsv(["label", "value", "extra", "mapping"], rows);
}

export function portfolioTableCsv(
  tiles: { name: string; tile: string; last_run_id?: string; goal_verdict?: string }[],
): string {
  return rowsToCsv(
    ["name", "tile", "last_run_id", "goal_verdict"],
    tiles.map((tile) => [tile.name, tile.tile, tile.last_run_id ?? "", tile.goal_verdict ?? ""]),
  );
}
