import { fireEvent, render, screen } from "@testing-library/react";
import { MemoryRouter, Route, Routes } from "react-router";
import { beforeEach, describe, expect, it, vi } from "vitest";

import { Reports } from "./Reports.tsx";

const { fetchReports, fetchReport, fetchCost, fetchDora, fetchQuality } = vi.hoisted(() => ({
  fetchReports: vi.fn(),
  fetchReport: vi.fn(),
  fetchCost: vi.fn(),
  fetchDora: vi.fn(),
  fetchQuality: vi.fn(),
}));

vi.mock("../api/client.ts", () => ({
  fetchReports,
  fetchReport,
  fetchCost,
  fetchDora,
  fetchQuality,
}));

const page = {
  schema: 2,
  badge: null,
  report_id: "RPT0002",
  run_id: "RUN-1",
  generated_at: "2026-10-02T00:00:00Z",
  goal: "Maya reads the last signed report",
  verdict: "achieved",
  signoff: {
    principal: "Ada",
    signed_at: "2026-10-02T00:00:00Z",
    fingerprint: "content matches the signed fingerprint",
  },
  sections: [
    {
      key: "goal",
      title: "Goal",
      generic: false,
      figures: [
        {
          key: "sprint_goal",
          value: "Maya reads the last signed report",
          source: "sdlc-studio/.local/run-state.json",
          label: "private run state, not reviewable",
        },
      ],
      rows: [],
    },
  ],
};

describe("Reports", () => {
  beforeEach(() => {
    fetchReports.mockReset();
    fetchReport.mockReset();
    fetchCost.mockReset();
    fetchDora.mockReset();
    fetchQuality.mockReset();
    fetchCost.mockResolvedValue({ sprints: [] });
    fetchDora.mockResolvedValue({ comparative_scale: null, projects: [] });
    fetchQuality.mockResolvedValue({ units: [] });
  });

  it("lists the latest sprint and keeps an earlier report as history", async () => {
    fetchReports.mockResolvedValue({
      reports: [page],
      history: [{ ...page, report_id: "RPT0001", goal: "the earlier one" }],
    });
    render(
      <MemoryRouter initialEntries={["/projects/lens/reports"]}>
        <Routes>
          <Route path="projects/:slug/reports" element={<Reports />} />
        </Routes>
      </MemoryRouter>,
    );
    expect(await screen.findByRole("link", { name: "RPT0002" })).toBeInTheDocument();
    expect(screen.getByText("Earlier reports")).toBeInTheDocument();
    expect(screen.getByRole("link", { name: "RPT0001" })).toBeInTheDocument();
  });

  it("shows the report, the fingerprint line and the private-state label", async () => {
    fetchReport.mockResolvedValue(page);
    render(
      <MemoryRouter initialEntries={["/projects/lens/reports/RPT0002"]}>
        <Routes>
          <Route path="projects/:slug/reports/:reportId" element={<Reports />} />
        </Routes>
      </MemoryRouter>,
    );
    expect(await screen.findByText(/content matches the signed fingerprint/)).toBeInTheDocument();
    expect(screen.getByText("private run state, not reviewable")).toBeInTheDocument();
    expect(screen.queryByText(/authentic/i)).not.toBeInTheDocument();
  });

  it("opens a glossary entry from each metric label", async () => {
    fetchReports.mockResolvedValue({ reports: [page], history: [] });
    fetchCost.mockResolvedValue({
      sprints: [
        {
          report_id: "RPT0002",
          estimates: [{ measure: "Points", forecast: "5", actual: "8", ratio: "1.6" }],
          tokens_by_model: [{ model: "test", tokens: "10" }],
          calibration: { tokens_per_point: "25000", minutes_per_point: "12" },
          velocity: { points: "5" },
          money: { source: "table", as_of: null, label: "estimate", lines: [] },
        },
      ],
    });
    fetchDora.mockResolvedValue({
      comparative_scale: null,
      projects: [
        {
          slug: "lens",
          sprints: [
            {
              report_id: "RPT0002",
              figures: [
                {
                  key: "Deployment frequency",
                  display: "2",
                  band: "elite",
                  mapping: "a push to main",
                  not_measured: false,
                },
              ],
            },
          ],
        },
      ],
    });
    fetchQuality.mockResolvedValue({
      units: [{ doc_id: "US1", type: "story", unverified: true, same_person_review: true }],
    });
    render(
      <MemoryRouter initialEntries={["/projects/lens/reports"]}>
        <Routes>
          <Route path="projects/:slug/reports" element={<Reports />} />
        </Routes>
      </MemoryRouter>,
    );
    const labels = [
      "Points",
      "forecast",
      "actual",
      "tokens",
      "tokens per point",
      "minutes per point",
      "points delivered",
      "Money",
      "Deployment frequency",
      "Band",
      "mapping",
      "criterion not checked",
      "reviewer is the author",
    ];
    for (const label of labels) {
      const summary = await screen.findByText(label);
      fireEvent.click(summary);
    }
    expect(await screen.findByText(/not a count of hours/)).toBeInTheDocument();
    expect(screen.getByText(/Always an estimate/)).toBeInTheDocument();
    expect(screen.getByText(/Two mappings are not one scale/)).toBeInTheDocument();
    expect(screen.getByText(/does not support that/)).toBeInTheDocument();
  });
});
