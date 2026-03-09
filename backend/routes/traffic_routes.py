from flask import Blueprint, Response,request
from controllers.traffic_controller import get_traffic_data
from services.video_stream import generate_video_stream, ROI
from services.vehicle_detection import frame_cache
import cv2

traffic_bp = Blueprint("traffic", __name__)

# -----------------------------
# Traffic data (density + signal)
# -----------------------------
@traffic_bp.route("/data", methods=["GET"])
def traffic_data():
    return get_traffic_data()


# -----------------------------
# Live video stream (GREEN lane)
# -----------------------------
@traffic_bp.route("/stream/<lane>")
def stream_lane(lane):

    video_sources = {
        "lane1": "videos/lane10.mp4",
        "lane2": "videos/lane11.mp4",
        "lane3": "videos/lane12.mp4",
        "lane4": "videos/lane16.mp4"
    }

    path = video_sources.get(lane)

    return Response(
        generate_video_stream(path,lane),
        mimetype="multipart/x-mixed-replace; boundary=frame"
    )


# -----------------------------
# Paused frame (RED lanes)
# -----------------------------
@traffic_bp.route("/paused/<lane>")
def paused_frame(lane):

    frame = frame_cache.get(lane)

    if frame is None:
        return "No frame available", 404

    ret, buffer = cv2.imencode(".jpg", frame)

    return Response(buffer.tobytes(), mimetype="image/jpeg")

@traffic_bp.route("/set-roi", methods=["POST"])
def set_roi():

    data = request.get_json(force=True)
    print("RAW DATA:", data)
    
    lane = data.get("lane")

    ROI[lane] = {
        "x1": float(data.get("x1")),
        "y1": float(data.get("y1")),
        "x2": float(data.get("x2")),
        "y2": float(data.get("y2"))
    }

    print("ROI SET:", lane, ROI[lane])

    return {"message": "ROI updated"}