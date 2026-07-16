from sqlalchemy import func, case

from shared.db import SessionLocal
from storage.entities import TrackedEvent


class CameraRepository:

    def __init__(self):
        self.db = SessionLocal()

    def get_all_cameras(self):

        return (
            self.db.query(
                TrackedEvent.camera_id,

                func.count(
                    TrackedEvent.id
                ).label("total_events"),

                func.sum(
                    case(
                        (TrackedEvent.class_name == "person", 1),
                        else_=0
                    )
                ).label("people_detected"),

                func.sum(
                    case(
                        (
                            TrackedEvent.class_name.in_(
                                ["car", "bus", "truck", "motorcycle"]
                            ),
                            1
                        ),
                        else_=0
                    )
                ).label("vehicles_detected"),

                func.avg(
                    TrackedEvent.confidence
                ).label("average_confidence")
            )
            .group_by(
                TrackedEvent.camera_id
            )
            .all()
        )