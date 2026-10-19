/** Sprint timeline and one report page. */
import { useEffect, useState } from "react";
import { Link, useParams } from "react-router";

import { fetchCost, fetchDora, fetchQuality, fetchReport, fetchReports } from "../api/client.ts";
import type { CostView, DoraView, QualityView, ReportList, ReportPage } from "../api/client.ts";
import { MetricLabel } from "../components/MetricLabel.tsx";
import { reportTableCsv } from "../lib/csv.ts";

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

  const sprints = cost?.sprints ?? [];
  const doraFigures = (dora?.projects ?? []).flatMap((project) =>
    project.sprints.flatMap((sprint) => sprint.figures),
  );
  const csv = reportTableCsv({
    estimates: sprints.flatMap((sprint) =>
      sprint.estimates.map((row) => ({
        measure: row.measure,
        forecast: String(row.forecast),
        actual: String(row.actual),
        ratio: String(row.ratio),
      })),
    ),
    tokensByModel: sprints.flatMap((sprint) =>
      sprint.tokens_by_model.map((row) => ({ model: row.model, tokens: String(row.tokens) })),
    ),
    tokensPerPoint: sprints.map((sprint) => String(sprint.calibration.tokens_per_point)).join("; "),
    minutesPerPoint: sprints
      .map((sprint) => String(sprint.calibration.minutes_per_point))
      .join("; "),
    pointsDelivered: sprints.map((sprint) => String(sprint.velocity.points)).join("; "),
    moneyLabel: sprints.map((sprint) => sprint.money.label).join("; "),
    moneyLines: sprints.flatMap((sprint) =>
      sprint.money.lines.map((line) => ({
        model: line.model,
        amount: line.unpriced ? "unpriced" : String(line.amount),
      })),
    ),
    dora: doraFigures.map((figure) => ({
      key: figure.key,
      display: String(figure.display),
      band: figure.band ?? "",
      mapping: figure.mapping ?? "",
    })),
    quality: (quality?.units ?? []).map((unit) => ({
      doc_id: unit.doc_id,
      note: [
        unit.unverified ? "criterion not checked" : "",
        unit.same_person_review ? "reviewer is the author" : "",
      ]
        .filter(Boolean)
        .join(" "),
    })),
  });

  return (
    <div className="print-table mt-8 space-y-6">
      <button
        type="button"
        className="text-sm text-accent"
        onClick={() => {
          const blob = new Blob([csv], { type: "text/csv" });
          const url = URL.createObjectURL(blob);
          const link = document.createElement("a");
          link.href = url;
          link.download = "sprint-figures.csv";
          link.click();
          URL.revokeObjectURL(url);
        }}
      >
        Export CSV
      </button>
      <section>
        <h3 className="font-display text-lg text-text-primary">Cost</h3>
        {(cost?.sprints ?? []).map((sprint) => (
          <div key={sprint.report_id} className="mt-2 text-sm text-text-secondary">
            <p className="text-text-primary">{sprint.report_id}</p>
            {sprint.estimates.map((row) => (
              <div key={row.measure}>
                <MetricLabel name={row.measure} />: {String(row.forecast)}{" "}
                <MetricLabel name="forecast" />, {String(row.actual)} <MetricLabel name="actual" />
                , {String(row.ratio)}
              </div>
            ))}
            {sprint.tokens_by_model.map((row) => (
              <div key={row.model}>
                {row.model}: {String(row.tokens)} <MetricLabel name="tokens" />
              </div>
            ))}
            <div>
              Calibration: {String(sprint.calibration.tokens_per_point)}{" "}
              <MetricLabel name="tokens per point" />,{" "}
              {String(sprint.calibration.minutes_per_point)}{" "}
              <MetricLabel name="minutes per point" />
            </div>
            <div>
              Velocity: {String(sprint.velocity.points)} <MetricLabel name="points delivered" />
            </div>
            <div>
              {sprint.money.source === "snapshot" ? "Pricing snapshot" : "Price table"}
              {sprint.money.as_of ? ` as of ${sprint.money.as_of}` : ""}.{" "}
              <MetricLabel name="Money" /> is an {sprint.money.label}.
            </div>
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
              <div key={`${sprint.report_id}-${figure.key}`} className="mt-1 text-sm text-text-secondary">
                <MetricLabel name={figure.key} />: {String(figure.display)}.{" "}
                <MetricLabel name="Band" /> {figure.band}. <MetricLabel name="mapping" />{" "}
                {figure.mapping}
              </div>
            )),
          ),
        )}
      </section>
      <section>
        <h3 className="font-display text-lg text-text-primary">Quality</h3>
        {(quality?.units ?? []).map((unit) => (
          <div key={unit.doc_id} className="mt-1 text-sm text-status-blocked">
            <Link to={`/projects/${slug}/documents/${unit.type}/${unit.doc_id}`}>{unit.doc_id}</Link>
            {unit.unverified ? <MetricLabel name="criterion not checked" /> : null}
            {unit.same_person_review ? <MetricLabel name="reviewer is the author" /> : null}
          </div>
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
