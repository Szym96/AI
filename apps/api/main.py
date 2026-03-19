from fastapi import FastAPI

from apps.api.api.v1.router import router as v1_router
from apps.api.core.config import settings

app = FastAPI(title=settings.app_name)
app.include_router(v1_router, prefix="/api/v1")


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}
