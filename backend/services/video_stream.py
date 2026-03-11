import cv2
from ultralytics import YOLO

# Load YOLO model
model = YOLO("yolov8n.pt")

# Vehicle classes from COCO
VEHICLE_CLASSES = [2, 3, 5, 7]

# ROI storage (updated from API)
ROI = {
    "lane1": None,
    "lane2": None,
    "lane3": None,
    "lane4": None
}

# Global vehicle counts per lane
lane_vehicle_counts = {
    "lane1": 0,
    "lane2": 0,
    "lane3": 0,
    "lane4": 0,
    "lane5" : 0
}


def generate_video_stream(video_path, lane):

    cap = cv2.VideoCapture(video_path)

    while True:

        success, frame = cap.read()

        if not success:
            break

        results = model(frame, verbose=False)

        vehicle_count = 0

        roi = ROI.get(lane)

        frame_h, frame_w = frame.shape[:2]

        x1 = y1 = x2 = y2 = None

        # Validate ROI before converting
        if (
            roi
            and roi.get("x1") is not None
            and roi.get("y1") is not None
            and roi.get("x2") is not None
            and roi.get("y2") is not None
        ):

            x1 = int(roi["x1"] * frame_w)
            y1 = int(roi["y1"] * frame_h)
            x2 = int(roi["x2"] * frame_w)
            y2 = int(roi["y2"] * frame_h)

        # Vehicle detection loop
        for box in results[0].boxes:

            cls = int(box.cls)
            conf = float(box.conf)

            if cls in VEHICLE_CLASSES and conf > 0.4:

                bx1, by1, bx2, by2 = map(int, box.xyxy[0])

                cx = (bx1 + bx2) // 2
                cy = (by1 + by2) // 2

                if x1 is not None:

                    if x1 < cx < x2 and y1 < cy < y2:

                        vehicle_count += 1

                        cv2.rectangle(
                            frame,
                            (bx1, by1),
                            (bx2, by2),
                            (0, 255, 0),
                            2
                        )

                else:
                    cv2.rectangle(
                        frame,
                        (bx1, by1),
                        (bx2, by2),
                        (0, 255, 0),
                        2
                    )

        # 🔴 Update global vehicle count AFTER detection
        lane_vehicle_counts[lane] = vehicle_count

        # Draw ROI box
        if x1 is not None:
            cv2.rectangle(frame, (x1, y1), (x2, y2), (255, 0, 0), 2)

        # Display count
        cv2.putText(
            frame,
            f"Vehicles in ROI: {vehicle_count}",
            (20, 40),
            cv2.FONT_HERSHEY_SIMPLEX,
            1,
            (0, 255, 255),
            2
        )

        ret, buffer = cv2.imencode(".jpg", frame)
        frame_bytes = buffer.tobytes()

        yield (
            b"--frame\r\n"
            b"Content-Type: image/jpeg\r\n\r\n"
            + frame_bytes +
            b"\r\n"
        )