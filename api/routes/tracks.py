from fastapi import APIRouter

from api.services.track_service import TrackService

from typing import Optional

router = APIRouter(
    prefix="/tracks",
    tags=["Tracks"]
)

service = TrackService()


@router.get("/live")
def get_live_tracks():

    return service.get_live_tracks()


@router.get("/history")
def get_history(
    limit: int = 50,
    offset: int = 0,
    camera_id: Optional[int] = None,
    track_id: Optional[int] = None,
    class_name: Optional[str] = None,
):

    return service.get_history(
        limit,
        offset,
        camera_id,
        track_id,
        class_name,
    )