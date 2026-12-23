"""Schéma des caractéristiques extraites par le LLM."""

from pydantic import BaseModel, ConfigDict, Field, field_validator

from app.rules import known_neighborhood


class HouseFeatures(BaseModel):
    """None = information absente de la description."""

    model_config = ConfigDict(extra="forbid")

    area_m2: float | None = Field(default=None, gt=0)
    bedrooms: int | None = Field(default=None, ge=0)
    bathrooms: int | None = Field(default=None, ge=0)
    age_years: float | None = Field(default=None, ge=0)
    distance_center_km: float | None = Field(default=None, ge=0)
    neighborhood: str | None = None

    @field_validator("neighborhood")
    @classmethod
    def check_neighborhood(cls, value):
        return known_neighborhood(value)
