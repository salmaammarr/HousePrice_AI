# HousePrice_AI

Une description en français, un prix estimé en MAD : Qwen (Ollama) extrait les caractéristiques, Pydantic les vérifie, un modèle scikit-learn estime le prix.

`models/model.joblib` est un modèle de démonstration entraîné sur des données inventées : ses prix n'ont aucune valeur réelle.

## Contrôles

```
pip install -r requirements-ci.txt
ruff check app tests
python -m pytest -v
```

## Évaluation de Qwen (Ollama doit tourner)

```
python -m app.evaluate
```

## API

```
pip install -r requirements-api.txt
uvicorn app.api:app --port 8000
```
