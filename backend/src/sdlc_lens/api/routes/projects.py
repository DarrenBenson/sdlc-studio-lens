"""Project API routes."""

import math
from typing import Annotated

from fastapi import APIRouter, BackgroundTasks, Depends, Query, Request, Response, status
from fastapi.responses import JSONResponse
from sqlalchemy.ext.asyncio import AsyncSession

from sdlc_lens.api.deps import get_db
from sdlc_lens.api.schemas.documents import (
    DocumentDetail,
    DocumentListItem,
    DocumentRelationships,
    PaginatedDocuments,
    RelatedDocumentItem,
    SortField,
)
from sdlc_lens.api.schemas.github import (
    CredentialRequest,
    GitHubRepoItem,
    GitHubReposRequest,
    GitHubReposResponse,
    HasSdlcStudioRequest,
    HasSdlcStudioResponse,
)
from sdlc_lens.api.schemas.health_check import (
    AffectedDocumentSchema,
    HealthCheckResponse,
    HealthFindingSchema,
)
from sdlc_lens.api.schemas.projects import (
    ProjectCreate,
    ProjectResponse,
    ProjectUpdate,
    SyncTriggerResponse,
    mask_token,
)
from sdlc_lens.api.schemas.stats import ProjectStats
from sdlc_lens.services.documents import (
    DocumentNotFoundError,
    get_all_documents,
    get_document,
    get_related_documents,
    list_documents,
)
from sdlc_lens.services.github_connection import (
    ConnectionNotFoundError,
    resolve_connection_token,
)
from sdlc_lens.services.github_source import (
    AuthenticationError,
    GitHubSourceError,
    RateLimitError,
    list_repositories,
    repo_has_sdlc_studio,
)
from sdlc_lens.services.health_check import run_health_check
from sdlc_lens.services.project import (
    EmptySlugError,
    PathNotFoundError,
    ProjectNotFoundError,
    SlugConflictError,
    create_project,
    delete_project,
    get_document_count,
    get_project_by_slug,
    update_project,
)
from sdlc_lens.services.stats import get_project_stats
from sdlc_lens.services.sync import SyncInProgressError, run_sync_task, trigger_sync

router = APIRouter(prefix="/projects", tags=["projects"])

DbDep = Annotated[AsyncSession, Depends(get_db)]


async def _project_response(db: AsyncSession, project) -> ProjectResponse:
    """Build a ProjectResponse with computed document_count and masked token."""
    doc_count = await get_document_count(db, project.id)
    return ProjectResponse(
        slug=project.slug,
        name=project.name,
        sdlc_path=project.sdlc_path,
        source_type=project.source_type,
        repo_url=project.repo_url,
        repo_branch=project.repo_branch,
        repo_path=project.repo_path,
        masked_token=mask_token(project.access_token),
        connection_id=project.connection_id,
        sync_status=project.sync_status,
        sync_error=project.sync_error,
        schema_version=project.schema_version,
        profile=project.profile,
        last_synced_at=project.last_synced_at,
        # NOTE: this response is hand-built field by field, so a column added to the model
        # and to ProjectResponse is still INVISIBLE to the API until it is listed here -
        # it silently takes the schema default instead of the stored value. (auto_sync
        # read as False for every project until this line existed.)
        auto_sync=project.auto_sync,
        last_synced_commit_sha=project.last_synced_commit_sha,
        document_count=doc_count,
        created_at=project.created_at,
    )


@router.post("", status_code=status.HTTP_201_CREATED, response_model=ProjectResponse)
async def register_project(body: ProjectCreate, db: DbDep) -> ProjectResponse | JSONResponse:
    """Register a new sdlc-studio project."""
    try:
        project = await create_project(
            db,
            body.name,
            body.sdlc_path,
            source_type=body.source_type,
            repo_url=body.repo_url,
            repo_branch=body.repo_branch,
            repo_path=body.repo_path,
            access_token=body.access_token,
            connection_id=body.connection_id,
        )
    except ConnectionNotFoundError as exc:
        return JSONResponse(
            status_code=404,
            content={"error": {"code": "NOT_FOUND", "message": exc.message}},
        )
    except PathNotFoundError as exc:
        return JSONResponse(
            status_code=400,
            content={"error": {"code": "PATH_NOT_FOUND", "message": exc.message}},
        )
    except SlugConflictError as exc:
        return JSONResponse(
            status_code=409,
            content={"error": {"code": "CONFLICT", "message": exc.message}},
        )
    except EmptySlugError as exc:
        return JSONResponse(
            status_code=422,
            content={"error": {"code": "VALIDATION_ERROR", "message": exc.message}},
        )

    return await _project_response(db, project)


