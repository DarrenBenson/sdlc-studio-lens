"""Records beside the markdown, evidence rows, and sync notices.

Revision ID: 015
Revises: 014
Create Date: 2026-10-09
"""

from collections.abc import Sequence

import sqlalchemy as sa
from alembic import op

revision: str = "015"
down_revision: str | None = "014"
branch_labels: str | Sequence[str] | None = None
depends_on: str | Sequence[str] | None = None


def upgrade() -> None:
    op.add_column("projects", sa.Column("sync_notices", sa.Text(), nullable=True))
    op.create_table(
        "records",
        sa.Column("id", sa.Integer(), primary_key=True, autoincrement=True),
        sa.Column("project_id", sa.Integer(), sa.ForeignKey("projects.id", ondelete="CASCADE")),
        sa.Column("file_path", sa.Text(), nullable=False),
        sa.Column("kind", sa.String(20), nullable=False),
        sa.Column("schema_version", sa.Integer(), nullable=True),
        sa.Column("raw_text", sa.Text(), nullable=True),
        sa.Column("content_hash", sa.String(64), nullable=False, server_default=""),
        sa.Column("blob_sha", sa.String(40), nullable=True),
        sa.Column("parser_epoch", sa.Integer(), nullable=False, server_default="0"),
        sa.Column("capped", sa.Boolean(), nullable=False, server_default=sa.false()),
        sa.Column("cap_reason", sa.Text(), nullable=True),
        sa.UniqueConstraint("project_id", "file_path"),
    )
    op.create_table(
        "report_rows",
        sa.Column("id", sa.Integer(), primary_key=True, autoincrement=True),
        sa.Column("record_id", sa.Integer(), sa.ForeignKey("records.id", ondelete="CASCADE")),
        sa.Column("report_id", sa.String(40), nullable=True),
        sa.Column("run_id", sa.String(40), nullable=True),
        sa.Column("retro_id", sa.String(40), nullable=True),
        sa.Column("fingerprint", sa.String(64), nullable=True),
        sa.UniqueConstraint("record_id"),
    )
    op.create_table(
        "run_rows",
        sa.Column("id", sa.Integer(), primary_key=True, autoincrement=True),
        sa.Column("record_id", sa.Integer(), sa.ForeignKey("records.id", ondelete="CASCADE")),
        sa.Column("run_id", sa.String(40), nullable=True),
        sa.Column("outcome", sa.String(40), nullable=True),
        sa.UniqueConstraint("record_id"),
    )
    op.create_table(
        "lesson_rows",
        sa.Column("id", sa.Integer(), primary_key=True, autoincrement=True),
        sa.Column("record_id", sa.Integer(), sa.ForeignKey("records.id", ondelete="CASCADE")),
        sa.Column("line_no", sa.Integer(), nullable=False),
        sa.Column("body", sa.Text(), nullable=False),
    )
    op.create_table(
        "evidence_rows",
        sa.Column("id", sa.Integer(), primary_key=True, autoincrement=True),
        sa.Column("project_id", sa.Integer(), sa.ForeignKey("projects.id", ondelete="CASCADE")),
        sa.Column("source_path", sa.Text(), nullable=False),
        sa.Column("kind", sa.String(20), nullable=False),
        sa.Column("row_key", sa.String(200), nullable=False),
        sa.Column("payload", sa.Text(), nullable=False),
        sa.Column("retired", sa.Boolean(), nullable=False, server_default=sa.false()),
        sa.UniqueConstraint("project_id", "source_path", "kind", "row_key"),
    )
    op.create_table(
        "criterion_rows",
        sa.Column("id", sa.Integer(), primary_key=True, autoincrement=True),
        sa.Column("project_id", sa.Integer(), sa.ForeignKey("projects.id", ondelete="CASCADE")),
        sa.Column("source_path", sa.Text(), nullable=False),
        sa.Column("ac_id", sa.String(40), nullable=False),
        sa.Column("verified_state", sa.String(20), nullable=False, server_default="none"),
        sa.Column("verified_on", sa.String(40), nullable=True),
        sa.UniqueConstraint("project_id", "source_path", "ac_id"),
    )
    op.create_table(
        "artefact_links",
        sa.Column("id", sa.Integer(), primary_key=True, autoincrement=True),
        sa.Column("project_id", sa.Integer(), sa.ForeignKey("projects.id", ondelete="CASCADE")),
        sa.Column("source_path", sa.Text(), nullable=False),
        sa.Column("rel", sa.String(20), nullable=False),
        sa.Column("target", sa.String(80), nullable=False),
        sa.UniqueConstraint("project_id", "source_path", "rel", "target"),
    )
    op.execute(
        "CREATE VIRTUAL TABLE IF NOT EXISTS records_fts USING fts5(file_path, body)"
    )


def downgrade() -> None:
    op.execute("DROP TABLE IF EXISTS records_fts")
    op.drop_table("artefact_links")
    op.drop_table("criterion_rows")
    op.drop_table("evidence_rows")
    op.drop_table("lesson_rows")
    op.drop_table("run_rows")
    op.drop_table("report_rows")
    op.drop_table("records")
    op.drop_column("projects", "sync_notices")
