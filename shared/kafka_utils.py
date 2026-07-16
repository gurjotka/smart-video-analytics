import json
from kafka import KafkaProducer, KafkaConsumer

from shared.config import KAFKA_BOOTSTRAP_SERVERS


def get_kafka_producer():

    producer = KafkaProducer(
        bootstrap_servers=KAFKA_BOOTSTRAP_SERVERS,
        value_serializer=lambda v: json.dumps(v).encode("utf-8")
    )

    return producer


def get_kafka_consumer(topic):
    consumer = KafkaConsumer(
        topic,
        bootstrap_servers=KAFKA_BOOTSTRAP_SERVERS,
        value_deserializer=lambda x: json.loads(
            x.decode("utf-8")
        ),
        auto_offset_reset="latest",
        enable_auto_commit=True,

    )

    return consumer