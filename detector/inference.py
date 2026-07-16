from detector.model import model, CLASS_NAMES


def detect(frame):
    """
    Run YOLO inference on a frame and return
    structured detection results.
    """

    results = model(frame)

    detections = []

    for result in results:

        for box in result.boxes:

            class_id = int(box.cls[0])

            detections.append(
                {
                    "class_id": class_id,
                    "class_name": CLASS_NAMES[class_id],
                    "confidence": float(box.conf[0]),
                    "bbox": box.xyxy[0].tolist()
                }
            )

    return detections