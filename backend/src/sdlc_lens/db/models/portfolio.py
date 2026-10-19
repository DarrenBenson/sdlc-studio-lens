"""One portfolio tile per project, written at ingest and read without parsing records."""

from sqlalchemy import Boolean, ForeignKey, String, Text, false
from sqlalchemy.orm import Mapped, mapped_column

from sdlc_lens.db.models.base import Base


class PortfolioSummary(Base):
    __tablename__ = "portfolio_summaries"

    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    project_id: Mapped[int] = mapped_column(
        ForeignKey("projects.id", ondelete="CASCADE"), unique=True, nullable=False
    )
    has_sprint_records: Mapped[bool] = mapped_column(
        Boolean, nullable=False, default=False, server_default=false()
    )
    last_run_id: Mapped[str | None] = mapped_column(String(40), nullable=True)
    goal_verdict: Mapped[str | None] = mapped_column(Text, nullable=True)
    dora_headline: Mapped[str | None] = mapped_column(Text, nullable=True)
    dora_mapping: Mapped[str | None] = mapped_column(Text, nullable=True)
    open_known_issues: Mapped[int] = mapped_column(nullable=False, default=0)
    unsigned_reports: Mapped[int] = mapped_column(nullable=False, default=0)
    skill_version: Mapped[str | None] = mapped_column(String(40), nullable=True)
    schema_version: Mapped[str | None] = mapped_column(String(20), nullable=True)
