"""GitHub App installation id on a project.

Revision ID: 017
Revises: 016
Create Date: 2026-10-19
"""

from collections.abc import Sequence

import sqlalchemy as sa
from alembic import op

revision: str = "017"
down_revision: str | None = "016"
branch_labels: str | Sequence[str] | None = None
depends_on: str | Sequence[str] | None = None


def upgrade() -> None:
    op.add_column("projects", sa.Column("installation_id", sa.Integer(), nullable=True))


def downgrade() -> None:
    op.drop_column("projects", "installation_id")
