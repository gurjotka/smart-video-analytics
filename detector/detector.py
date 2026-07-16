import json

from detector.decoder import decode_frame
from detector.inference import detect
from shared.logger import get_logger
from shared.kafka_utils import (
    get_kafka_consumer,
    get_kafka_producer
)
from shared.constants import DETECTIONS_TOPIC, VIDEO_FRAMES_TOPIC


logger = get_logger("Detector")

logger.info("Starting Detector Service")

consumer = get_kafka_consumer(VIDEO_FRAMES_TOPIC)

producer = get_kafka_producer()

print("Waiting for frames...")

for message in consumer:

    try:

        data = message.value

        camera_id = data["camera_id"]

        frame_number = data.get("frame_number")

        timestamp = data.get("timestamp")

        encoded_frame = data["frame"]

        frame = decode_frame(encoded_frame)

        detections = detect(frame)

        output = {

            "camera_id": camera_id,

            "frame_number": frame_number,

            "timestamp": timestamp,

            "detections": detections

        }

        producer.send(
            DETECTIONS_TOPIC,
            value=output
        )

        producer.flush()

        print(
            f"Camera {camera_id} | "
            f"Frame {frame_number} | "
            f"Detections: {len(detections)}"
        )

    except Exception as e:

        print("Error processing frame")

        print(e)