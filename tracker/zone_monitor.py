import cv2
import numpy as np

from tracker.zones import ZONE_A


class ZoneMonitor:

    def __init__(self):

        self.zone = np.array(
            ZONE_A,
            dtype=np.int32
        )

    def is_inside(self, bbox):

        x1, y1, x2, y2 = bbox

        center = (
            int((x1 + x2) / 2),
            int((y1 + y2) / 2)
        )

        return (
            cv2.pointPolygonTest(
                self.zone,
                center,
                False
            ) >= 0
        )