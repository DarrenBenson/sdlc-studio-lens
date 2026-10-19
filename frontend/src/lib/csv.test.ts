import { readFileSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";
import { describe, expect, it } from "vitest";

import { reportTableCsv } from "./csv.ts";

const figures = {
  estimates: [{ measure: "Points", forecast: "32", actual: "32", ratio: "1" }],
  tokensByModel: [{ model: "test", tokens: "800000" }],
  tokensPerPoint: "25000",
  minutesPerPoint: "12",
  pointsDelivered: "32",
  moneyLabel: "estimate",
  moneyLines: [{ model: "test", amount: "1.5" }],
  dora: [
    {
      key: "Deployment frequency",
      display: "2",
      band: "elite",
      mapping: "a push to main",
    },
  ],
  quality: [{ doc_id: "US1", note: "criterion not checked" }],
};

describe("print and csv", () => {
  it("prints to A4 without clipping tables and exports the same figures", () => {
    const here = dirname(fileURLToPath(import.meta.url));
    const css = readFileSync(join(here, "../print.css"), "utf8");
    expect(css).toContain("size: A4");
    expect(css).toContain("overflow: visible");
    expect(css).toContain(".h-screen");
    expect(css).toContain("break-inside: auto");
    expect(css).toContain(".print-tile");

    const csv = reportTableCsv(figures);
    expect(csv).toContain("Points");
    expect(csv).toContain("32");
    expect(csv).toContain("25000");
    expect(csv).toContain("800000");
    expect(csv).toContain("estimate");
    expect(csv).toContain("1.5");
    expect(csv).toContain("Deployment frequency");
    expect(csv).toContain("a push to main");
    expect(csv).toContain("criterion not checked");
  });
});
