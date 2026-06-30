import cv2


def preprocess(image):
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    blur = cv2.GaussianBlur(gray, (7, 7), 0)

    _, thresh = cv2.threshold(
        blur,
        160,
        255,
        cv2.THRESH_BINARY_INV
    )

    return thresh


def find_part(thresh):
    contours, _ = cv2.findContours(
        thresh,
        cv2.RETR_EXTERNAL,
        cv2.CHAIN_APPROX_SIMPLE
    )

    largest = max(contours, key=cv2.contourArea)

    x, y, w, h = cv2.boundingRect(largest)
    mask = thresh[y:y + h, x:x + w]
    area = cv2.countNonZero(mask)

    return {
        "x": x,
        "y": y,
        "w": w,
        "h": h,
        "mask": mask,
        "area": area
    }


def find_defects(part_mask):
    contours, _ = cv2.findContours(
        part_mask,
        cv2.RETR_LIST,
        cv2.CHAIN_APPROX_SIMPLE
    )

    defects = []

    for cnt in contours:
        area = cv2.contourArea(cnt)

        if 250 < area < 12000:
            x, y, w, h = cv2.boundingRect(cnt)

            if w > 8 and h > 8:
                defects.append({
                    "x": x,
                    "y": y,
                    "w": w,
                    "h": h,
                    "area": area
                })

    return defects