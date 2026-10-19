import type {
  AggregatedRepoResponse,
  AggregateStats,
  ApiError,
  DocumentDetail,
  DocumentListItem,
  DocumentRelationships,
  GitHubConnection,
  GitHubRepoItem,
  HealthCheckResponse,
  PaginatedDocuments,
  Project,
  ProjectCreate,
  ProjectStats,
  ProjectUpdate,
  SearchResponse,
  SyncTriggerResponse,
} from "../types/index.ts";

const BASE = "/api/v1";

/** Fetch all registered projects. */
export async function fetchProjects(): Promise<Project[]> {
  const res = await fetch(`${BASE}/projects`);
  if (!res.ok) {
    throw new Error(await extractErrorMessage(res));
  }
  return res.json() as Promise<Project[]>;
}

/** Fetch a single project by slug. */
export async function fetchProject(slug: string): Promise<Project> {
  const res = await fetch(`${BASE}/projects/${slug}`);
  if (!res.ok) {
    throw new Error(await extractErrorMessage(res));
  }
  return res.json() as Promise<Project>;
}

async function extractErrorMessage(res: Response): Promise<string> {
  try {
    const body = (await res.json()) as ApiError;
    return body.error.message;
  } catch {
    return `Request failed (${res.status})`;
  }
}

/** Register a new project. */
export async function createProject(data: ProjectCreate): Promise<Project> {
  const res = await fetch(`${BASE}/projects`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(data),
  });
  if (!res.ok) {
    throw new Error(await extractErrorMessage(res));
  }
  return res.json() as Promise<Project>;
}

/** Update a project by slug. */
export async function updateProject(
  slug: string,
  data: ProjectUpdate,
): Promise<Project> {
  const res = await fetch(`${BASE}/projects/${slug}`, {
    method: "PUT",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(data),
  });
  if (!res.ok) {
    throw new Error(await extractErrorMessage(res));
  }
  return res.json() as Promise<Project>;
}

/** Delete a project by slug. */
export async function deleteProject(slug: string): Promise<void> {
  const res = await fetch(`${BASE}/projects/${slug}`, { method: "DELETE" });
  if (!res.ok) {
    throw new Error(await extractErrorMessage(res));
  }
}

/** Fetch paginated documents for a project. */
export async function fetchDocuments(
  slug: string,
  params?: Record<string, string>,
): Promise<PaginatedDocuments> {
  const query = params ? `?${new URLSearchParams(params).toString()}` : "";
  const res = await fetch(`${BASE}/projects/${slug}/documents${query}`);
  if (!res.ok) {
    throw new Error(await extractErrorMessage(res));
  }
  return res.json() as Promise<PaginatedDocuments>;
}

/** Fetch ALL documents for a project (paginating automatically). */
export async function fetchAllDocuments(
  slug: string,
): Promise<DocumentListItem[]> {
  const allItems: DocumentListItem[] = [];
  let page = 1;
  let pages = 1;
  do {
    const data = await fetchDocuments(slug, {
      per_page: "100",
      page: String(page),
    });
    allItems.push(...data.items);
    pages = data.pages;
    page++;
  } while (page <= pages);
  return allItems;
}

/** Fetch a single document detail by type and doc_id. */
export async function fetchDocument(
  slug: string,
  type: string,
  docId: string,
): Promise<DocumentDetail> {
  const res = await fetch(`${BASE}/projects/${slug}/documents/${type}/${docId}`);
  if (!res.ok) {
    throw new Error(await extractErrorMessage(res));
  }
  return res.json() as Promise<DocumentDetail>;
}

/** Fetch related documents (parents and children) for a document. */
export async function fetchRelatedDocuments(
  slug: string,
  type: string,
  docId: string,
): Promise<DocumentRelationships> {
  const res = await fetch(
    `${BASE}/projects/${slug}/documents/${type}/${docId}/related`,
  );
  if (!res.ok) {
    throw new Error(await extractErrorMessage(res));
  }
  return res.json() as Promise<DocumentRelationships>;
}