def _github_error_response(exc: GitHubSourceError) -> JSONResponse:
    """Map a GitHub source error to the canonical error response."""
    if isinstance(exc, RateLimitError):
        return JSONResponse(
            status_code=429,
            content={"error": {"code": "RATE_LIMITED", "message": exc.message}},
        )
    if isinstance(exc, AuthenticationError):
        return JSONResponse(
            status_code=401,
            content={"error": {"code": "AUTH_FAILED", "message": exc.message}},
        )
    return JSONResponse(
        status_code=502,
        content={"error": {"code": "GITHUB_ERROR", "message": exc.message}},
    )


async def _resolve_credential(
    db: AsyncSession, body: CredentialRequest
) -> tuple[str | None, JSONResponse | None]:
    """Resolve a browse request's credential to a usable token.

    Exactly one of ``access_token`` (a one-off browse) or ``connection_id`` (a
    stored connection, whose token is decrypted server-side) must be supplied.
    Returns ``(token, None)`` on success or ``(None, error_response)`` otherwise.
    """
    if not body.has_exactly_one_credential():
        return None, JSONResponse(
            status_code=400,
            content={
                "error": {
                    "code": "VALIDATION_ERROR",
                    "message": "Provide exactly one of 'access_token' or 'connection_id'",
                }
            },
        )

    if body.connection_id is None:
        return body.access_token, None

    try:
        return await resolve_connection_token(db, body.connection_id), None
    except ConnectionNotFoundError as exc:
        return None, JSONResponse(
            status_code=404,
            content={"error": {"code": "NOT_FOUND", "message": exc.message}},
        )
    except GitHubSourceError as exc:
        return None, _github_error_response(exc)


@router.post("/github/repos", response_model=GitHubReposResponse)
async def list_github_repositories(
    body: GitHubReposRequest,
    db: DbDep,
    search: str | None = Query(None),
) -> GitHubReposResponse | JSONResponse:
    """List the repositories the supplied credential can see.

    The credential is either a raw ``access_token`` or a ``connection_id`` naming
    a stored connection. Returns ALL visible repos (the user's own plus their
    orgs') without checking each for an sdlc-studio workspace - that per-repo flag
    is fetched lazily via the has-sdlc-studio endpoint, so a large account does
    not fan out into hundreds of Contents calls and exhaust the rate limit.
    Optional case-insensitive ``search`` filters by full_name / description
    server-side.
    """
    token, error = await _resolve_credential(db, body)
    if error is not None:
        return error

    try:
        repos = await list_repositories(token)
    except GitHubSourceError as exc:
        return _github_error_response(exc)

    term = (search if search is not None else body.search) or ""
    term = term.strip().lower()
    if term:
        repos = [
            r
            for r in repos
            if term in r["full_name"].lower() or term in (r.get("description") or "").lower()
        ]

    return GitHubReposResponse(repositories=[GitHubRepoItem(**r) for r in repos])


@router.post(
    "/github/repos/{owner}/{repo}/has-sdlc-studio",
    response_model=HasSdlcStudioResponse,
)
async def check_repo_has_sdlc_studio(
    owner: str,
    repo: str,
    body: HasSdlcStudioRequest,
    db: DbDep,
) -> HasSdlcStudioResponse | JSONResponse:
    """Lazy per-repo flag: does this repo already contain an sdlc-studio/ tree?

    A single cheap Contents call, invoked on demand for the rows the operator is
    actually looking at - never for every repo in the list. Takes the same
    credential forms as the listing endpoint.
    """
    token, error = await _resolve_credential(db, body)
    if error is not None:
        return error

    try:
        has = await repo_has_sdlc_studio(token, owner, repo, body.branch)
    except GitHubSourceError as exc:
        return _github_error_response(exc)
    return HasSdlcStudioResponse(has_sdlc_studio=has)


@router.get("", response_model=list[ProjectResponse])
async def list_all_projects(request: Request, db: DbDep) -> list[ProjectResponse]:
    """List the projects this viewer may read."""
    from sdlc_lens.services.access import visible_projects

    projects = await visible_projects(db, request.state.viewer)
    return [await _project_response(db, p) for p in projects]


