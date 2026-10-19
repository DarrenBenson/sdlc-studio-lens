/**
 * Dashboard page component tests.
 * The portfolio replaced the aggregate project cards (CR-01M46BC2).
 */

import { render, screen, waitFor } from "@testing-library/react";
import { MemoryRouter } from "react-router";
import { describe, expect, it, vi } from "vitest";

import type { PortfolioTile } from "../../src/api/client.ts";

vi.mock("../../src/api/client.ts", () => ({
  fetchVocab: vi.fn(async () => ({ statuses: {}, terminal: {}, prefixes: {}, colours: { Done: "done" }, types: [], type_labels: {} })),
  fetchPortfolio: vi.fn(),
  fetchAggregateStats: vi.fn(),
  fetchProjects: vi.fn(),
  fetchProject: vi.fn(),
  createProject: vi.fn(),
  updateProject: vi.fn(),
  deleteProject: vi.fn(),
  triggerSync: vi.fn(),
  fetchDocuments: vi.fn(),
  fetchDocument: vi.fn(),
  fetchProjectStats: vi.fn(),
}));

const { fetchPortfolio } = await import("../../src/api/client.ts");
const mockFetchPortfolio = vi.mocked(fetchPortfolio);

const sampleTiles: PortfolioTile[] = [
  {
    slug: "project-alpha",
    name: "Project Alpha",
    tile: "sprint",
    last_run_id: "RUN-1",
    goal_verdict: "achieved",
    open_known_issues: 1,
    unsigned_reports: 0,
    skill_version: "6.1",
    schema_version: "3",
    last_synced_at: "2026-02-17T10:30:00Z",
  },
  {
    slug: "project-beta",
    name: "Project Beta",
    tile: "no sprint records",
    last_synced_at: null,
  },
];

async function renderDashboard() {
  const { Dashboard } = await import("../../src/pages/Dashboard.tsx");
  return render(
    <MemoryRouter>
      <Dashboard />
    </MemoryRouter>,
  );
}

describe("Dashboard project cards", () => {
  it("renders project names", async () => {
    mockFetchPortfolio.mockResolvedValue({ projects: sampleTiles });
    await renderDashboard();
    await waitFor(() => {
      expect(screen.getByText("Project Alpha")).toBeInTheDocument();
    });
    expect(screen.getByText("Project Beta")).toBeInTheDocument();
  });
});

describe("Dashboard card details", () => {
  it("shows the last sprint and a no-sprint-records tile", async () => {
    mockFetchPortfolio.mockResolvedValue({ projects: sampleTiles });
    await renderDashboard();
    await waitFor(() => {
      expect(screen.getByText(/RUN-1/)).toBeInTheDocument();
    });
    expect(screen.getByText("achieved")).toBeInTheDocument();
    expect(screen.getByText("no sprint records")).toBeInTheDocument();
  });
});

describe("Dashboard card navigation", () => {
  it("card links to project detail", async () => {
    mockFetchPortfolio.mockResolvedValue({ projects: sampleTiles });
    await renderDashboard();
    await waitFor(() => {
      expect(screen.getByText("Project Alpha")).toBeInTheDocument();
    });
    const link = screen.getByText("Project Alpha").closest("a");
    expect(link).toHaveAttribute("href", "/projects/project-alpha");
  });
});

describe("Dashboard empty state", () => {
  it("shows empty message and settings link", async () => {
    mockFetchPortfolio.mockResolvedValue({ projects: [] });
    await renderDashboard();
    await waitFor(() => {
      expect(screen.getByText(/no projects registered/i)).toBeInTheDocument();
    });
    const link = screen.getByRole("link", { name: /settings/i });
    expect(link).toHaveAttribute("href", "/settings");
  });
});

describe("Dashboard loading", () => {
  it("shows loading indicator", async () => {
    mockFetchPortfolio.mockReturnValue(new Promise(() => {}));
    await renderDashboard();
    expect(screen.getByText(/loading/i)).toBeInTheDocument();
  });
});

describe("Dashboard error", () => {
  it("shows error with retry button", async () => {
    mockFetchPortfolio.mockRejectedValue(new Error("Network error"));
    await renderDashboard();
    await waitFor(() => {
      expect(screen.getByText(/failed to load/i)).toBeInTheDocument();
    });
    expect(screen.getByRole("button", { name: /retry/i })).toBeInTheDocument();
  });
});
