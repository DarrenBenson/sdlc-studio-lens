/** Sync status state machine values. */
export type SyncStatus = "never_synced" | "syncing" | "synced" | "error";

/** Source type for project document origin. */
export type SourceType = "local" | "github";

/**
 * A stored GitHub connection (a named credential).
 *
 * The raw token is never returned by the API - only `masked_token`.
 */
export interface GitHubConnection {
  id: number;
  label: string;
  login: string;
  masked_token: string | null;
  created_at: string;
  last_validated_at: string | null;
}

/** Project as returned by GET /api/v1/projects. */
export interface Project {
  slug: string;
  name: string;
  sdlc_path: string | null;
  source_type: SourceType;
  repo_url: string | null;
  repo_branch: string;
  repo_path: string;
  masked_token: string | null;
  connection_id?: number | null;
  sync_status: SyncStatus;
  sync_error: string | null;
  schema_version?: string | null;
  profile?: string | null;
  last_synced_at: string | null;
  /** Whether this project keeps itself current by polling its branch head (CR-01KXCAZJ). */
  auto_sync: boolean;
  last_synced_commit_sha?: string | null;
  document_count: number;
  created_at: string;
}

/** Request body for POST /api/v1/projects. */
export interface ProjectCreate {
  name: string;
  source_type: SourceType;
  sdlc_path?: string;
  repo_url?: string;
  repo_branch?: string;
  repo_path?: string;
  access_token?: string;
  connection_id?: number;
}

/** Request body for PUT /api/v1/projects/{slug}. */
export interface ProjectUpdate {
  name?: string;
  sdlc_path?: string;
  source_type?: SourceType;
  repo_url?: string;
  repo_branch?: string;
  repo_path?: string;
  access_token?: string;
  connection_id?: number | null;
  /** Opt in to background freshness polling (CR-01KXCAZJ). */
  auto_sync?: boolean;
}

/** A repository returned by the GitHub repo selector. */
export interface GitHubRepoItem {
  full_name: string;
  owner: string;
  name: string;
  private: boolean;
  default_branch: string;
  description: string | null;
}

/**
 * A repository from the aggregate browse across every stored connection.
 *
 * It carries the connection that surfaced it, so picking a repo also picks the
 * credential the project binds to - the operator is never asked which token to
 * browse with.
 */
export interface AggregatedRepo extends GitHubRepoItem {
  connection_id: number;
  connection_label: string;
}

/** A stored connection that could not be listed during an aggregate browse. */
export interface DegradedConnection {
  connection_id: number;
  label: string;
  reason: string;
}

/** Response from GET /api/v1/connections/repos. */
export interface AggregatedRepoResponse {
  repos: AggregatedRepo[];
  degraded: DegradedConnection[];
}

/** Response from POST /api/v1/projects/{slug}/sync. */
export interface SyncTriggerResponse {
  slug: string;
  sync_status: string;
  message: string;
}

/** API error response shape. */
export interface ApiError {
  error: {
    code: string;
    message: string;
  };
}

/** Document list item (excludes content). */
export interface DocumentListItem {
  doc_id: string;
  type: string;
  title: string;
  status: string | null;
  owner: string | null;
  priority: string | null;
  story_points: number | null;
  epic: string | null;
  story: string | null;
  updated_at: string;
  unverified?: boolean;
  same_person_review?: boolean;
}

/** Paginated documents response. */
export interface PaginatedDocuments {
  items: DocumentListItem[];
  total: number;
  page: number;
  per_page: number;
  pages: number;
}

/** Per-project summary in aggregate stats. */
export interface ProjectSummary {
  slug: string;
  name: string;
  total_documents: number;
  completion_percentage: number;
  last_synced_at: string | null;
}

/** Per-project stats response. */
export interface ProjectStats {
  slug: string;
  name: string;
  total_documents: number;
  by_type: Record<string, number>;
  by_status: Record<string, number>;
  completion_percentage: number;
  last_synced_at: string | null;
}

/** Aggregate stats response. */
export interface AggregateStats {
  total_projects: number;
  total_documents: number;
  by_type: Record<string, number>;
  by_status: Record<string, number>;
  completion_percentage: number;
  projects: ProjectSummary[];
}

/** Full document detail response. */
export interface DocumentDetail {
  doc_id: string;
  type: string;
  title: string;
  status: string | null;
  owner: string | null;
  priority: string | null;
  story_points: number | null;
  epic: string | null;
  story: string | null;
  metadata: Record<string, string> | null;
  content: string;
  file_path: string;
  file_hash: string;
  synced_at: string;
  unverified?: boolean;
  same_person_review?: boolean;
}

/** A related document item (parent or child). */
export interface RelatedDocumentItem {
  doc_id: string;
  type: string;
  title: string;
  status: string | null;
}

/** Response from GET /projects/{slug}/documents/{type}/{docId}/related. */
export interface DocumentRelationships {
  doc_id: string;
  type: string;
  title: string;
  parents: RelatedDocumentItem[];
  children: RelatedDocumentItem[];
  depends_on?: RelatedDocumentItem[];
  dependents?: RelatedDocumentItem[];
}

/** A document affected by a health check finding. */
export interface AffectedDocument {
  doc_id: string;
  doc_type: string;
  title: string;
}

/** A single health check finding. */
export interface HealthFinding {
  rule_id: string;
  severity: "critical" | "high" | "medium" | "low";
  category: string;
  message: string;
  affected_documents: AffectedDocument[];
  suggested_fix: string;
}

/** Response from GET /api/v1/projects/{slug}/health-check. */
export interface HealthCheckResponse {
  project_slug: string;
  checked_at: string;
  total_documents: number;
  findings: HealthFinding[];
  summary: Record<string, number>;
  score: number;
}

/** Single search result item. */
export interface SearchResultItem {
  doc_id: string;
  type: string;
  title: string;
  project_slug: string;
  project_name: string;
  status: string | null;
  snippet: string;
  score: number;
}

/** Search response from GET /api/v1/search. */
export interface SearchResponse {
  items: SearchResultItem[];
  total: number;
  query: string;
  page: number;
  per_page: number;
}
