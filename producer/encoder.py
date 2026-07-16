import base64
import cv2


def encode_frame(frame):
    # Resize to reduce payload size
    frame = cv2.resize(frame, (640, 360))

    success, buffer = cv2.imencode(".jpg",
                                   frame,
                                   [cv2.IMWRITE_JPEG_QUALITY, 70])
    # The cv2.imencode() function in OpenCV compresses a raw image
    # array (a NumPy ndarray) into a specific file format
    # (like JPEG or PNG) and stores it directly as a byte buffer in your
    # computer's memory instead of saving it to a disk file.

    if not success:
        return None

    return base64.b64encode(buffer).decode("utf-8")