from shared.constants import TRACKED_OBJECTS_TOPIC
from shared.kafka_utils import get_kafka_consumer
from shared.logger import get_logger

from storage.models import TrackedObjectMessage
from storage.repository import StorageRepository


class StorageService:

    def __init__(self):

        self.logger = get_logger("StorageService")

        self.consumer = get_kafka_consumer(
            TRACKED_OBJECTS_TOPIC
        )

        self.repository = StorageRepository()

    def start(self):

        self.logger.info("Storage Service Started")

        try:

            for message in self.consumer:

                try:

                    data = message.value

                    print("Received:", data)

                    tracked_message = TrackedObjectMessage(**data)

                    print("Parsed:", tracked_message)

                    for tracked_object in tracked_message.tracked_objects:

                        self.repository.save(tracked_object)

                    self.logger.info(
                        f"Frame {tracked_message.frame_number} | "
                        f"Saved {len(tracked_message.tracked_objects)} objects"
                    )

                except Exception as e:

                    self.logger.exception(
                        f"Failed processing message: {e}"
                    )

        except KeyboardInterrupt:

            self.logger.info(
                "Stopping Storage Service..."
            )