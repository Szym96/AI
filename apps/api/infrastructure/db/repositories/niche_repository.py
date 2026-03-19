from sqlalchemy import desc, select, update
from sqlalchemy.orm import Session

from apps.api.domain.enums.niche_status import NicheStatus
from apps.api.infrastructure.db.models import NicheORM


class NicheRepository:
    def __init__(self, db: Session) -> None:
        self.db = db

    def create(
        self,
        *,
        name: str,
        description: str | None,
        score_total: float,
        score_monetization: float,
        score_content_frequency: float,
        score_competition: float,
        score_fit: float,
    ) -> NicheORM:
        niche = NicheORM(
            name=name,
            description=description,
            status=NicheStatus.INACTIVE,
            score_total=score_total,
            score_monetization=score_monetization,
            score_content_frequency=score_content_frequency,
            score_competition=score_competition,
            score_fit=score_fit,
        )
        self.db.add(niche)
        self.db.commit()
        self.db.refresh(niche)
        return niche

    def list_all(self) -> list[NicheORM]:
        query = select(NicheORM).order_by(desc(NicheORM.created_at))
        return list(self.db.scalars(query).all())

    def list_ranking(self) -> list[NicheORM]:
        query = select(NicheORM).order_by(desc(NicheORM.score_total), NicheORM.name)
        return list(self.db.scalars(query).all())

    def activate(self, niche_id: int) -> NicheORM | None:
        niche = self.db.get(NicheORM, niche_id)
        if niche is None:
            return None

        self.db.execute(update(NicheORM).values(status=NicheStatus.INACTIVE))
        niche.status = NicheStatus.ACTIVE
        self.db.commit()
        self.db.refresh(niche)
        return niche
