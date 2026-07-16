import json

from shared.redis_client import get_redis_client


class RedisRepository:

    def __init__(self):

        self.redis = get_redis_client()

    def save(self, tracked_object):

        key = f"track:{tracked_object.track_id}"

        self.redis.setex(
            key,
            300,
            json.dumps(
                tracked_object.model_dump()
            )
        )