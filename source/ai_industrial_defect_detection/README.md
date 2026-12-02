
# AI Industrial Defect Detection

An industrial visual inspection system using Raspberry Pi 5,
Camera Module 3, OpenCV and Hailo-8L.

## Features

- Live camera inspection
- Surface anomaly screening
- Hailo-8L inference integration
- Defect classification interface
- PASS / FAIL quality control
- Defective image storage
- Normal image storage
- SQLite inspection history
- JSON inspection reports
- CSV inspection reports

## Hardware

- Raspberry Pi 5
- Raspberry Pi Camera Module 3
- Hailo-8L AI Accelerator
- Suitable power supply
- Industrial product inspection lighting
- Product inspection surface

## Software

- Python 3
- OpenCV
- NumPy
- Picamera2
- HailoRT
- SQLite

## Installation

### 1. Clone or create the project

Create the AI_INDUSTRIAL_DEFECT_DETECTION folder
and copy all project files into their respective locations.

### 2. Create a virtual environment

python3 -m venv --system-site-packages venv

### 3. Activate environment

source venv/bin/activate

### 4. Install Python requirements

pip install -r requirements.txt

### 5. Install Raspberry Pi camera support

Install Picamera2 using the Raspberry Pi OS
package manager:

sudo apt update

sudo apt install python3-picamera2

The virtual environment uses system packages
to access Picamera2.

### 6. Configure environment

cp .env.example .env

Edit .env according to your hardware.

### 7. Test camera

python main.py --mode opencv

### 8. Use a USB camera

python main.py --camera 0 --mode opencv

### 9. Run one inspection

python main.py --mode opencv --once

### 10. Run without display

python main.py --mode opencv --no-display

## Hailo-8L setup

Install the Raspberry Pi-compatible HailoRT
software and verify the accelerator is detected.

Place your compatible compiled model here:

models/defect_detection.hef

Configure:

DETECTION_MODE=h ail o

Use the following command with the actual spelling:

python main.py --mode hailo

The selected HEF model must have a matching
output decoder in detection/defect_detector.py.

## Inspection results

Captured defective images:

captured_images/defective/

Captured normal images:

captured_images/normal/

Database:

results/inspections.db

Reports:

results/reports/

## Keyboard controls

Q - Quit application

S - Save current camera frame

R - Generate daily report

## Important limitations

The OpenCV mode performs basic image anomaly
screening. It is not a trained AI defect detector.

Real defect classification requires a suitable
trained and Hailo-compiled model.

The inspection threshold must be validated using
real product samples before industrial deployment.

## License

For educational and research purposes.
