from storage.redis_repository import RedisRepository
from storage.postgres_repository import PostgresRepository


class StorageRepository:

    def __init__(self):
        self.redis = RedisRepository()
        self.postgres = PostgresRepository()

    def save(self, tracked_object):

        print(">>> Saving to Redis")

        self.redis.save(tracked_object)

        print(">>> Redis Success")

        print(">>> Saving to PostgreSQL")

        self.postgres.save(tracked_object)

        print(">>> PostgreSQL Success")