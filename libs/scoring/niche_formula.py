def calculate_niche_total(
    *,
    monetization: float,
    content_frequency: float,
    competition: float,
    fit: float,
) -> float:
    """
    Prosty wzór MVP:
    - wy¿sza monetyzacja, czêstotliwoœæ i dopasowanie zwiêkszaj¹ wynik,
    - ni¿sza konkurencja zwiêksza wynik (odwrócenie: 10 - competition).
    """
    weights = {
        "monetization": 0.35,
        "content_frequency": 0.25,
        "competition": 0.20,
        "fit": 0.20,
    }

    competition_inverted = 10 - competition

    total = (
        monetization * weights["monetization"]
        + content_frequency * weights["content_frequency"]
        + competition_inverted * weights["competition"]
        + fit * weights["fit"]
    )
    return round(total, 4)
