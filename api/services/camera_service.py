import json

from shared.redis_client import get_redis_client

from api.repositories.camera_repository import CameraRepository


class CameraService:

    def __init__(self):

        self.redis = get_redis_client()

        self.repository = CameraRepository()

    def get_cameras(self):

        cameras = []

        rows = self.repository.get_all_cameras()

        live_tracks = []

        for key in self.redis.keys("track:*"):

            value = self.redis.get(key)

            if value:

                live_tracks.append(
                    json.loads(value)
                )

        for row in rows:

            active_tracks = len([
                t
                for t in live_tracks
                if t["camera_id"] == row.camera_id
            ])

            cameras.append(
                {
                    "camera_id": row.camera_id,
                    "status": "ONLINE"
                    if active_tracks > 0
                    else "OFFLINE",

                    "active_tracks": active_tracks,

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