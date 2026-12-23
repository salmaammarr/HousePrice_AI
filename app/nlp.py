"""Extraction des caractéristiques d'un logement avec Qwen, via Ollama."""

import os

import requests

from app.schemas import HouseFeatures

OLLAMA_URL = os.getenv("OLLAMA_URL", "http://localhost:11434/api/chat")
OLLAMA_MODEL = os.getenv("OLLAMA_MODEL", "qwen2.5:3b")

SYSTEM_PROMPT = """Tu extrais les caractéristiques d'un logement décrit en français.
Réponds uniquement avec un objet JSON contenant ces champs :
area_m2, bedrooms, bathrooms, age_years, distance_center_km, neighborhood.
Mets null pour toute information absente. N'invente jamais une valeur."""


def extract_raw_features(message: str) -> str:
    """Appelle le LLM et renvoie sa réponse brute (texte JSON non vérifié)."""
    response = requests.post(
        OLLAMA_URL,
        json={
            "model": OLLAMA_MODEL,
            "messages": [
                {"role": "system", "content": SYSTEM_PROMPT},
                {"role": "user", "content": message},
            ],
            "format": HouseFeatures.model_json_schema(),
            "stream": False,
            "options": {"temperature": 0},
        },
        timeout=120,
    )
    response.raise_for_status()
    return response.json()["message"]["content"]


def extract_features(message: str) -> HouseFeatures:
    """Extrait puis valide : lève ValidationError si la réponse du LLM est incorrecte."""
    return HouseFeatures.model_validate_json(extract_raw_features(message))
