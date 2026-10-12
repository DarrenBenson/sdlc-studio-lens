import { render, screen } from "@testing-library/react";
import { MemoryRouter, Route, Routes } from "react-router";
import { beforeEach, describe, expect, it, vi } from "vitest";

import { Reports } from "./Reports.tsx";

const fetchReports = vi.fn();
const fetchReport = vi.fn();

vi.mock("../api/client.ts", () => ({
  fetchReports: (...args: unknown[]) => fetchReports(...args),
  fetchReport: (...args: unknown[]) => fetchReport(...args),
  fetchCost: vi.fn(async () => ({ sprints: [] })),
  fetchDora: vi.fn(async () => ({ comparative_scale: null, projects: [] })),
  fetchQuality: vi.fn(async () => ({ units: [] })),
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
});
