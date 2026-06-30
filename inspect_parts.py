import cv2
import os
import csv

from inspection.detector import preprocess, find_part, find_defects
from inspection.classifier import get_part_type, classify
from inspection.utils import draw_results, save_result


image_folder = "images"
reference_areas = {}

passed = 0
failed = 0
report_rows = []

# Step 1: learn reference area from good examples
for filename in os.listdir(image_folder):
    if "good" not in filename:
        continue

    image = cv2.imread(os.path.join(image_folder, filename))
    thresh = preprocess(image)
    part_info = find_part(thresh)

    part_type = get_part_type(filename)
    reference_areas[part_type] = part_info["area"]


# Step 2: inspect all images
inspection_id = 1

for filename in sorted(os.listdir(image_folder)):
    if not filename.endswith((".jpg", ".png")):
        continue

    image = cv2.imread(os.path.join(image_folder, filename))

    thresh = preprocess(image)
    part_info = find_part(thresh)

    part_type = get_part_type(filename)
    reference_area = reference_areas[part_type]

    status, difference = classify(
        part_info["area"],
        reference_area
    )

    defects = find_defects(part_info["mask"])

    if status == "PASS":
        passed += 1
    else:
        failed += 1

    output = draw_results(
        image,
        filename,
        part_type,
        status,
        part_info["area"],
        difference,
        part_info,
        defects,
        inspection_id
    )

    save_result(filename, output)

    actual = "FAIL" if "bad" in filename else "PASS"

    report_rows.append([
        inspection_id,
        filename,
        part_type,
        actual,
        status,
        part_info["area"],
        int(difference),
        "CORRECT" if actual == status else "INCORRECT"
    ])

    print(f"{filename} | {part_type.upper()} | {status}")

    inspection_id += 1


with open("inspection_report.csv", "w", newline="") as file:
    writer = csv.writer(file)
    writer.writerow([
        "inspection_id",
        "filename",
        "part_type",
        "actual_label",
        "predicted_label",
        "area",
        "area_difference",
        "result"
    ])
    writer.writerows(report_rows)

print("\nInspection complete.")
print(f"Passed: {passed}")
print(f"Failed: {failed}")
print(f"Total inspected: {passed + failed}")
print("Report saved: inspection_report.csv")