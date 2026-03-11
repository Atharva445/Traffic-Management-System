from flask import Blueprint, Response, request, jsonify
from controllers.traffic_controller import get_traffic_data
from services.video_stream import generate_video_stream, ROI
from services.vehicle_detection import frame_cache
import cv2
import os

BACKEND_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
EMERGENCY_VIDEO = os.path.join(BACKEND_DIR, "videos", "emergency.mp4")

traffic_bp = Blueprint("traffic", __name__)

# -----------------------------
# Traffic data (density + signal)
# -----------------------------
@traffic_bp.route("/data", methods=["GET"])
def traffic_data():
    return get_traffic_data()


# -----------------------------
# Upload Emergency Video
# -----------------------------

@traffic_bp.route("/upload-emergency", methods=["POST"])
def upload_emergency():
    file = request.files["video"]
    file.save(EMERGENCY_VIDEO)

    # activate emergency
    import controllers.traffic_controller as tc
    tc.emergency_active = True

    return {"message": "Emergency video uploaded"}


# -----------------------------
# Live video stream
# -----------------------------
@traffic_bp.route("/stream/<lane>")
def stream_lane(lane):

    video_sources = {
        "lane1": "videos/lane10.mp4",
        "lane2": "videos/lane11.mp4",
        "lane3": "videos/lane12.mp4",
        "lane4": "videos/lane16.mp4",
    }

    # lane5 only if emergency exists
    if os.path.exists(EMERGENCY_VIDEO):
        video_sources["lane5"] = EMERGENCY_VIDEO

    path = video_sources.get(lane)

    # prevent crash if lane not available
    if path is None or not os.path.exists(path):
        return "No stream available", 404

    return Response(
        generate_video_stream(path, lane),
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


# -----------------------------
# Set ROI
# -----------------------------
@traffic_bp.route("/set-roi", methods=["POST"])
def set_roi():

    data = request.get_json(force=True)

    lane = data.get("lane")

    ROI[lane] = {
        "x1": float(data.get("x1")),
        "y1": float(data.get("y1")),
        "x2": float(data.get("x2")),
        "y2": float(data.get("y2"))
    }

    return {"message": "ROI updated"}


# -----------------------------
# Remove Emergency Video
# -----------------------------
@traffic_bp.route("/remove-emergency", methods=["POST"])
def remove_emergency():

    import controllers.traffic_controller as tc
    import time

    try:
        print("Stopping emergency stream")

        # deactivate emergency
        tc.emergency_active = False

        # give stream time to stop
        time.sleep(1)

        if os.path.exists(EMERGENCY_VIDEO):
            os.remove(EMERGENCY_VIDEO)
            print("Emergency video deleted")

        return jsonify({"status": "removed"})

    except Exception as e:
        print("ERROR removing emergency:", e)
        return jsonify({"error": str(e)}), 500