@router.get("/{slug}", response_model=ProjectResponse)
async def get_project(slug: str, db: DbDep) -> ProjectResponse | JSONResponse:
    """Get a project by its slug."""
    try:
        project = await get_project_by_slug(db, slug)
    except ProjectNotFoundError as exc:
        return JSONResponse(
            status_code=404,
            content={"error": {"code": "NOT_FOUND", "message": exc.message}},
        )
    return await _project_response(db, project)


@router.get("/{slug}/stats", response_model=ProjectStats)
async def get_project_stats_endpoint(slug: str, db: DbDep) -> ProjectStats | JSONResponse:
    """Get statistics for a project."""
    try:
        project = await get_project_by_slug(db, slug)
    except ProjectNotFoundError as exc:
        return JSONResponse(
            status_code=404,
            content={"error": {"code": "NOT_FOUND", "message": exc.message}},
        )
    stats = await get_project_stats(db, project)
    return ProjectStats(**stats)


@router.get("/{slug}/quality", response_model=None)
async def project_quality(slug: str, db: DbDep) -> dict | JSONResponse:
    """Done units whose check or review does not support the finish. The sprint view."""
    from sdlc_lens.services.evidence import quality_index

    try:
        project = await get_project_by_slug(db, slug)
    except ProjectNotFoundError as exc:
        return JSONResponse(
            status_code=404,
            content={"error": {"code": "NOT_FOUND", "message": exc.message}},
        )
    units = [
        row
        for row in (await quality_index(db, project.id)).values()
        if row["unverified"] or row["same_person_review"]
    ]
    return {"units": units}


@router.get("/{slug}/lessons", response_model=None)
async def project_lessons(slug: str, db: DbDep) -> dict | JSONResponse:
    """Decisions, lesson classes and retro Try links, each hit pointed at its sprint."""
    from sdlc_lens.db.models.document import Document
    from sdlc_lens.db.models.record import EvidenceRow, ReportRow
    from sdlc_lens.services.evidence import decision_entries, lesson_entry, try_lesson_codes
    from sdlc_lens.services.records import lesson_lines

    try:
        project = await get_project_by_slug(db, slug)
    except ProjectNotFoundError as exc:
        return JSONResponse(
            status_code=404,
            content={"error": {"code": "NOT_FOUND", "message": exc.message}},
        )
    from sqlalchemy import select as sa_select

    from sdlc_lens.db.models.record import Record

    stored_reports = list(
        (
            await db.execute(
                sa_select(ReportRow)
                .join(Record, ReportRow.record_id == Record.id)
                .where(Record.project_id == project.id)
            )
        )
        .scalars()
        .all()
    )
    reports_by_run = {
        row.run_id: row.report_id for row in stored_reports if row.run_id and row.report_id
    }
    lessons = []
    for line in await lesson_lines(db, project.id):
        entry = lesson_entry(line, reports_by_run)
        if entry is not None:
            lessons.append(entry)
    payloads = list(
        (
            await db.execute(
                sa_select(EvidenceRow.payload).where(
                    EvidenceRow.project_id == project.id,
                    EvidenceRow.kind == "decision",
                    EvidenceRow.retired.is_(False),
                )
            )
        )
        .scalars()
        .all()
    )
    retros = []
    documents = list(
        (
            await db.execute(
                sa_select(Document).where(
                    Document.project_id == project.id,
                    Document.file_path.like("retros/%"),
                )
            )
        )
        .scalars()
        .all()
    )
    known = {entry["id"] for entry in lessons}
    for doc in documents:
        codes = [code for code in try_lesson_codes(doc.content) if code in known]
        if codes:
            retros.append(
                {
                    "doc_id": doc.doc_id,
                    "file_path": doc.file_path,
                    "try_links": [{"code": code, "lesson_id": code} for code in codes],
                }
            )
    return {"decisions": decision_entries(payloads), "lessons": lessons, "retros": retros}


