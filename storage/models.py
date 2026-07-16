from pydantic import BaseModel


class TrackedObject(BaseModel):
    track_id: int | None
    camera_id: int
    frame_number: int
    timestamp: float
    class_id: int
    class_name: str
    confidence: float
    bbox: list[float]


class TrackedObjectMessage(BaseModel):
    camera_id: int
    frame_number: int
    timestamp: float
    tracked_objects: list[TrackedObject]