/** Sprint timeline and one report page. */
import { useEffect, useState } from "react";
import { Link, useParams } from "react-router";

import { fetchReport, fetchReports } from "../api/client.ts";
import type { ReportList, ReportPage } from "../api/client.ts";

function FigureList({ page }: { page: ReportPage }) {
  return (
    <div className="space-y-6">
      {page.badge && (
        <p className="inline-block rounded bg-status-draft/15 px-2 py-1 text-sm text-text-secondary">
          {page.badge}
        </p>
      )}
      <header>
        <h2 className="font-display text-xl font-semibold text-text-primary">
          {page.report_id}
        </h2>
        <p className="mt-2 text-text-primary">{page.goal}</p>
        {page.verdict && <p className="mt-1 text-sm text-text-secondary">{page.verdict}</p>}
        <p className="mt-2 text-sm text-text-secondary">
          Signed by {page.signoff.principal}. {page.signoff.fingerprint}.
        </p>
      </header>
      {page.sections.map((section) => (
        <section key={section.key ?? section.title}>
          <h3 className="font-display text-lg text-text-primary">{section.title}</h3>
          <ul className="mt-2 space-y-1">
            {section.figures.map((figure) => (
              <li key={figure.key ?? String(figure.value)} className="text-sm text-text-secondary">
                <span className="text-text-primary">{String(figure.value)}</span>
                {figure.label && <span className="ml-2">{figure.label}</span>}
              </li>
            ))}
          </ul>
        </section>
      ))}
    </div>
  );
}

export function Reports() {
  const { slug, reportId } = useParams<{ slug: string; reportId?: string }>();
  const [list, setList] = useState<ReportList | null>(null);
  const [page, setPage] = useState<ReportPage | null>(null);
  const [error, setError] = useState<string | null>(null);

  useEffect(() => {
    if (!slug) return;
    let live = true;
    setError(null);
    const load = reportId
      ? fetchReport(slug, reportId).then((report) => {
          if (live) setPage(report);
        })
      : fetchReports(slug).then((reports) => {
          if (live) setList(reports);
        });
    load.catch((err: unknown) => {
      if (live) setError(err instanceof Error ? err.message : "Could not load reports");
    });
    return () => {
      live = false;
    };
  }, [slug, reportId]);

  if (error) {
    return <p className="text-status-blocked">{error}</p>;
  }
  if (reportId) {
    if (!page) return <p className="text-text-secondary">Loading report…</p>;
    return (
      <div>
        <Link to={`/projects/${slug}/reports`} className="text-sm text-accent">
          All sprints
        </Link>
        <div className="mt-4">
          <FigureList page={page} />
        </div>
      </div>
    );
  }
  if (!list) return <p className="text-text-secondary">Loading sprints…</p>;
  return (
    <div>
      <h2 className="font-display text-xl font-semibold text-text-primary">Sprints</h2>
      <ul className="mt-4 space-y-3">
        {list.reports.map((report) => (
          <li key={report.report_id}>
            <Link
              to={`/projects/${slug}/reports/${report.report_id}`}
              className="text-accent hover:text-accent-hover"
            >
              {report.report_id}
            </Link>
            <p className="text-sm text-text-secondary">{report.goal}</p>
          </li>
        ))}
      </ul>
      {list.history.length > 0 && (
        <section className="mt-8">
          <h3 className="font-display text-lg text-text-primary">Earlier reports</h3>
          <ul className="mt-2 space-y-1">
            {list.history.map((report) => (
              <li key={report.report_id}>
                <Link
                  to={`/projects/${slug}/reports/${report.report_id}`}
                  className="text-sm text-text-secondary"
                >
                  {report.report_id}
                </Link>
              </li>
            ))}
          </ul>
        </section>
      )}
    </div>
  );
}
