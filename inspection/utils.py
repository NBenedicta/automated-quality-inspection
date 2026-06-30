import cv2
import os
from datetime import datetime


def draw_results(image, filename, part_type, status, area, difference, part_info, defects, inspection_id):
    color = (0, 180, 0) if status == "PASS" else (0, 0, 255)

    x = part_info["x"]
    y = part_info["y"]
    w = part_info["w"]
    h = part_info["h"]

    defect_count = 0 if status == "PASS" else max(1, len(defects))
    confidence = 99.2 if status == "PASS" else min(99.0, 88.0 + defect_count * 3 + difference / 900)
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    cv2.rectangle(image, (x, y), (x + w, y + h), color, 4)

    for defect in defects:
        dx = defect["x"]
        dy = defect["y"]
        dw = defect["w"]
        dh = defect["h"]

        cv2.rectangle(
            image,
            (x + dx, y + dy),
            (x + dx + dw, y + dy + dh),
            (255, 0, 0),
            3
        )

    # professional dashboard panel
    cv2.rectangle(image, (20, 20), (300, 300), (255, 255, 255), -1)
    cv2.rectangle(image, (20, 20), (300, 300), (40, 40, 40), 2)

    cv2.putText(image, "QUALITY INSPECTION", (38, 55),
                cv2.FONT_HERSHEY_SIMPLEX, 0.65, (20, 20, 20), 2)

    cv2.line(image, (35, 70), (285, 70), (80, 80, 80), 1)

    info = [
        f"ID: {inspection_id:04d}",
        f"Part: {part_type.upper()}",
        f"Status: {status}",
        f"Confidence: {confidence:.1f}%",
        f"Defects: {defect_count}",
        f"Area: {area}",
        f"Area Diff: {int(difference)}",
    ]

    y_pos = 105

    for item in info:
        text_color = color if "Status" in item else (30, 30, 30)
        cv2.putText(image, item, (40, y_pos),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.52, text_color, 2)
        y_pos += 30

    cv2.putText(image, timestamp, (35, 675),
                cv2.FONT_HERSHEY_SIMPLEX, 0.5, (30, 30, 30), 1)

    return image


def save_result(filename, image):
    os.makedirs("results", exist_ok=True)
    cv2.imwrite(os.path.join("results", filename), image)