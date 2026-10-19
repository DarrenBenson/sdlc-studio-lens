"""Viewer sessions for GitHub sign-in.

Revision ID: 016
Revises: 015
Create Date: 2026-10-19
"""

from collections.abc import Sequence

import sqlalchemy as sa
from alembic import op

revision: str = "016"
down_revision: str | None = "015"
branch_labels: str | Sequence[str] | None = None
depends_on: str | Sequence[str] | None = None


def upgrade() -> None:
    op.create_table(
        "viewer_sessions",
        sa.Column("id", sa.String(64), primary_key=True),
        sa.Column("login", sa.String(255), nullable=False),
        sa.Column("access_token", sa.Text(), nullable=True),
        sa.Column("expires_at", sa.DateTime(), nullable=False),
    )
    op.create_index("ix_viewer_sessions_login", "viewer_sessions", ["login"])


def downgrade() -> None:
    op.drop_index("ix_viewer_sessions_login", table_name="viewer_sessions")
    op.drop_table("viewer_sessions")
