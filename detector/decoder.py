import base64
import cv2
import numpy as np


def decode_frame(encoded_frame):

    image_bytes = base64.b64decode(encoded_frame)

    image = np.frombuffer(
        image_bytes,
        dtype=np.uint8
    )

    frame = cv2.imdecode(
        image,
        cv2.IMREAD_COLOR
    )

    return frame