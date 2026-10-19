"""A signed-in viewer's server-side session.

The cookie carries only the session id. The GitHub user token stays in this
row, so a response never has to repeat it.
"""

import datetime

from sqlalchemy import String, Text
from sqlalchemy.orm import Mapped, mapped_column

from sdlc_lens.db.models.base import Base


class ViewerSession(Base):
    __tablename__ = "viewer_sessions"

    id: Mapped[str] = mapped_column(String(64), primary_key=True)
    login: Mapped[str] = mapped_column(String(255), nullable=False, index=True)
    access_token: Mapped[str | None] = mapped_column(Text, nullable=True)
    expires_at: Mapped[datetime.datetime] = mapped_column(nullable=False)
