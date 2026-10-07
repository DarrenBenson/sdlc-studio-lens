/**
 * StatusBadge and TypeBadge component tests.
 *
 * Test cases: TC0136-TC0144 from TS0016.
 */

import { render, screen, waitFor } from "@testing-library/react";
import { describe, expect, it, vi } from "vitest";

import { StatusBadge } from "./StatusBadge.tsx";
import { TypeBadge } from "./TypeBadge.tsx";

vi.mock("../api/client.ts", () => ({
  fetchVocab: vi.fn(async () => ({
    statuses: { story: ["Done", "In Progress", "Draft", "Spent"] },
    terminal: {},
    prefixes: {},
    colours: {
      Done: "done",
      "In Progress": "progress",
      Draft: "draft",
      Blocked: "blocked",
      "Not Started": "draft",
      Review: "review",
      Ready: "ready",
      Planned: "planned",
      Complete: "done",
      Fixed: "done",
      Verified: "done",
      Accepted: "done",
      Proposed: "draft",
      Approved: "ready",
      inbox: "inbox",
      Rejected: "blocked",
      "Won't Implement": "blocked",
      Superseded: "draft",
      "In Review": "progress",
      Spent: "done",
    },
  })),
}));

// ---------------------------------------------------------------------------
// TC0136: StatusBadge renders "Done" with green colour
// ---------------------------------------------------------------------------

describe("TC0136: StatusBadge done colour", () => {
  it("displays Done text", () => {
    render(<StatusBadge status="Done" />);
    expect(screen.getByText("Done")).toBeInTheDocument();
  });

  it("has green colour class", async () => {
    render(<StatusBadge status="Done" />);
    await waitFor(() => {
      expect(screen.getByText("Done").className).toMatch(/done/i);
    });
  });
});

// ---------------------------------------------------------------------------
// TC0137: All 8 status colours render correctly
// ---------------------------------------------------------------------------

describe("TC0137: All status colours", () => {
  const cases: [string, RegExp][] = [
    ["Done", /done/i],
    ["In Progress", /progress/i],
    ["Draft", /draft/i],
    ["Blocked", /blocked/i],
    ["Not Started", /draft/i],
    ["Review", /review/i],
    ["Ready", /ready/i],
    ["Planned", /planned/i],
  ];

  it.each(cases)("renders %s with correct colour class", async (status, pattern) => {
    render(<StatusBadge status={status} />);
    await waitFor(() => {
      expect(screen.getByText(status).className).toMatch(pattern);
    });
  });
});

// ---------------------------------------------------------------------------
// TC0138: Unknown status shows grey fallback
// ---------------------------------------------------------------------------

describe("TC0138: Unknown status fallback", () => {
  it("displays the unknown status text", () => {
    render(<StatusBadge status="Custom Status" />);
    expect(screen.getByText("Custom Status")).toBeInTheDocument();
  });

  it("uses default/fallback colour class", () => {
    render(<StatusBadge status="Custom Status" />);
    const badge = screen.getByText("Custom Status");
    expect(badge.className).toMatch(/default/i);
  });
});

// ---------------------------------------------------------------------------
// TC0139: Null status renders "Unknown"
// ---------------------------------------------------------------------------

describe("TC0139: Null status", () => {
  it("shows Unknown for null", () => {
    render(<StatusBadge status={null} />);
    expect(screen.getByText("Unknown")).toBeInTheDocument();
  });

  it("shows Unknown for undefined", () => {
    render(<StatusBadge />);
    expect(screen.getByText("Unknown")).toBeInTheDocument();
  });
});

// ---------------------------------------------------------------------------
// TC0140: Status with whitespace is trimmed
// ---------------------------------------------------------------------------

describe("TC0140: Whitespace trimming", () => {
  it("trims whitespace from status", () => {
    render(<StatusBadge status="  Done  " />);
    expect(screen.getByText("Done")).toBeInTheDocument();
  });

  it("applies correct colour after trimming", async () => {
    render(<StatusBadge status="  Done  " />);
    await waitFor(() => {
      expect(screen.getByText("Done").className).toMatch(/done/i);
    });
  });
});

// ---------------------------------------------------------------------------
// TC0141: TypeBadge renders correct labels
// ---------------------------------------------------------------------------

describe("TC0141: TypeBadge labels", () => {
  const cases: [string, string][] = [
    ["epic", "Epic"],
    ["story", "Story"],
    ["bug", "Bug"],
    ["plan", "Plan"],
    ["test-spec", "Test Spec"],
    ["prd", "PRD"],
    ["trd", "TRD"],
    ["tsd", "TSD"],
    ["other", "Other"],
  ];

  it.each(cases)("renders %s as %s", (type, label) => {
    render(<TypeBadge type={type} />);
    expect(screen.getByText(label)).toBeInTheDocument();
  });
});

// ---------------------------------------------------------------------------
// TC0142: TypeBadge unknown type capitalised
// ---------------------------------------------------------------------------

describe("TC0142: Unknown type capitalised", () => {
  it("capitalises unknown type", () => {
    render(<TypeBadge type="workflow" />);
    expect(screen.getByText("Workflow")).toBeInTheDocument();
  });

  it("capitalises multi-word unknown type", () => {
    render(<TypeBadge type="custom-doc" />);
    expect(screen.getByText("Custom-doc")).toBeInTheDocument();
  });
});

// ---------------------------------------------------------------------------
// TC0143: TypeBadge null fallback
// ---------------------------------------------------------------------------

describe("TC0143: TypeBadge null", () => {
  it("shows Unknown for null type", () => {
    render(<TypeBadge type={null} />);
    expect(screen.getByText("Unknown")).toBeInTheDocument();
  });

  it("shows Unknown for undefined type", () => {
    render(<TypeBadge />);
    expect(screen.getByText("Unknown")).toBeInTheDocument();
  });
});

// ---------------------------------------------------------------------------
// TC0144: StatusBadge accessibility
// ---------------------------------------------------------------------------

describe("TC0144: Badge accessibility", () => {
  it("status text is visible and findable", () => {
    render(<StatusBadge status="Done" />);
    const badge = screen.getByText("Done");
    expect(badge).toBeVisible();
  });

  it("badge is not aria-hidden", () => {
    render(<StatusBadge status="In Progress" />);
    const badge = screen.getByText("In Progress");
    expect(badge).not.toHaveAttribute("aria-hidden", "true");
  });
});

// CR-01KX8Y0M: schema-v3 status vocabulary colours
describe("v3 status vocabulary", () => {
  const cases: [string, RegExp][] = [
    ["Complete", /done/i],
    ["Fixed", /done/i],
    ["Verified", /done/i],
    ["Accepted", /done/i],
    ["Proposed", /draft/i],
    ["Approved", /ready/i],
    ["inbox", /inbox/i],
    ["Rejected", /blocked/i],
    ["Won't Implement", /blocked/i],
    ["Superseded", /draft/i],
    ["In Review", /progress/i],
  ];
  it.each(cases)("colours %s", async (status, pattern) => {
    render(<StatusBadge status={status} />);
    await waitFor(() => {
      expect(screen.getByText(status).className).toMatch(pattern);
    });
  });
});

describe("every vocabulary status has a badge colour", () => {
  it("colours every status the vocabulary names", async () => {
    const { fetchVocab } = await import("../api/client.ts");
    const vocab = await fetchVocab();
    for (const status of Object.keys(vocab.colours)) {
      const { unmount } = render(<StatusBadge status={status} />);
      await waitFor(() => {
        expect(screen.getByText(status).className).not.toMatch(/default/i);
      });
      unmount();
    }
  });
});
