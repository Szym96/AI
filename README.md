# Instagram MVP - Sprint 1

Sprint 1 obejmuje wy³¹cznie fundament backendu i modu³ rankingu nisz:
- FastAPI + PostgreSQL,
- model danych `Niche`,
- scoring nisz,
- endpointy CRUD-lite dla nisz (bez modu³ów tematów, draftów i publikacji).

## Wymagania
- Python 3.12+
- Docker i Docker Compose

## Szybki start (Docker)
1. Skopiuj konfiguracjê œrodowiska:
   - `copy .env.example .env` (Windows)
2. Uruchom:
   - `docker compose up --build`
3. API bêdzie dostêpne pod:
   - `http://localhost:8000`
4. Dokumentacja OpenAPI:
   - `http://localhost:8000/docs`

## Migracje
W kontenerze API:
- `alembic -c apps/api/alembic.ini upgrade head`

## Uruchomienie lokalne bez Dockera
1. `python -m venv .venv`
2. `.venv\Scripts\activate`
3. `pip install -e .[dev]`
4. Upewnij siê, ¿e PostgreSQL dzia³a i `DATABASE_URL` wskazuje bazê.
5. `alembic -c apps/api/alembic.ini upgrade head`
6. `uvicorn apps.api.main:app --reload`

## Endpointy Sprint 1
- `POST /api/v1/niches` - dodanie niszy,
- `GET /api/v1/niches` - listowanie nisz,
- `GET /api/v1/niches/ranking` - ranking nisz po `score_total`,
- `POST /api/v1/niches/{niche_id}/activate` - ustawienie aktywnej niszy.

## Walidacja
- `pytest`
- `ruff check .`
- `black --check .`
