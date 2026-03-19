from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from apps.api.application.services.niche_scoring_service import score_niche
from apps.api.core.db import get_db
from apps.api.domain.models.niche import (
    NicheCreate,
    NicheListItem,
    NicheRankingItem,
    NicheRead,
)
from apps.api.infrastructure.db.repositories.niche_repository import NicheRepository

router = APIRouter()


@router.post("", response_model=NicheRead, status_code=status.HTTP_201_CREATED)
def create_niche(payload: NicheCreate, db: Session = Depends(get_db)) -> NicheRead:
    repo = NicheRepository(db)
    scores = score_niche(
        monetization=payload.score_monetization,
        content_frequency=payload.score_content_frequency,
        competition=payload.score_competition,
        fit=payload.score_fit,
    )
    niche = repo.create(
        name=payload.name,
        description=payload.description,
        score_monetization=payload.score_monetization,
        score_content_frequency=payload.score_content_frequency,
        score_competition=payload.score_competition,
        score_fit=payload.score_fit,
        score_total=scores.total,
    )
    return NicheRead.model_validate(niche)


@router.get("", response_model=list[NicheListItem])
def list_niches(db: Session = Depends(get_db)) -> list[NicheListItem]:
    repo = NicheRepository(db)
    return [NicheListItem.model_validate(item) for item in repo.list_all()]


@router.get("/ranking", response_model=list[NicheRankingItem])
def niche_ranking(db: Session = Depends(get_db)) -> list[NicheRankingItem]:
    repo = NicheRepository(db)
    return [NicheRankingItem.model_validate(item) for item in repo.list_ranking()]


@router.post("/{niche_id}/activate", response_model=NicheRead)
def activate_niche(niche_id: int, db: Session = Depends(get_db)) -> NicheRead:
    repo = NicheRepository(db)
    niche = repo.activate(niche_id)
    if niche is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Niche not found")
    return NicheRead.model_validate(niche)
