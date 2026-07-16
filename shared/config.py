# This file loads values from .env

from dotenv import load_dotenv
import os

load_dotenv()

KAFKA_BOOTSTRAP_SERVERS = os.getenv(
    "KAFKA_BOOTSTRAP_SERVERS",
    "localhost:9092"
)

REDIS_HOST = os.getenv(
    "REDIS_HOST",
    "localhost"
)

REDIS_PORT = int(
    os.getenv("REDIS_PORT", 6379)
)

POSTGRES_HOST = os.getenv(
    "POSTGRES_HOST",
    "localhost"
)

POSTGRES_PORT = int(
    os.getenv("POSTGRES_PORT", 5432)
)

POSTGRES_DB = os.getenv(
    "POSTGRES_DB",
    "video_analytics"
)

POSTGRES_USER = os.getenv(
    "POSTGRES_USER",
    "admin"
)

POSTGRES_PASSWORD = os.getenv(
    "POSTGRES_PASSWORD",
    "password"
)