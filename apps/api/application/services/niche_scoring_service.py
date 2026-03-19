from dataclasses import dataclass

from libs.scoring.niche_formula import calculate_niche_total


@dataclass(frozen=True)
class NicheScoreResult:
    total: float


def score_niche(
    *,
    monetization: float,
    content_frequency: float,
    competition: float,
    fit: float,
) -> NicheScoreResult:
    total = calculate_niche_total(
        monetization=monetization,
        content_frequency=content_frequency,
        competition=competition,
        fit=fit,
    )
    return NicheScoreResult(total=total)
