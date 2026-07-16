import numpy as np
import supervision as sv

from tracker.models import DetectionMessage


class DetectionParser:

    def parse(self, data: dict):

        message = DetectionMessage(**data)

        if not message.detections:
            return message, sv.Detections.empty()

        xyxy = np.array(
            [d.bbox for d in message.detections],
            dtype=np.float32
        )

        confidence = np.array(
            [d.confidence for d in message.detections],
            dtype=np.float32
        )

        class_id = np.array(
            [d.class_id for d in message.detections],
            dtype=np.int32
        )

        detections = sv.Detections(
            xyxy=xyxy,
            confidence=confidence,
            class_id=class_id
        )

        return message, detections