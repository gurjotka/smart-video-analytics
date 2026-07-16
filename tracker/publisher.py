from shared.kafka_utils import get_kafka_producer


class Publisher:

    def __init__(self):
        self.producer = get_kafka_producer()

    def publish(self, topic, message):

        self.producer.send(
            topic,
            value=message
        )

        self.producer.flush()