/** Fetch aggregate stats across all projects. */
export async function fetchAggregateStats(): Promise<AggregateStats> {
  const res = await fetch(`${BASE}/stats`);
  if (!res.ok) {
    throw new Error(await extractErrorMessage(res));
  }
  return res.json() as Promise<AggregateStats>;
}

/** Fetch stats for a single project. */
export async function fetchProjectStats(
  slug: string,
): Promise<ProjectStats> {
  const res = await fetch(`${BASE}/projects/${slug}/stats`);
  if (!res.ok) {
    throw new Error(await extractErrorMessage(res));
  }
  return res.json() as Promise<ProjectStats>;
}

/** Trigger a sync for a project. */
export async function triggerSync(
  slug: string,
): Promise<SyncTriggerResponse> {
  const res = await fetch(`${BASE}/projects/${slug}/sync`, {
    method: "POST",
  });
  if (!res.ok) {
    throw new Error(await extractErrorMessage(res));
  }
  return res.json() as Promise<SyncTriggerResponse>;
}

/** Fetch health check for a project. */
export async function fetchHealthCheck(
  slug: string,
): Promise<HealthCheckResponse> {
  const res = await fetch(`${BASE}/projects/${slug}/health-check`);
  if (!res.ok) {
    throw new Error(await extractErrorMessage(res));
  }
  return res.json() as Promise<HealthCheckResponse>;
}

/** List the stored GitHub connections. */
export async function fetchConnections(): Promise<GitHubConnection[]> {
  const res = await fetch(`${BASE}/connections`);
  if (!res.ok) {
    throw new Error(await extractErrorMessage(res));
  }
  return res.json() as Promise<GitHubConnection[]>;
}

/**
 * Store a GitHub credential under a label.
 *
 * The raw token travels in the POST body once, on registration; the API never
 * returns it again (only `masked_token`).
 */
export async function createConnection(
  label: string,
  accessToken: string,
): Promise<GitHubConnection> {
  const res = await fetch(`${BASE}/connections`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ label, access_token: accessToken }),
  });
  if (!res.ok) {
    throw new Error(await extractErrorMessage(res));
  }
  return res.json() as Promise<GitHubConnection>;
}

/**
 * Replace a stored connection's token with a new one.
 *
 * The new token is validated against GitHub before it is stored, so a rejected
 * token leaves the old (still working) credential in place. Rotation works while
 * projects still use the connection - that is the point of storing it once.
 */
export async function rotateConnection(
  id: number,
  accessToken: string,
): Promise<GitHubConnection> {
  const res = await fetch(`${BASE}/connections/${id}`, {
    method: "PUT",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ access_token: accessToken }),
  });
  if (!res.ok) {
    throw new Error(await extractErrorMessage(res));
  }
  return res.json() as Promise<GitHubConnection>;
}

/** Re-check a stored connection against GitHub, refreshing last_validated_at. */
export async function validateConnection(
  id: number,
): Promise<GitHubConnection> {
  const res = await fetch(`${BASE}/connections/${id}/validate`, {
    method: "POST",
  });
  if (!res.ok) {
    throw new Error(await extractErrorMessage(res));
  }
  return res.json() as Promise<GitHubConnection>;
}

/** Delete a stored connection. Refused (409) while a project still uses it. */
export async function deleteConnection(id: number): Promise<void> {
  const res = await fetch(`${BASE}/connections/${id}`, { method: "DELETE" });
  if (!res.ok) {
    throw new Error(await extractErrorMessage(res));
  }
}

/**
 * List every repository visible to ANY stored connection, in one call.
 *
 * No credential is sent: the operator asks for their repositories, not for the
 * repositories of a token they had to choose first. Repos are de-duplicated by
 * full_name (first connection wins) and each carries the connection that
 * surfaced it - that is the connection the created project binds to.
 *
 * A connection the server could not list contributes no repos and appears in
 * `degraded`; it never fails the call. No connections at all yields two empty
 * arrays, not an error.
 */
export async function fetchAllConnectionRepos(): Promise<AggregatedRepoResponse> {
  const res = await fetch(`${BASE}/connections/repos`);
  if (!res.ok) {
    throw new Error(await extractErrorMessage(res));
  }
  return res.json() as Promise<AggregatedRepoResponse>;
}

