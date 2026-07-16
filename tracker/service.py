from shared.kafka_utils import get_kafka_consumer
from shared.logger import get_logger
from shared.constants import (
    DETECTIONS_TOPIC,
    TRACKED_OBJECTS_TOPIC
)

from tracker.parser import DetectionParser
from tracker.tracker_engine import TrackerEngine
from tracker.publisher import Publisher
from tracker.zone_monitor import ZoneMonitor


class TrackerService:

    def __init__(self):

        self.logger = get_logger("TrackerService")

        self.consumer = get_kafka_consumer(
            DETECTIONS_TOPIC
        )

        self.parser = DetectionParser()

        self.tracker = TrackerEngine()

        self.publisher = Publisher()

        self.zone_monitor = ZoneMonitor()

        self.output_topic = TRACKED_OBJECTS_TOPIC

    def start(self):

        self.logger.info("Tracker Service Started")

        try:

            for message in self.consumer:

                try:

                    data = message.value

                    parsed_message, detections = self.parser.parse(data)

                    tracked = self.tracker.update(detections)

                    tracked_objects = []

                    people_count = 0
                    vehicle_count = 0

                    if len(tracked.xyxy) > 0:

                        for i in range(len(tracked.xyxy)):

                            track_id = None

                            if tracked.tracker_id is not None:
                                track_id = int(
                                    tracked.tracker_id[i]
                                )

                            bbox = tracked.xyxy[i].tolist()

                            class_name = (
                                parsed_message.detections[i].class_name
                                if i < len(parsed_message.detections)
                                else "unknown"
                            )

                            confidence = float(
                                tracked.confidence[i]
                            )

                            class_id = int(
                                tracked.class_id[i]
                            )

                            if class_name == "person":
                                people_count += 1
                            else:
                                vehicle_count += 1

                            # ----------------------------
                            # Zone Monitoring
                            # ----------------------------

                            if self.zone_monitor.is_inside(bbox):

                                self.logger.warning(
                                    f"🚨 Intrusion Detected | "
                                    f"Track={track_id} | "
                                    f"Camera={parsed_message.camera_id}"
                                )

                            tracked_object = {
                                "track_id": track_id,
                                "camera_id": parsed_message.camera_id,
                                "frame_number": parsed_message.frame_number,
                                "timestamp": parsed_message.timestamp,
                                "class_id": class_id,
                                "class_name": class_name,
                                "confidence": confidence,
                                "bbox": bbox,
                            }

                            tracked_objects.append(
                                tracked_object
                            )

                    output = {
                        "camera_id": parsed_message.camera_id,
                        "frame_number": parsed_message.frame_number,
                        "timestamp": parsed_message.timestamp,
                        "tracked_objects": tracked_objects,
                    }

                    self.publisher.publish(
                        self.output_topic,
                        output
                    )

                    self.logger.info(
                        f"Frame={parsed_message.frame_number} | "
                        f"Camera={parsed_message.camera_id} | "
                        f"Tracks={len(tracked_objects)} | "
                        f"People={people_count} | "
                        f"Vehicles={vehicle_count}"
                    )

                except Exception as e:

                    self.logger.exception(
                        f"Failed processing frame: {e}"
                    )

        except KeyboardInterrupt:

            self.logger.info(
                "Tracker Service Stopped"
            )