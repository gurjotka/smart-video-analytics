from sqlalchemy import func, case

from shared.db import SessionLocal
from storage.entities import TrackedEvent


class AnalyticsRepository:

    def __init__(self):
        self.db = SessionLocal()

    def get_summary(self):

        total_events = self.db.query(
            func.count(TrackedEvent.id)
        ).scalar()

        people_detected = self.db.query(
            func.count(TrackedEvent.id)
        ).filter(
            TrackedEvent.class_name == "person"
        ).scalar()

        vehicles_detected = self.db.query(
            func.count(TrackedEvent.id)
        ).filter(
            TrackedEvent.class_name.in_(
                ["car", "bus", "truck", "motorcycle"]
            )
        ).scalar()

        average_confidence = self.db.query(
            func.avg(TrackedEvent.confidence)
        ).scalar()

        active_cameras = self.db.query(
            func.count(
                func.distinct(
                    TrackedEvent.camera_id
                )
            )
        ).scalar()

        return {
            "total_events": total_events or 0,
            "people_detected": people_detected or 0,
            "vehicles_detected": vehicles_detected or 0,
            "average_confidence": round(
                average_confidence or 0,
                3
            ),
            "active_cameras": active_cameras or 0,
        }

    def get_camera_statistics(self):
        results = (
            self.db.query(
                TrackedEvent.camera_id,

                func.count(TrackedEvent.id).label("total_events"),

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
            .group_by(TrackedEvent.camera_id)
            .order_by(TrackedEvent.camera_id)
            .all()
        )

        cameras = []

        for row in results:
            cameras.append(
                {
                    "camera_id": row.camera_id,
                    "total_events": row.total_events,
                    "people_detected": row.people_detected,
                    "vehicles_detected": row.vehicles_detected,
                    "average_confidence": round(
                        float(row.average_confidence or 0),
                        3
                    )
                }
            )

        return cameras