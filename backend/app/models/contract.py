from __future__ import annotations

import uuid
from datetime import datetime

from sqlalchemy import DateTime, Integer, String, Text
from sqlalchemy.dialects.postgresql import JSONB
from sqlalchemy import JSON
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.database import Base


def _json_type():
    from app.config import get_settings

    if get_settings().database_url.startswith("postgresql"):
        return JSONB()
    return JSON()


class Contract(Base):
    __tablename__ = "contracts"

    id: Mapped[str] = mapped_column(String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    filename: Mapped[str] = mapped_column(String(255), nullable=False)
    file_path: Mapped[str] = mapped_column(Text, nullable=False)
    file_type: Mapped[str] = mapped_column(String(10), nullable=False)
    contract_type: Mapped[str] = mapped_column(String(50), nullable=False)
    party_perspective: Mapped[str | None] = mapped_column(String(50), nullable=True)
    extracted_text: Mapped[str | None] = mapped_column(Text, nullable=True)
    classification_data: Mapped[dict | None] = mapped_column(_json_type(), nullable=True)
    status: Mapped[str] = mapped_column(String(20), default="uploaded")
    risk_score: Mapped[int | None] = mapped_column(Integer, nullable=True)
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)
    analyzed_at: Mapped[datetime | None] = mapped_column(DateTime, nullable=True)

    issues: Mapped[list["Issue"]] = relationship(
        "Issue", back_populates="contract", cascade="all, delete-orphan"
    )
    missing_clauses: Mapped[list["MissingClause"]] = relationship(
        "MissingClause", back_populates="contract", cascade="all, delete-orphan"
    )
