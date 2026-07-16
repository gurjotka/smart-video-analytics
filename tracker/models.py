from pydantic import BaseModel


class Detection(BaseModel):
    class_id: int
    class_name: str
    confidence: float
    bbox: list[float]


class DetectionMessage(BaseModel):
    camera_id: int
    frame_number: int
    timestamp: float
    detections: list[Detection]


class TrackedObject(BaseModel):
    track_id: int
    camera_id: int
    frame_number: int
    timestamp: float
    class_id: int
    class_name: str
    confidence: float
    bbox: list[float]