@router.get("/{slug}/documents", response_model=PaginatedDocuments)
async def list_project_documents(
    slug: str,
    db: DbDep,
    type: str | None = Query(None),  # noqa: A002
    status_filter: str | None = Query(None, alias="status"),
    sort: SortField = Query(SortField.updated_at),
    order: str = Query("desc", pattern="^(asc|desc)$"),
    page: int = Query(1, ge=1),
    per_page: int = Query(50, ge=1),
    quality: str | None = Query(None),
) -> PaginatedDocuments | JSONResponse:
    """List documents for a project with filtering, sorting, and pagination."""
    try:
        project = await get_project_by_slug(db, slug)
    except ProjectNotFoundError as exc:
        return JSONResponse(
            status_code=404,
            content={"error": {"code": "NOT_FOUND", "message": exc.message}},
        )

    # Cap per_page at 100
    actual_per_page = min(per_page, 100)

    from sdlc_lens.services.evidence import quality_index

    flags = await quality_index(db, project.id)
    file_paths = None
    if quality == "unverified":
        file_paths = [row["file_path"] for row in flags.values() if row["unverified"]]

    docs, total = await list_documents(
        db,
        project.id,
        doc_type=type,
        status=status_filter,
        sort=sort.value,
        order=order,
        page=page,
        per_page=actual_per_page,
        file_paths=file_paths,
    )

    pages = math.ceil(total / actual_per_page) if total > 0 else 0

    from sdlc_lens.utils.sdlc_ids import norm_id

    items = []
    for doc in docs:
        flag = flags.get(norm_id(doc.doc_id)) or {}
        items.append(
            DocumentListItem(
                doc_id=doc.doc_id,
                type=doc.doc_type,
                title=doc.title,
                status=doc.status,
                owner=doc.owner,
                priority=doc.priority,
                story_points=doc.story_points,
                epic=doc.epic,
                story=doc.story,
                updated_at=doc.synced_at,
                unverified=bool(flag.get("unverified")),
                same_person_review=bool(flag.get("same_person_review")),
            )
        )

    return PaginatedDocuments(
        items=items,
        total=total,
        page=page,
        per_page=actual_per_page,
        pages=pages,
    )


@router.get("/{slug}/health-check", response_model=HealthCheckResponse)
async def get_health_check(slug: str, db: DbDep) -> HealthCheckResponse | JSONResponse:
    """Run a health check on a project's documentation."""
    try:
        project = await get_project_by_slug(db, slug)
    except ProjectNotFoundError as exc:
        return JSONResponse(
            status_code=404,
            content={"error": {"code": "NOT_FOUND", "message": exc.message}},
        )

    documents = await get_all_documents(db, project.id)
    result = run_health_check(documents, project_slug=slug, source_path=project.sdlc_path)

    return HealthCheckResponse(
        project_slug=result.project_slug,
        checked_at=result.checked_at,
        total_documents=result.total_documents,
        findings=[
            HealthFindingSchema(
                rule_id=f.rule_id,
                severity=f.severity,
                category=f.category,
                message=f.message,
                affected_documents=[
                    AffectedDocumentSchema(doc_id=ad.doc_id, doc_type=ad.doc_type, title=ad.title)
                    for ad in f.affected_documents
                ],
                suggested_fix=f.suggested_fix,
            )
            for f in result.findings
        ],
        summary=result.summary,
        score=result.score,
    )


@router.get(
    "/{slug}/documents/{doc_type}/{doc_id}/related",
    response_model=DocumentRelationships,
)
async def get_document_related(
    slug: str,
    doc_type: str,
    doc_id: str,
    db: DbDep,
) -> DocumentRelationships | JSONResponse:
    """Get parent chain and children for a document."""
    try:
        project = await get_project_by_slug(db, slug)
    except ProjectNotFoundError as exc:
        return JSONResponse(
            status_code=404,
            content={"error": {"code": "NOT_FOUND", "message": exc.message}},
        )

    try:
        doc = await get_document(db, project.id, doc_type, doc_id)
    except DocumentNotFoundError:
        return JSONResponse(
            status_code=404,
            content={
                "error": {
                    "code": "NOT_FOUND",
                    "message": f"Document not found: {doc_type}/{doc_id}",
                }
            },
        )

    parents, children, depends_on, dependents = await get_related_documents(db, project.id, doc)

    def _items(docs: list) -> list[RelatedDocumentItem]:
        return [
            RelatedDocumentItem(doc_id=d.doc_id, type=d.doc_type, title=d.title, status=d.status)
            for d in docs
        ]

    return DocumentRelationships(
        doc_id=doc.doc_id,
        type=doc.doc_type,
        title=doc.title,
        parents=_items(parents),
        children=_items(children),
        depends_on=_items(depends_on),
        dependents=_items(dependents),
    )


