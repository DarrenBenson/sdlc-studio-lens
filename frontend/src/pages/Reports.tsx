/** Sprint timeline and one report page. */
import { useEffect, useState } from "react";
import { Link, useParams } from "react-router";

import { fetchCost, fetchDora, fetchQuality, fetchReport, fetchReports } from "../api/client.ts";
import type { CostView, DoraView, QualityView, ReportList, ReportPage } from "../api/client.ts";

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

function Analytics({ slug }: { slug: string }) {
  const [cost, setCost] = useState<CostView | null>(null);
  const [dora, setDora] = useState<DoraView | null>(null);
  const [quality, setQuality] = useState<QualityView | null>(null);

  useEffect(() => {
    let live = true;
    fetchCost(slug).then((data) => {
      if (live) setCost(data);
    }).catch(() => {});
    fetchDora(slug).then((data) => {
      if (live) setDora(data);
    }).catch(() => {});
    fetchQuality(slug).then((data) => {
      if (live) setQuality(data);
    }).catch(() => {});
    return () => {
      live = false;
    };
  }, [slug]);

  return (
    <div className="mt-8 space-y-6">
      <section>
        <h3 className="font-display text-lg text-text-primary">Cost</h3>
        {(cost?.sprints ?? []).map((sprint) => (
          <div key={sprint.report_id} className="mt-2 text-sm text-text-secondary">
            <p className="text-text-primary">{sprint.report_id}</p>
            {sprint.estimates.map((row) => (
              <p key={row.measure}>
                {row.measure}: {String(row.forecast)} forecast, {String(row.actual)} actual, {String(row.ratio)}
              </p>
            ))}
            {sprint.tokens_by_model.map((row) => (
              <p key={row.model}>
                {row.model}: {String(row.tokens)} tokens
              </p>
            ))}
            <p>
              Calibration: {String(sprint.calibration.tokens_per_point)} tokens per point,{" "}
              {String(sprint.calibration.minutes_per_point)} minutes per point
            </p>
            <p>Velocity: {String(sprint.velocity.points)} points delivered</p>
            <p>
              {sprint.money.source === "snapshot" ? "Pricing snapshot" : "Price table"}
              {sprint.money.as_of ? ` as of ${sprint.money.as_of}` : ""}. Money is an {sprint.money.label}.
            </p>
            {sprint.money.lines.map((line) => (
              <p key={line.model}>
                {line.model}: {line.unpriced ? "unpriced" : String(line.amount)}
              </p>
            ))}
          </div>
        ))}
      </section>
      <section>
        <h3 className="font-display text-lg text-text-primary">DORA</h3>
        {(dora?.projects ?? []).flatMap((project) =>
          project.sprints.flatMap((sprint) =>
            sprint.figures.map((figure) => (
              <p key={`${sprint.report_id}-${figure.key}`} className="mt-1 text-sm text-text-secondary">
                {figure.key}: {String(figure.display)}. Band {figure.band}. {figure.mapping}
              </p>
            )),
          ),
        )}
      </section>
      <section>
        <h3 className="font-display text-lg text-text-primary">Quality</h3>
        {(quality?.units ?? []).map((unit) => (
          <p key={unit.doc_id} className="mt-1 text-sm text-status-blocked">
            <Link to={`/projects/${slug}/documents/${unit.type}/${unit.doc_id}`}>{unit.doc_id}</Link>
            {unit.unverified ? " criterion not checked" : ""}
            {unit.same_person_review ? " reviewer is the author" : ""}
          </p>
        ))}
      </section>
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
      {slug && <Analytics slug={slug} />}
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
