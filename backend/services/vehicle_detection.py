import cv2
from ultralytics import YOLO
import os

model = YOLO("yolov8n.pt")

video_sources = {
    "lane1": "videos/lane10.mp4",
    "lane2": "videos/lane11.mp4",
    "lane3": "videos/lane12.mp4",
    "lane4": "videos/lane7.mp4",
    "lane5": "videos/emergency.mp4",
    
}

VEHICLE_CLASSES = [2,3,5,7]

frame_cache = {}

def detect_vehicles():

    lane_counts = {}

    for lane, path in video_sources.items():

        if not os.path.exists(path):
            lane_counts[lane] = 0
            continue

        cap = cv2.VideoCapture(path)

        ret, frame = cap.read()

        if not ret:
            lane_counts[lane] = 0
            cap.release()
            continue

        # store frame for paused display
        frame_cache[lane] = frame

        results = model(frame, verbose=False)

        count = 0

        for box in results[0].boxes:

            cls = int(box.cls)
            conf = float(box.conf)

            if cls in VEHICLE_CLASSES and conf > 0.4:
                count += 1

        lane_counts[lane] = count

        cap.release()

    return lane_counts