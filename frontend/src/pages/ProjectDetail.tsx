/** Project detail statistics page. */
import { useCallback, useEffect, useState } from "react";
import { Link, useNavigate, useParams } from "react-router";
import {
  Bar,
  BarChart,
  CartesianGrid,
  Cell,
  ResponsiveContainer,
  Tooltip,
  XAxis,
  YAxis,
} from "recharts";

import { fetchLessons, fetchProject, fetchProjectStats, fetchVocab } from "../api/client.ts";
import type { LessonsView } from "../api/client.ts";
import { ProgressRing } from "../components/ProgressRing.tsx";
import { StatsCard } from "../components/StatsCard.tsx";
import { ChartTooltip } from "../components/ChartTooltip.tsx";
import { CHART_THEME, STATUS_COLOURS } from "../lib/chartTheme.ts";
import type { Project, ProjectStats } from "../types/index.ts";

function Lessons({ slug }: { slug: string }) {
  const [lessons, setLessons] = useState<LessonsView | null>(null);

  useEffect(() => {
    let live = true;
    fetchLessons(slug)
      .then((data) => {
        if (live) setLessons(data);
      })
      .catch(() => {});
    return () => {
      live = false;
    };
  }, [slug]);

  if (!lessons) return null;
  return (
    <section className="mt-4 text-sm text-text-secondary">
      <h3 className="font-display text-lg text-text-primary">Lessons and decisions</h3>
      {lessons.decisions.map((row) => (
        <p key={row.id}>
          {row.id}: {row.status}
        </p>
      ))}
      {lessons.lessons.map((row) => (
        <div key={row.id} id={`lesson-${row.id}`}>
          <p>
            {row.id} ({row.state})
          </p>
          {row.hits.map((hit) =>
            hit.report_id ? (
              <Link key={hit.run} to={`/projects/${slug}/reports/${hit.report_id}`} className="text-accent">
                {hit.run}
              </Link>
            ) : (
              <span key={hit.run}>{hit.run}</span>
            ),
          )}
        </div>
      ))}
      {lessons.retros.map((retro) => (
        <p key={retro.doc_id}>
          <Link to={`/projects/${slug}/documents/retro/${retro.doc_id}`} className="text-accent">
            {retro.doc_id}
          </Link>
          {retro.try_links.map((link) => (
            <Link key={link.code} to={`/projects/${slug}#lesson-${link.lesson_id}`} className="ml-2 text-accent">
              {link.code}
            </Link>
          ))}
        </p>
      ))}
    </section>
  );
}

