import json

from shared.redis_client import get_redis_client
from api.repositories.analytics_repository import AnalyticsRepository
from datetime import datetime

class AnalyticsService:

    def __init__(self):

        self.redis = get_redis_client()

        self.repository = AnalyticsRepository()

    def get_summary(self):
        summary = self.repository.get_summary()

        summary["active_tracks"] = len(
            self.redis.keys("track:*")
        )

        summary["generated_at"] = datetime.utcnow().isoformat()

        return summary

    def get_camera_statistics(self):

        return self.repository.get_camera_statistics()