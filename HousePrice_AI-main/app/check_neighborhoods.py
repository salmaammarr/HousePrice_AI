"""Compare NEIGHBORHOODS (app/rules.py) aux quartiers réellement appris par le modèle."""

import os

import joblib

from app.rules import NEIGHBORHOODS


def find_categories(step) -> set[str]:
    """Cherche dans le pipeline scikit-learn les catégories de l'encodeur des quartiers."""
    if hasattr(step, "categories_"):
        return {str(c) for values in step.categories_ for c in values if isinstance(c, str)}
    children = []
    if hasattr(step, "named_steps"):
        children = list(step.named_steps.values())
    elif hasattr(step, "named_transformers_"):
        children = list(step.named_transformers_.values())
    elif hasattr(step, "best_estimator_"):
        children = [step.best_estimator_]
    return set().union(*(find_categories(child) for child in children))


if __name__ == "__main__":
    model = joblib.load(os.getenv("MODEL_PATH", "models/model.joblib"))
    learned = find_categories(model)
    if not learned:
        raise SystemExit("Encodeur introuvable : vérifiez la colonne neighborhood de vos données.")
    print("Quartiers du modèle :", sorted(learned))
    print("A ajouter dans rules.py :", sorted(learned - set(NEIGHBORHOODS)))
    print("A retirer de rules.py   :", sorted(set(NEIGHBORHOODS) - learned))
