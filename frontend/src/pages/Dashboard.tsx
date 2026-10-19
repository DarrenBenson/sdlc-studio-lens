/** Portfolio of the projects the signed-in viewer may read. */
import { useEffect, useState } from "react";
import { Link } from "react-router";

import { fetchPortfolio } from "../api/client.ts";
import type { PortfolioTile } from "../api/client.ts";
import { portfolioTableCsv } from "../lib/csv.ts";

export function Dashboard() {
  const [tiles, setTiles] = useState<PortfolioTile[] | null>(null);
  const [error, setError] = useState<string | null>(null);
  const [loading, setLoading] = useState(true);

  const load = () => {
    setLoading(true);
    setError(null);
    fetchPortfolio()
      .then((body) => setTiles(body.projects))
      .catch((e: Error) => setError(e.message))
      .finally(() => setLoading(false));
  };

  useEffect(() => {
    load();
  }, []);

  if (loading) {
    return <p className="p-6 text-text-secondary">Loading dashboard...</p>;
  }

  if (error) {
    return (
      <div className="p-6">
        <p className="text-red-400 mb-4">Failed to load dashboard: {error}</p>
        <button
          onClick={load}
          className="px-4 py-2 rounded-md bg-accent text-bg-base font-semibold"
        >
          Retry
        </button>
      </div>
    );
  }

  if (!tiles || tiles.length === 0) {
    return (
      <div className="p-6 text-center">
        <p className="text-text-secondary text-lg mb-4">No projects registered</p>
        <Link to="/settings" className="text-accent hover:text-accent-hover underline">
          Go to Settings to add a project
        </Link>
      </div>
    );
  }

  const csv = portfolioTableCsv(tiles);

  return (
    <div className="print-table p-6 space-y-6">
      <div className="flex items-center justify-between">
        <h2 className="font-display text-xl font-semibold text-text-primary">Portfolio</h2>
        <button
          type="button"
          className="text-sm text-accent"
          onClick={() => {
            const blob = new Blob([csv], { type: "text/csv" });
            const url = URL.createObjectURL(blob);
            const link = document.createElement("a");
            link.href = url;
            link.download = "portfolio.csv";
            link.click();
            URL.revokeObjectURL(url);
          }}
        >
          Export CSV
        </button>
      </div>
      <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
        {tiles.map((tile) => (
          <Link
            key={tile.slug}
            to={`/projects/${tile.slug}`}
            className="print-tile rounded-lg bg-bg-surface border border-border-default p-5 hover:border-accent transition-colors block"
          >
            <h3 className="font-display text-lg text-text-primary">{tile.name}</h3>
            {tile.tile === "no sprint records" ? (
              <p className="mt-3 text-sm text-text-secondary">no sprint records</p>
            ) : (
              <div className="mt-3 space-y-1 text-sm text-text-secondary">
                <p>Last sprint {tile.last_run_id}</p>
                <p>{tile.goal_verdict}</p>
                {tile.dora_headline && (
                  <p>
                    {tile.dora_headline}
                    {tile.dora_mapping ? ` (${tile.dora_mapping})` : ""}
                  </p>
                )}
                <p>Open known issues {tile.open_known_issues ?? 0}</p>
                <p>Unsigned reports {tile.unsigned_reports ?? 0}</p>
                <p>
                  Skill {tile.skill_version ?? "unknown"}, schema {tile.schema_version ?? "unknown"}
                </p>
              </div>
            )}
            <p className="mt-2 text-xs text-text-tertiary">
              {tile.last_synced_at ? `Synced ${tile.last_synced_at}` : "Never synced"}
            </p>
          </Link>
        ))}
      </div>
    </div>
  );
}
