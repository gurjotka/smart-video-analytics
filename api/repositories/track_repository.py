from shared.db import SessionLocal
from storage.entities import TrackedEvent


class TrackRepository:

    def __init__(self):
        self.db = SessionLocal()

    def get_history(
        self,
        limit: int = 50,
        offset: int = 0,
        camera_id: int | None = None,
        track_id: int | None = None,
        class_name: str | None = None,
    ):

        query = self.db.query(TrackedEvent)

        if camera_id is not None:
            query = query.filter(
                TrackedEvent.camera_id == camera_id
            )

        if track_id is not None:
            query = query.filter(
                TrackedEvent.track_id == track_id
            )

        if class_name is not None:
            query = query.filter(
                TrackedEvent.class_name == class_name
            )

        query = query.order_by(
            TrackedEvent.frame_number.desc()
        )

        return (
            query
            .offset(offset)
            .limit(limit)
            .all()
        )