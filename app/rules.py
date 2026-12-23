"""Règles métier de HousePrice AI : champs nécessaires et quartiers connus du modèle."""

REQUIRED_FIELDS = [
    "area_m2",
    "bedrooms",
    "bathrooms",
    "age_years",
    "distance_center_km",
    "neighborhood",
]

# A VERIFIER avec vos données : python -m app.check_neighborhoods
NEIGHBORHOODS = ["Ain Sebaa", "Centre", "Maarif", "Sidi Maarouf"]


def known_neighborhood(value: str | None) -> str | None:
    """Renvoie le nom exact du quartier, None s'il est absent, ValueError s'il est inconnu."""
    if value is None:
        return None
    for name in NEIGHBORHOODS:
        if name.casefold() == value.strip().casefold():
            return name
    raise ValueError(f"quartier inconnu du modèle : {value}")


def missing_fields(values: dict) -> list[str]:
    """Retourne les champs nécessaires dont la valeur est absente (None)."""
    return [name for name in REQUIRED_FIELDS if values.get(name) is None]
