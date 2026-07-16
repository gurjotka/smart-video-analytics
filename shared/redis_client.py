import redis

from shared.config import (
    REDIS_HOST,
    REDIS_PORT
)

redis_client = redis.Redis(
    host=REDIS_HOST,
    port=REDIS_PORT,
    decode_responses=True
)

def get_redis_client():
    return redis_client