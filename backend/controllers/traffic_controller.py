from flask import jsonify
from services.video_stream import lane_vehicle_counts
from services.density_calculator import calculate_density
from services.signal_controller import allocate_signal


def get_traffic_data():

    # Step 1: Get vehicle counts from ROI
    lane_counts = lane_vehicle_counts

    # Step 2: Calculate density
    densities = calculate_density(lane_counts)

    # Step 3: Allocate signals using vehicle counts
    signals, times = allocate_signal(lane_counts)

    result = {}

    for lane in lane_counts:
        result[lane] = {
            "vehicles": lane_counts[lane],
            "density": densities[lane],
            "signal": signals[lane],
            "time": times[lane]
        }

    return jsonify(result)