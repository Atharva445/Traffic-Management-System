import time

lanes = ["lane1","lane2","lane3","lane4"]

current_lane = None
green_end_time = 0


def allocate_signal(lane_counts):

    global current_lane, green_end_time

    now = time.time()

    signals = {}
    times = {}

    # If signal still active
    if current_lane and now < green_end_time:

        remaining = int(green_end_time - now)

        for lane in lanes:
            signals[lane] = "GREEN" if lane == current_lane else "RED"
            times[lane] = remaining if lane == current_lane else 0

        return signals, times


    # Choose lane with highest vehicle count
    next_lane = max(lane_counts, key=lane_counts.get)

    # Avoid repeating same lane if counts are equal
    if next_lane == current_lane:

        sorted_lanes = sorted(
            lane_counts.items(),
            key=lambda x: x[1],
            reverse=True
        )

        for lane,_ in sorted_lanes:
            if lane != current_lane:
                next_lane = lane
                break


    current_lane = next_lane

    vehicles = lane_counts[next_lane]

    # Dynamic timing
    if vehicles >= 10:
        duration = 15
    elif vehicles >= 5:
        duration = 10
    else:
        duration = 6

    green_end_time = now + duration


    for lane in lanes:

        if lane == current_lane:
            signals[lane] = "GREEN"
            times[lane] = duration
        else:
            signals[lane] = "RED"
            times[lane] = 0


    return signals, times       