from fastapi import APIRouter

from api.services.analytics_service import AnalyticsService

router = APIRouter(
    prefix="/analytics",
    tags=["Analytics"]
)

service = AnalyticsService()


@router.get("/summary")
def analytics_summary():

    return service.get_summary()

@router.get("/cameras")
def camera_statistics():

    return service.get_camera_statistics()