/**
 * Credential for a GitHub browse call: either a raw one-off token, or a
 * reference to a stored connection. The API accepts exactly one of the two.
 */
export type GitHubCredential = string | { connectionId: number };

/** Turn a credential into the body fields the API expects. */
function credentialBody(credential: GitHubCredential): Record<string, unknown> {
  return typeof credential === "string"
    ? { access_token: credential }
    : { connection_id: credential.connectionId };
}

/**
 * List the GitHub repositories the supplied credential can see.
 *
 * The credential travels in the POST body, never in the URL. Returns ALL
 * visible repos; the sdlc-studio flag per repo is fetched lazily via
 * {@link checkRepoHasSdlcStudio}.
 */
export async function fetchGitHubRepos(
  credential: GitHubCredential,
  search?: string,
): Promise<GitHubRepoItem[]> {
  const res = await fetch(`${BASE}/projects/github/repos`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ ...credentialBody(credential), search }),
  });
  if (!res.ok) {
    throw new Error(await extractErrorMessage(res));
  }
  const data = (await res.json()) as { repositories: GitHubRepoItem[] };
  return data.repositories;
}

/**
 * Lazy per-repo flag: does this repo already contain an sdlc-studio/ workspace?
 *
 * Call this only for the rows the operator is actually viewing, not for every
 * repo in the list - that would exhaust the GitHub rate limit.
 */
export async function checkRepoHasSdlcStudio(
  owner: string,
  repo: string,
  credential: GitHubCredential,
  branch?: string,
): Promise<boolean> {
  const res = await fetch(
    `${BASE}/projects/github/repos/${owner}/${repo}/has-sdlc-studio`,
    {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ ...credentialBody(credential), branch }),
    },
  );
  if (!res.ok) {
    throw new Error(await extractErrorMessage(res));
  }
  const data = (await res.json()) as { has_sdlc_studio: boolean };
  return data.has_sdlc_studio;
}

export interface VocabResponse {
  statuses: Record<string, string[]>;
  terminal: Record<string, string[]>;
  prefixes: Record<string, string>;
  colours: Record<string, string>;
  types: string[];
  type_labels: Record<string, string>;
}

/** The one vocabulary. Badge colours, type lists and id prefixes come from here. */
export async function fetchVocab(): Promise<VocabResponse> {
  const res = await fetch(`${BASE}/vocab`);
  if (!res.ok) {
    throw new Error(await extractErrorMessage(res));
  }
  return res.json() as Promise<VocabResponse>;
}

export interface ReportFigure {
  key: string | null;
  value: unknown;
  source: string | null;
  label?: string;
}

export interface ReportSection {
  key: string | null;
  title: string;
  generic: boolean;
  figures: ReportFigure[];
  rows: ReportFigure[][];
}

export interface ReportPage {
  schema: number | null;
  badge: string | null;
  report_id: string | null;
  run_id: string | null;
  generated_at: string | null;
  goal: string;
  verdict: string;
  signoff: { principal: string; signed_at: string | null; fingerprint: string };
  sections: ReportSection[];
}

export interface ReportList {
  reports: ReportPage[];
  history: ReportPage[];
}

/** Latest signed report per run, with earlier reports kept as history. */
export async function fetchReports(slug: string): Promise<ReportList> {
  const res = await fetch(`${BASE}/projects/${slug}/reports`);
  if (!res.ok) {
    throw new Error(await extractErrorMessage(res));
  }
  return res.json() as Promise<ReportList>;
}

export interface CostSprint {
  report_id: string;
  generated_at: string | null;
  estimates: { measure: string; forecast: unknown; actual: unknown; ratio: unknown }[];
  tokens_by_model: { model: string; tokens: unknown }[];
  calibration: { tokens_per_point: unknown; minutes_per_point: unknown };
  velocity: { points: unknown };
  money: {
    label: string;
    source: string;
    as_of: string | null;
    lines: { model: string; amount: number | null; unpriced: boolean }[];
  };
}

export interface CostView {
  sprints: CostSprint[];
}

