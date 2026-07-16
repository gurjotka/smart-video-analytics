from fastapi import APIRouter

from api.services.camera_service import CameraService

router = APIRouter(
    prefix="/cameras",
    tags=["Cameras"]
)

service = CameraService()


@router.get("/")
def get_cameras():

    return service.get_cameras()