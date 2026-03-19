from datetime import datetime

from sqlalchemy import DateTime, Enum, Float, String, Text, func
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column

from apps.api.domain.enums.niche_status import NicheStatus


class Base(DeclarativeBase):
    pass


class NicheORM(Base):
    __tablename__ = "niches"

    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    name: Mapped[str] = mapped_column(String(120), nullable=False, unique=True)
    description: Mapped[str | None] = mapped_column(Text, nullable=True)
    status: Mapped[NicheStatus] = mapped_column(
        Enum(NicheStatus, name="niche_status"), nullable=False, default=NicheStatus.INACTIVE
    )
    score_total: Mapped[float] = mapped_column(Float, nullable=False)
    score_monetization: Mapped[float] = mapped_column(Float, nullable=False)
    score_content_frequency: Mapped[float] = mapped_column(Float, nullable=False)
    score_competition: Mapped[float] = mapped_column(Float, nullable=False)
    score_fit: Mapped[float] = mapped_column(Float, nullable=False)
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), nullable=False, server_default=func.now()
    )
    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), nullable=False, server_default=func.now(), onupdate=func.now()
    )
