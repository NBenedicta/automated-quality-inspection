# 🔍 Automated Quality Inspection System Using Computer Vision

![Python](https://img.shields.io/badge/Python-3.11-blue)
![OpenCV](https://img.shields.io/badge/OpenCV-Computer%20Vision-green)
![Status](https://img.shields.io/badge/Project-Completed-success)

## Overview

This project simulates an automated manufacturing quality inspection system using classical computer vision techniques.

Instead of relying on machine learning, the system analyzes images of mechanical components and automatically determines whether each part passes inspection or contains manufacturing defects.

The project inspects multiple industrial components, detects defects, annotates the images, and generates a detailed inspection report.

---

## Features

- Image-based quality inspection
- Multi-part inspection
    - Gears
    - Washers
    - Hex Nuts
- Automatic PASS / FAIL classification
- Bounding box visualization
- Defect localization
- Automatic reference calibration
- CSV inspection report generation
- Inspection dashboard overlay

---

## Technologies

- Python
- OpenCV
- NumPy

---

## Inspection Pipeline

```
Input Images
      │
      ▼
Image Preprocessing
      │
      ▼
Thresholding
      │
      ▼
Contour Detection
      │
      ▼
Part Isolation
      │
      ▼
Defect Detection
      │
      ▼
PASS / FAIL Classification
      │
      ▼
Annotated Output + CSV Report
```

---

## Project Structure

```text
quality_inspection/
│
├── images/
├── results/
├── screenshots/
├── inspection/
├── inspect_parts.py
├── generate_dataset.py
├── inspection_report.csv
└── README.md
```

---

## Example Results

### Failed Gear Inspection
![Failed Gear Inspection](screenshots/gear_bad_1.jpg)

---

### Failed Washer Inspection
![Failed Washer Inspection](screenshots/washer_bad_1.jpg)

---

### Failed Nut Inspection
![Failed Nut Inspection](screenshots/nut_bad_1.jpg)

---

## Inspection Demo
![Inspection Demo](screenshots/Inspection_Recording.gif)


---

## Inspection Summary

| Component | Good | Defective |
|------------|------|-----------|
| Gear | 2 | 2 |
| Washer | 2 | 2 |
| Hex Nut | 2 | 2 |

---

## Generated Report

The system automatically exports

```
inspection_report.csv
```

including

- Inspection ID
- Part Type
- Area
- Area Difference
- Actual Label
- Predicted Label
- Result

---

## Future Improvements

- Real industrial image dataset
- Live camera inspection
- Conveyor belt simulation
- Deep Learning defect detection (YOLO)
- Surface scratch detection
- Real-time production dashboard

---

## Author

**Benedicta Nzekwe**

Computer Science Student

Philander Smith University