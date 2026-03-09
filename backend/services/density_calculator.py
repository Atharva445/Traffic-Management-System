def calculate_density(lane_counts):

    densities = {}

    for lane, count in lane_counts.items():

        if count > 20:
            densities[lane] = "HIGH"

        elif count > 10:
            densities[lane] = "MEDIUM"

        else:
            densities[lane] = "LOW"

    return densities