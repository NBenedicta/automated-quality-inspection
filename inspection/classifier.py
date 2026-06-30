def get_part_type(filename):
    filename = filename.lower()

    if "gear" in filename:
        return "gear"
    if "washer" in filename:
        return "washer"
    if "nut" in filename:
        return "nut"

    return "unknown"


def classify(area, reference_area):
    difference = reference_area - area
    threshold = reference_area * 0.012

    if difference > threshold:
        return "FAIL", difference

    return "PASS", difference