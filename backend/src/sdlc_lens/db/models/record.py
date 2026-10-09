"""Structured records ingested beside the markdown, and the rows parsed out of them."""

from sqlalchemy import Boolean, ForeignKey, String, Text, UniqueConstraint
from sqlalchemy.orm import Mapped, mapped_column

from sdlc_lens.db.models.base import Base


class Record(Base):
    """One allow-listed file. ``raw_text`` is empty when a cap refused the parse."""

    __tablename__ = "records"
    __table_args__ = (UniqueConstraint("project_id", "file_path"),)

    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    project_id: Mapped[int] = mapped_column(ForeignKey("projects.id", ondelete="CASCADE"))
    file_path: Mapped[str] = mapped_column(Text, nullable=False)
    kind: Mapped[str] = mapped_column(String(20), nullable=False)
    schema_version: Mapped[int | None] = mapped_column(nullable=True)
    raw_text: Mapped[str | None] = mapped_column(Text, nullable=True)
    content_hash: Mapped[str] = mapped_column(String(64), nullable=False, default="")
    blob_sha: Mapped[str | None] = mapped_column(String(40), nullable=True)
    parser_epoch: Mapped[int] = mapped_column(nullable=False, default=0)
    capped: Mapped[bool] = mapped_column(Boolean, nullable=False, default=False)
    cap_reason: Mapped[str | None] = mapped_column(Text, nullable=True)


class ReportRow(Base):
    __tablename__ = "report_rows"

    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    record_id: Mapped[int] = mapped_column(
        ForeignKey("records.id", ondelete="CASCADE"), unique=True
    )
    report_id: Mapped[str | None] = mapped_column(String(40), nullable=True)
    run_id: Mapped[str | None] = mapped_column(String(40), nullable=True)
    retro_id: Mapped[str | None] = mapped_column(String(40), nullable=True)
    fingerprint: Mapped[str | None] = mapped_column(String(64), nullable=True)


class RunRow(Base):
    __tablename__ = "run_rows"

    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    record_id: Mapped[int] = mapped_column(
        ForeignKey("records.id", ondelete="CASCADE"), unique=True
    )
    run_id: Mapped[str | None] = mapped_column(String(40), nullable=True)
    outcome: Mapped[str | None] = mapped_column(String(40), nullable=True)


class LessonRow(Base):
    __tablename__ = "lesson_rows"

    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    record_id: Mapped[int] = mapped_column(ForeignKey("records.id", ondelete="CASCADE"))
    line_no: Mapped[int] = mapped_column(nullable=False)
    body: Mapped[str] = mapped_column(Text, nullable=False)


class EvidenceRow(Base):
    """One row of a tracked markdown table (verdicts, decisions, velocity, deploy log)."""

    __tablename__ = "evidence_rows"
    __table_args__ = (UniqueConstraint("project_id", "source_path", "kind", "row_key"),)

    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    project_id: Mapped[int] = mapped_column(ForeignKey("projects.id", ondelete="CASCADE"))
    source_path: Mapped[str] = mapped_column(Text, nullable=False)
    kind: Mapped[str] = mapped_column(String(20), nullable=False)
    row_key: Mapped[str] = mapped_column(String(200), nullable=False)
    payload: Mapped[str] = mapped_column(Text, nullable=False)
    retired: Mapped[bool] = mapped_column(Boolean, nullable=False, default=False)


class CriterionRow(Base):
    """One acceptance criterion and the Verified state the markdown records."""

    __tablename__ = "criterion_rows"
    __table_args__ = (UniqueConstraint("project_id", "source_path", "ac_id"),)

    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    project_id: Mapped[int] = mapped_column(ForeignKey("projects.id", ondelete="CASCADE"))
    source_path: Mapped[str] = mapped_column(Text, nullable=False)
    ac_id: Mapped[str] = mapped_column(String(40), nullable=False)
    verified_state: Mapped[str] = mapped_column(String(20), nullable=False, default="none")
    verified_on: Mapped[str | None] = mapped_column(String(40), nullable=True)


class ArtefactLink(Base):
    """A retro's link to its run, its report, or a unit in its batch."""

    __tablename__ = "artefact_links"
    __table_args__ = (UniqueConstraint("project_id", "source_path", "rel", "target"),)

    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    project_id: Mapped[int] = mapped_column(ForeignKey("projects.id", ondelete="CASCADE"))
    source_path: Mapped[str] = mapped_column(Text, nullable=False)
    rel: Mapped[str] = mapped_column(String(20), nullable=False)
    target: Mapped[str] = mapped_column(String(80), nullable=False)
