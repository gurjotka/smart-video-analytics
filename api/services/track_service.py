import json

from shared.redis_client import get_redis_client
from api.repositories.track_repository import TrackRepository


class TrackService:

    def __init__(self):

        self.redis = get_redis_client()

        self.repository = TrackRepository()

    def get_live_tracks(self):

        keys = self.redis.keys("track:*")

        tracks = []

        for key in keys:

            value = self.redis.get(key)

            if value:

                tracks.append(
                    json.loads(value)
                )

        return tracks

    def get_history(
        self,
        limit=50,
        offset=0,
        camera_id=None,
        track_id=None,
        class_name=None,
    ):

        rows = self.repository.get_history(
            limit,
            offset,
            camera_id,
            track_id,
            class_name,
        )

        history = []

        for row in rows:

            history.append(
                {
                    "track_id": row.track_id,
                    "camera_id": row.camera_id,
                    "frame_number": row.frame_number,
                    "timestamp": row.timestamp,
                    "class_id": row.class_id,
                    "class_name": row.class_name,
                    "confidence": row.confidence,
                    "bbox": row.bbox,
                }
            )

        return history