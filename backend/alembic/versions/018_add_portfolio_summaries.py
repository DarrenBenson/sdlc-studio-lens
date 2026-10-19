"""Portfolio summary rows, one per project.

Revision ID: 018
Revises: 017
Create Date: 2026-10-19
"""

from collections.abc import Sequence

import sqlalchemy as sa
from alembic import op

revision: str = "018"
down_revision: str | None = "017"
branch_labels: str | Sequence[str] | None = None
depends_on: str | Sequence[str] | None = None


def upgrade() -> None:
    op.create_table(
        "portfolio_summaries",
        sa.Column("id", sa.Integer(), primary_key=True, autoincrement=True),
        sa.Column("project_id", sa.Integer(), sa.ForeignKey("projects.id", ondelete="CASCADE")),
        sa.Column("has_sprint_records", sa.Boolean(), nullable=False, server_default=sa.false()),
        sa.Column("last_run_id", sa.String(40), nullable=True),
        sa.Column("goal_verdict", sa.Text(), nullable=True),
        sa.Column("dora_headline", sa.Text(), nullable=True),
        sa.Column("dora_mapping", sa.Text(), nullable=True),
        sa.Column("open_known_issues", sa.Integer(), nullable=False, server_default="0"),
        sa.Column("unsigned_reports", sa.Integer(), nullable=False, server_default="0"),
        sa.Column("skill_version", sa.String(40), nullable=True),
        sa.Column("schema_version", sa.String(20), nullable=True),
        sa.UniqueConstraint("project_id"),
    )


def downgrade() -> None:
    op.drop_table("portfolio_summaries")