export interface PortfolioTile {
  slug: string;
  name: string;
  tile: string;
  last_run_id?: string;
  goal_verdict?: string;
  dora_headline?: string;
  dora_mapping?: string;
  open_known_issues?: number;
  unsigned_reports?: number;
  skill_version?: string | null;
  schema_version?: string | null;
  last_synced_at?: string | null;
}

export interface DoraFigure {
  key: string;
  display: unknown;
  band: string | null;
  mapping: string | null;
  not_measured: boolean;
}

export interface DoraView {
  comparative_scale: string | null;
  projects: { slug: string; sprints: { report_id: string; figures: DoraFigure[] }[] }[];
}

export interface QualityView {
  units: { doc_id: string; type: string; unverified: boolean; same_person_review: boolean }[];
}

export interface PriceTable {
  as_of: string;
  models: Record<string, number>;
  label: string;
}

export interface LessonsView {
  decisions: { id: string; status: string | null }[];
  lessons: { id: string; state: string | null; hits: { run: string; report_id: string | null }[] }[];
  retros: { doc_id: string; try_links: { code: string; lesson_id: string }[] }[];
}

/** Portfolio tiles copied from summary rows, scoped to the signed-in viewer. */
export async function fetchPortfolio(): Promise<{ projects: PortfolioTile[] }> {
  const res = await fetch(`${BASE}/portfolio`);
  if (!res.ok) {
    throw new Error(await extractErrorMessage(res));
  }
  return res.json() as Promise<{ projects: PortfolioTile[] }>;
}

/** Forecast, calibration and labelled money copied from signed reports. */
export async function fetchCost(slug: string): Promise<CostView> {
  const res = await fetch(`${BASE}/projects/${slug}/cost`);
  if (!res.ok) {
    throw new Error(await extractErrorMessage(res));
  }
  return res.json() as Promise<CostView>;
}

/** DORA figures for one project, each with its band and mapping. */
export async function fetchDora(slug: string): Promise<DoraView> {
  const res = await fetch(`${BASE}/projects/${slug}/dora`);
  if (!res.ok) {
    throw new Error(await extractErrorMessage(res));
  }
  return res.json() as Promise<DoraView>;
}

/** Done units whose evidence does not support the finish. */
export async function fetchQuality(slug: string): Promise<QualityView> {
  const res = await fetch(`${BASE}/projects/${slug}/quality`);
  if (!res.ok) {
    throw new Error(await extractErrorMessage(res));
  }
  return res.json() as Promise<QualityView>;
}

/** Decisions, lesson classes and retro links. */
export async function fetchLessons(slug: string): Promise<LessonsView> {
  const res = await fetch(`${BASE}/projects/${slug}/lessons`);
  if (!res.ok) {
    throw new Error(await extractErrorMessage(res));
  }
  return res.json() as Promise<LessonsView>;
}

/** The admin token price table. */
export async function fetchPriceTable(): Promise<PriceTable> {
  const res = await fetch(`${BASE}/price-table`);
  if (!res.ok) {
    throw new Error(await extractErrorMessage(res));
  }
  return res.json() as Promise<PriceTable>;
}

/** Replace the admin token price table. */
export async function savePriceTable(body: { as_of: string; models: Record<string, number> }): Promise<PriceTable> {
  const res = await fetch(`${BASE}/price-table`, {
    method: "PUT",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(body),
  });
  if (!res.ok) {
    throw new Error(await extractErrorMessage(res));
  }
  return res.json() as Promise<PriceTable>;
}

/** One sprint report page. */
export async function fetchReport(slug: string, reportId: string): Promise<ReportPage> {
  const res = await fetch(`${BASE}/projects/${slug}/reports/${reportId}`);
  if (!res.ok) {
    throw new Error(await extractErrorMessage(res));
  }
  return res.json() as Promise<ReportPage>;
}

/** Search documents by query. */
export async function fetchSearchResults(
  params: Record<string, string>,
): Promise<SearchResponse> {
  const query = new URLSearchParams(params).toString();
  const res = await fetch(`${BASE}/search?${query}`);
  if (!res.ok) {
    throw new Error(await extractErrorMessage(res));
  }
  return res.json() as Promise<SearchResponse>;
}