export function ProjectDetail() {
  const { slug } = useParams<{ slug: string }>();
  const navigate = useNavigate();
  const [stats, setStats] = useState<ProjectStats | null>(null);
  const [project, setProject] = useState<Project | null>(null);
  const [error, setError] = useState<string | null>(null);
  const [loading, setLoading] = useState(true);
  const [statusOrder, setStatusOrder] = useState<string[]>([]);

  useEffect(() => {
    let live = true;
    fetchVocab()
      .then((vocab) => {
        if (!live) return;
        const order = [...new Set(Object.values(vocab.statuses).flat())];
        setStatusOrder(["null", ...order]);
      })
      .catch(() => {
        /* chart order stays unsorted until the vocabulary responds */
      });
    return () => {
      live = false;
    };
  }, []);

  const load = useCallback(() => {
    if (!slug) return;
    setLoading(true);
    setError(null);
    Promise.all([fetchProjectStats(slug), fetchProject(slug)])
      .then(([statsData, projectData]) => {
        setStats(statsData);
        setProject(projectData);
      })
      .catch((e: Error) => setError(e.message))
      .finally(() => setLoading(false));
  }, [slug]);

  useEffect(() => {
    load();
  }, [load]);

  if (loading) {
    return <p className="p-6 text-text-secondary">Loading project stats...</p>;
  }

  if (error) {
    return (
      <div className="p-6">
        <p className="text-red-400 mb-4">Failed to load project: {error}</p>
        <button
          onClick={load}
          className="px-4 py-2 rounded-md bg-accent text-bg-base font-semibold"
        >
          Retry
        </button>
      </div>
    );
  }

  if (!stats) return null;

  const TYPE_ORDER = [
    "prd", "trd", "tsd", "personas", "epic", "story",
    "plan", "test-spec", "workflow", "bug", "other",
  ];
  const TYPE_LABELS: Record<string, string> = {
    prd: "PRD", trd: "TRD", tsd: "TSD",
    personas: "Personas", epic: "Epics", story: "Stories",
    plan: "Plans", "test-spec": "Test Specs", workflow: "Workflows",
    bug: "Bugs", other: "Other",
  };
  const typeData = Object.entries(stats.by_type)
    .map(([name, value]) => ({
      name,
      label: TYPE_LABELS[name] ?? name.charAt(0).toUpperCase() + name.slice(1),
      value,
    }))
    .sort((a, b) => {
      const ai = TYPE_ORDER.indexOf(a.name);
      const bi = TYPE_ORDER.indexOf(b.name);
      return (ai === -1 ? 999 : ai) - (bi === -1 ? 999 : bi);
    });

  // Normalise verbose statuses and merge terminal states into "Done"
  const mergedStatus: Record<string, number> = {};
  for (const [key, count] of Object.entries(stats.by_status)) {
    // Strip parenthesised detail, e.g. "Complete (81/88 ...)" → "Complete"
    const base = key.replace(/\s*\(.*\)$/, "");
    const normalised = base === "Complete" || base === "Done" ? "Done" : base;
    mergedStatus[normalised] = (mergedStatus[normalised] ?? 0) + count;
  }

  const statusData = Object.entries(mergedStatus)
    .map(([name, value]) => ({
      name,
      label: name === "null" ? "No Status" : name,
      value,
      fill: STATUS_COLOURS[name] ?? (name === "Done" ? STATUS_COLOURS["Done"] : CHART_THEME.text),
    }))
    .sort((a, b) => {
      const ai = statusOrder.indexOf(a.name);
      const bi = statusOrder.indexOf(b.name);
      return (ai === -1 ? 999 : ai) - (bi === -1 ? 999 : bi);
    });

  return (
    <div className="p-6 space-y-8">
      {/* Project header */}
      <div className="flex items-center gap-6">
        <ProgressRing
          percentage={stats.completion_percentage}
          size={120}
          strokeWidth={10}
          label="Story Completion"
        />
        <div>
          <h1 className="font-display text-2xl font-bold text-text-primary">
            {stats.name}
          </h1>
          <p className="text-sm text-text-tertiary mt-1">
            {stats.last_synced_at
              ? `Synced ${new Date(stats.last_synced_at).toLocaleString()}`
              : "Never synced"}
          </p>
          <p className="text-sm text-text-secondary mt-1">
            {stats.total_documents} documents
          </p>
          {project?.schema_version && (
            <p className="text-sm text-text-tertiary mt-1">
              Schema v{project.schema_version}
              {project.profile ? ` · ${project.profile}` : ""}
            </p>
          )}
          <div className="mt-2 flex gap-3">
            <Link
              to={`/projects/${slug}/documents`}
              className="text-sm text-accent hover:text-accent-hover"
            >
              Document List
            </Link>
            <Link
              to={`/projects/${slug}/tree`}
              className="text-sm text-accent hover:text-accent-hover"
            >
              Tree View
            </Link>
            <Link
              to={`/projects/${slug}/health-check`}
              className="text-sm text-accent hover:text-accent-hover"
            >
              Health Check
            </Link>
            <Link
              to={`/projects/${slug}/reports`}
              className="text-sm text-accent hover:text-accent-hover"
            >
              Sprints
            </Link>
          </div>
          {slug && <Lessons slug={slug} />}
        </div>
      </div>

      {/* Per-type stat cards */}
      <div className="grid grid-cols-2 md:grid-cols-4 lg:grid-cols-6 gap-4">
        {typeData.map((entry) => (
          <Link
            key={entry.name}
            to={`/projects/${slug}/documents?type=${entry.name}`}
            className="block"
          >
            <StatsCard
              count={entry.value}
              label={entry.label}
            />
          </Link>
        ))}
      </div>

      {/* Charts row */}
      <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">
        {/* Type distribution chart */}
        <div className="rounded-lg bg-bg-surface border border-border-default p-5">
          <h2 className="font-display text-lg text-text-primary mb-4">
            Document Types
          </h2>
          <ResponsiveContainer width="100%" height={250} className="cursor-pointer">
            <BarChart
              data={typeData}
              onClick={(state) => {
                if (state?.activeTooltipIndex != null) {
                  const entry = typeData[Number(state.activeTooltipIndex)];
                  if (entry) void navigate(`/projects/${slug}/documents?type=${entry.name}`);
                }
              }}
            >
              <CartesianGrid stroke={CHART_THEME.grid} />
              <XAxis dataKey="label" stroke={CHART_THEME.text} />
              <YAxis stroke={CHART_THEME.text} />
              <Tooltip content={<ChartTooltip />} cursor={{ fill: "rgba(163, 230, 53, 0.08)" }} />
              <Bar dataKey="value" fill={CHART_THEME.primary} name="Documents" />
            </BarChart>
          </ResponsiveContainer>
        </div>

        {/* Status breakdown chart */}
        <div className="rounded-lg bg-bg-surface border border-border-default p-5">
          <h2 className="font-display text-lg text-text-primary mb-4">
            Status Breakdown
          </h2>
          <ResponsiveContainer width="100%" height={250} className="cursor-pointer">
            <BarChart
              data={statusData}
              onClick={(state) => {
                if (state?.activeTooltipIndex != null) {
                  const entry = statusData[Number(state.activeTooltipIndex)];
                  if (entry)
                    void navigate(`/projects/${slug}/documents?status=${entry.name === "null" ? "none" : entry.name}`);
                }
              }}
            >
              <CartesianGrid stroke={CHART_THEME.grid} />
              <XAxis dataKey="label" stroke={CHART_THEME.text} />
              <YAxis stroke={CHART_THEME.text} />
              <Tooltip content={<ChartTooltip />} cursor={{ fill: "rgba(163, 230, 53, 0.08)" }} />
              <Bar dataKey="value" name="Documents">
                {statusData.map((entry) => (
                  <Cell key={entry.name} fill={entry.fill} />
                ))}
              </Bar>
            </BarChart>
          </ResponsiveContainer>
        </div>
      </div>
    </div>
  );
}