@router.get("/{slug}/documents/{doc_type}/{doc_id:path}", response_model=DocumentDetail)
async def get_document_detail(
    slug: str,
    doc_type: str,
    doc_id: str,
    db: DbDep,
) -> DocumentDetail | JSONResponse:
    """Get a single document by type and doc_id."""
    import json as json_mod

    try:
        project = await get_project_by_slug(db, slug)
    except ProjectNotFoundError as exc:
        return JSONResponse(
            status_code=404,
            content={"error": {"code": "NOT_FOUND", "message": exc.message}},
        )

    try:
        doc = await get_document(db, project.id, doc_type, doc_id)
    except DocumentNotFoundError as exc:
        return JSONResponse(
            status_code=404,
            content={"error": {"code": "NOT_FOUND", "message": exc.message}},
        )

    metadata = None
    if doc.metadata_json:
        metadata = json_mod.loads(doc.metadata_json)

    from sdlc_lens.services.evidence import quality_index
    from sdlc_lens.utils.sdlc_ids import norm_id

    flag = (await quality_index(db, project.id)).get(norm_id(doc.doc_id)) or {}
    return DocumentDetail(
        doc_id=doc.doc_id,
        type=doc.doc_type,
        title=doc.title,
        status=doc.status,
        owner=doc.owner,
        priority=doc.priority,
        story_points=doc.story_points,
        epic=doc.epic,
        story=doc.story,
        metadata=metadata,
        content=doc.content,
        file_path=doc.file_path,
        file_hash=doc.file_hash,
        synced_at=doc.synced_at,
        unverified=bool(flag.get("unverified")),
        same_person_review=bool(flag.get("same_person_review")),
    )


@router.put("/{slug}", response_model=ProjectResponse)
async def update_project_endpoint(
    slug: str, body: ProjectUpdate, db: DbDep
) -> ProjectResponse | JSONResponse:
    """Update a project's name and/or path."""
    try:
        project = await update_project(
            db,
            slug,
            name=body.name,
            sdlc_path=body.sdlc_path,
            source_type=body.source_type,
            repo_url=body.repo_url,
            repo_branch=body.repo_branch,
            repo_path=body.repo_path,
            access_token=body.access_token,
            connection_id=body.connection_id,
            auto_sync=body.auto_sync,
            clear_connection=body.clears_connection(),
            clear_access_token=body.clears_access_token(),
        )
    except (ProjectNotFoundError, ConnectionNotFoundError) as exc:
        return JSONResponse(
            status_code=404,
            content={"error": {"code": "NOT_FOUND", "message": exc.message}},
        )
    except PathNotFoundError as exc:
        return JSONResponse(
            status_code=400,
            content={"error": {"code": "PATH_NOT_FOUND", "message": exc.message}},
        )
    return await _project_response(db, project)


@router.delete("/{slug}", status_code=status.HTTP_204_NO_CONTENT, response_model=None)
async def delete_project_endpoint(slug: str, db: DbDep) -> Response | JSONResponse:
    """Delete a project and all its documents."""
    try:
        await delete_project(db, slug)
    except ProjectNotFoundError as exc:
        return JSONResponse(
            status_code=404,
            content={"error": {"code": "NOT_FOUND", "message": exc.message}},
        )
    return Response(status_code=status.HTTP_204_NO_CONTENT)


@router.post(
    "/{slug}/sync",
    status_code=status.HTTP_202_ACCEPTED,
    response_model=SyncTriggerResponse,
)
async def trigger_sync_endpoint(
    slug: str,
    request: Request,
    background_tasks: BackgroundTasks,
    db: DbDep,
) -> SyncTriggerResponse | JSONResponse:
    """Trigger a sync for a project. Returns 202 immediately."""
    try:
        project = await trigger_sync(db, slug)
    except ProjectNotFoundError as exc:
        return JSONResponse(
            status_code=404,
            content={"error": {"code": "NOT_FOUND", "message": exc.message}},
        )
    except SyncInProgressError as exc:
        return JSONResponse(
            status_code=409,
            content={"error": {"code": "SYNC_IN_PROGRESS", "message": exc.message}},
        )

    session_factory = request.app.state.session_factory
    background_tasks.add_task(run_sync_task, slug, session_factory)

    return SyncTriggerResponse(
        slug=project.slug,
        sync_status="syncing",
        message="Sync started",
    )
