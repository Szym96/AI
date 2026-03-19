from fastapi import APIRouter

from apps.api.api.v1.endpoints.niches import router as niches_router

router = APIRouter()
router.include_router(niches_router, prefix="/niches", tags=["niches"])
