from producer.camera import Camera
from producer.encoder import encode_frame
from shared.kafka_utils import get_kafka_producer
import time


producer = get_kafka_producer()

camera = Camera("sample_videos/sample_video.mp4")

frame_number = 0


while True:
    success, frame = camera.read_frame()

    if not success:
        break

    frame_number += 1

    encoded = encode_frame(frame)

    producer.send(
        "video_frames",
        {
            "camera_id": 1,
            "frame_number": frame_number,
            "timestamp": time.time(),
            "frame": encoded,
        },
    )

producer.flush()
camera.release()

print("Finished streaming video.")