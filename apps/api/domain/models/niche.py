from datetime import datetime

from pydantic import BaseModel, ConfigDict, Field

from apps.api.domain.enums.niche_status import NicheStatus


class NicheCreate(BaseModel):
    name: str = Field(min_length=2, max_length=120)
    description: str | None = Field(default=None, max_length=1000)
    score_monetization: float = Field(ge=0, le=10)
    score_content_frequency: float = Field(ge=0, le=10)
    score_competition: float = Field(ge=0, le=10)
    score_fit: float = Field(ge=0, le=10)


class NicheRead(BaseModel):
    id: int
    name: str
    description: str | None
    status: NicheStatus
    score_total: float
    score_monetization: float
    score_content_frequency: float
    score_competition: float
    score_fit: float
    created_at: datetime
    updated_at: datetime

    model_config = ConfigDict(from_attributes=True)


class NicheListItem(BaseModel):
    id: int
    name: str
    status: NicheStatus
    score_total: float

    model_config = ConfigDict(from_attributes=True)


class NicheRankingItem(BaseModel):
    id: int
    name: str
    score_total: float
    status: NicheStatus

    model_config = ConfigDict(from_attributes=True)
