from apps.api.application.services.niche_scoring_service import score_niche
from libs.scoring.niche_formula import calculate_niche_total


def test_niche_score_prefers_higher_monetization_and_fit() -> None:
    low = score_niche(
        monetization=4,
        content_frequency=7,
        competition=5,
        fit=4,
    )
    high = score_niche(
        monetization=8,
        content_frequency=7,
        competition=5,
        fit=8,
    )

    assert high.total > low.total


def test_niche_score_penalizes_high_competition() -> None:
    low_competition = calculate_niche_total(
        monetization=7,
        content_frequency=7,
        competition=2,
        fit=7,
    )
    high_competition = calculate_niche_total(
        monetization=7,
        content_frequency=7,
        competition=9,
        fit=7,
    )

    assert low_competition > high_competition


def test_niche_score_rounding_is_stable() -> None:
    total = calculate_niche_total(
        monetization=7.3333,
        content_frequency=6.6666,
        competition=3.2222,
        fit=8.1111,
    )

    assert isinstance(total, float)
    assert round(total, 4) == total
