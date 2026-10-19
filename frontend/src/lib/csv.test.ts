import { readFileSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";
import { describe, expect, it } from "vitest";

import { reportTableCsv } from "./csv.ts";

const figures = {
  estimates: [{ measure: "points", forecast: "5", actual: "8" }],
  dora: [{ key: "deployment frequency", display: "2", band: "elite", mapping: "a push to main" }],
  quality: [{ doc_id: "US1", note: "criterion not checked" }],
};

describe("print and csv", () => {
  it("prints to A4 without clipping tables and exports the same figures", () => {
    const here = dirname(fileURLToPath(import.meta.url));
    const css = readFileSync(join(here, "../print.css"), "utf8");
    expect(css).toContain("size: A4");
    expect(css).toContain("overflow: visible");
    expect(css).toContain("break-inside: avoid");

    const csv = reportTableCsv(figures);
    expect(csv).toContain("points");
    expect(csv).toContain("5");
    expect(csv).toContain("8");
    expect(csv).toContain("deployment frequency");
    expect(csv).toContain("a push to main");
    expect(csv).toContain("criterion not checked");
  });
});
