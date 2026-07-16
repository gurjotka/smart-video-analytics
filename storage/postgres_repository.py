from storage.entities import TrackedEvent
from shared.db import SessionLocal


class PostgresRepository:

    def __init__(self):
        self.db = SessionLocal()

    def save(self, tracked_object):

        try:

            event = TrackedEvent(
                track_id=tracked_object.track_id,
                camera_id=tracked_object.camera_id,
                frame_number=tracked_object.frame_number,
                timestamp=tracked_object.timestamp,
                class_id=tracked_object.class_id,
                class_name=tracked_object.class_name,
                confidence=tracked_object.confidence,
                bbox=tracked_object.bbox,
            )

            self.db.add(event)
            self.db.commit()

        except Exception:
            self.db.rollback()
            raise