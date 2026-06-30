import cv2
import numpy as np
import os
import math

SIZE = 700
CENTER = (430, 350)


def blank_canvas():
    img = np.ones((SIZE, SIZE, 3), dtype=np.uint8) * 245
    cv2.rectangle(img, (0, 0), (SIZE, SIZE), (250, 250, 250), -1)

    # light tabletop/grid background
    for i in range(0, SIZE, 50):
        cv2.line(img, (i, 0), (i, SIZE), (235, 235, 235), 1)
        cv2.line(img, (0, i), (SIZE, i), (235, 235, 235), 1)

    return img


def apply_metal_effect(img):
    noise = np.random.normal(0, 8, img.shape).astype(np.int16)
    metal = np.clip(img.astype(np.int16) + noise, 0, 255).astype(np.uint8)
    return metal


def save(path, img):
    cv2.imwrite(path, img)


def gear_points(teeth=18, root_radius=135, outer_radius=175):
    points = []

    for i in range(teeth * 2):
        angle = 2 * math.pi * i / (teeth * 2)
        radius = outer_radius if i % 2 == 0 else root_radius

        x = int(CENTER[0] + radius * math.cos(angle))
        y = int(CENTER[1] + radius * math.sin(angle))

        points.append((x, y))

    return np.array(points, np.int32)


def draw_gear(img, defect=None):
    cv2.fillPoly(img, [gear_points()], (65, 65, 65))
    cv2.circle(img, CENTER, 70, (245, 245, 245), -1)

    cv2.circle(img, CENTER, 178, (40, 40, 40), 2)
    cv2.circle(img, CENTER, 72, (40, 40, 40), 2)

    if defect == "missing_tooth":
        cv2.rectangle(img, (420, 150), (500, 230), (245, 245, 245), -1)

    if defect == "crack":
        cv2.line(img, (390, 180), (455, 520), (245, 245, 245), 12)

    return apply_metal_effect(img)


def draw_washer(img, defect=None):
    cv2.circle(img, CENTER, 165, (70, 70, 70), -1)
    cv2.circle(img, CENTER, 72, (245, 245, 245), -1)

    cv2.circle(img, CENTER, 166, (40, 40, 40), 2)
    cv2.circle(img, CENTER, 73, (40, 40, 40), 2)

    if defect == "crack":
        cv2.line(img, (395, 190), (465, 525), (245, 245, 245), 12)

    if defect == "chip":
        cv2.rectangle(img, (535, 290), (640, 405), (245, 245, 245), -1)

    return apply_metal_effect(img)


def hex_points(radius=165):
    pts = []

    for i in range(6):
        angle = math.radians(60 * i - 30)
        x = int(CENTER[0] + radius * math.cos(angle))
        y = int(CENTER[1] + radius * math.sin(angle))
        pts.append((x, y))

    return np.array(pts, np.int32)


def draw_nut(img, defect=None):
    cv2.fillPoly(img, [hex_points()], (75, 75, 75))
    cv2.circle(img, CENTER, 72, (245, 245, 245), -1)

    cv2.polylines(img, [hex_points()], True, (40, 40, 40), 2)
    cv2.circle(img, CENTER, 73, (40, 40, 40), 2)

    if defect == "broken_edge":
        cv2.rectangle(img, (520, 270), (660, 420), (245, 245, 245), -1)

    if defect == "crack":
        cv2.line(img, (380, 210), (480, 500), (245, 245, 245), 12)

    return apply_metal_effect(img)


def generate_dataset():
    os.makedirs("images", exist_ok=True)

    for file in os.listdir("images"):
        if file.endswith(".jpg") or file.endswith(".png"):
            os.remove(os.path.join("images", file))

    dataset = [
        ("gear_good_1.jpg", draw_gear, None),
        ("gear_good_2.jpg", draw_gear, None),
        ("gear_bad_1.jpg", draw_gear, "missing_tooth"),
        ("gear_bad_2.jpg", draw_gear, "crack"),

        ("washer_good_1.jpg", draw_washer, None),
        ("washer_good_2.jpg", draw_washer, None),
        ("washer_bad_1.jpg", draw_washer, "crack"),
        ("washer_bad_2.jpg", draw_washer, "chip"),

        ("nut_good_1.jpg", draw_nut, None),
        ("nut_good_2.jpg", draw_nut, None),
        ("nut_bad_1.jpg", draw_nut, "broken_edge"),
        ("nut_bad_2.jpg", draw_nut, "crack"),
    ]

    for filename, draw_function, defect in dataset:
        img = blank_canvas()
        img = draw_function(img, defect)
        save(os.path.join("images", filename), img)

    print("Dataset generated successfully.")