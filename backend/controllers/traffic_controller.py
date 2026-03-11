from flask import jsonify
from services.video_stream import lane_vehicle_counts
from services.density_calculator import calculate_density
from services.signal_controller import allocate_signal
import os

emergency_active = False


def get_traffic_data():

    global emergency_active

    lane_counts = lane_vehicle_counts

    densities = calculate_density(lane_counts)

    signals, times = allocate_signal(lane_counts)

    result = {}

    for lane in lane_counts:

        signal = signals.get(lane, "RED")
        time_left = times.get(lane, 0)

        result[lane] = {
            "vehicles": lane_counts[lane],
            "density": densities.get(lane, 0),
            "signal": signal,
            "time": time_left
        }

    # correct emergency status
    result["emergency_active"] = emergency_active

    return jsonify(result)