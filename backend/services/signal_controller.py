import time

lanes = ["lane1","lane2","lane3","lane4","lane5"]

current_lane = None
last_lane = None

green_end = 0
yellow_end = 0
phase = "GREEN"


def allocate_signal(lane_counts):

    global current_lane, last_lane, green_end, yellow_end, phase

    now = time.time()

    signals = {}
    times = {}

    # 🚑 EMERGENCY OVERRIDE (Lane5)
    if lane_counts.get("lane5", 0) > 0:

        for lane in lanes:
            signals[lane] = "GREEN" if lane == "lane5" else "RED"
            times[lane] = 15 if lane == "lane5" else 0

        return signals, times


    # GREEN PHASE
    if phase == "GREEN" and current_lane and now < green_end:

        remaining = int(green_end - now)

        for lane in lanes:
            if lane == "lane5":
                continue

            signals[lane] = "GREEN" if lane == current_lane else "RED"
            times[lane] = remaining if lane == current_lane else 0

        return signals, times


    # switch to yellow
    if phase == "GREEN":

        phase = "YELLOW"
        yellow_end = now + 3


    # YELLOW PHASE
    if phase == "YELLOW" and now < yellow_end:

        remaining = int(yellow_end - now)

        for lane in lanes:
            if lane == "lane5":
                continue

            signals[lane] = "YELLOW" if lane == current_lane else "RED"
            times[lane] = remaining if lane == current_lane else 0

        return signals, times


    # YELLOW FINISHED → choose next lane
    phase = "GREEN"

    # consider only normal lanes
    normal_lanes = {k:v for k,v in lane_counts.items() if k != "lane5"}

    sorted_lanes = sorted(
        normal_lanes.items(),
        key=lambda x: x[1],
        reverse=True
    )

    for lane,_ in sorted_lanes:
        if lane != last_lane:
            current_lane = lane
            break

    last_lane = current_lane

    vehicles = lane_counts[current_lane]

    # dynamic green duration
    if vehicles >= 10:
        duration = 15
    elif vehicles >= 5:
        duration = 10
    else:
        duration = 6

    green_end = now + duration

    for lane in lanes:

        if lane == "lane5":
            continue

        if lane == current_lane:
            signals[lane] = "GREEN"
            times[lane] = duration
        else:
            signals[lane] = "RED"
            times[lane] = 0


    return signals, times