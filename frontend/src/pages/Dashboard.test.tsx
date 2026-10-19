import { render, screen } from "@testing-library/react";
import { MemoryRouter } from "react-router";
import { describe, expect, it, vi } from "vitest";

import { Dashboard } from "./Dashboard.tsx";

vi.mock("../api/client.ts", () => ({
  fetchPortfolio: vi.fn(async () => ({
    projects: [
      {
        slug: "lens",
        name: "Lens",
        tile: "sprint",
        last_run_id: "RUN-1",
        goal_verdict: "achieved",
        open_known_issues: 0,
        unsigned_reports: 0,
        skill_version: "6.1",
        schema_version: "3",
        last_synced_at: "2026-10-18T00:00:00Z",
      },
      {
        slug: "bare",
        name: "Bare",
        tile: "no sprint records",
        last_synced_at: null,
      },
    ],
  })),
}));

describe("Dashboard", () => {
  it("shows a sprint tile and a no-sprint-records tile", async () => {
    render(
      <MemoryRouter>
        <Dashboard />
      </MemoryRouter>,
    );
    expect(await screen.findByText("Lens")).toBeInTheDocument();
    expect(screen.getByText(/RUN-1/)).toBeInTheDocument();
    expect(screen.getByText("achieved")).toBeInTheDocument();
    expect(screen.getByText("Bare")).toBeInTheDocument();
    expect(screen.getByText("no sprint records")).toBeInTheDocument();
  });
});
