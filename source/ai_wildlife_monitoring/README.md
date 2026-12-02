
# AI Wildlife Monitoring System

An AI-powered wildlife monitoring system using Raspberry Pi 5, Camera Module 3, YOLO object detection, GPS and Telegram notifications.

## Features

- Real-time animal detection
- AI-based object recognition
- Automatic wildlife image capture
- GPS location tracking
- Telegram notifications
- Detection history
- CSV logging
- Automatic monitoring

## Hardware

- Raspberry Pi 5 (8GB)
- Raspberry Pi Camera Module 3
- USB GPS Module
- MicroSD Card
- Power Supply
- Internet Connection

## Software

- Ubuntu 24.04 or compatible Raspberry Pi OS
- Python 3
- OpenCV
- YOLO
- Picamera2
- PySerial

## Installation

Install dependencies:

```bash
sudo apt update
sudo apt install -y python3-venv python3-pip python3-opencv python3-picamera2
```

Create virtual environment:

```bash
python3 -m venv --system-site-packages .venv
source .venv/bin/activate
```

Install requirements:

```bash
pip install -r requirements.txt
```

Configure environment:

```bash
cp .env.example .env
```

Edit configuration:

```bash
nano .env
```

Start monitoring:

```bash
python main.py
```

Stop monitoring:

```bash
Ctrl+C
```

## AI Model

The default YOLOv8 Nano COCO model supports these animal classes:

- Bird
- Cat
- Dog
- Horse
- Sheep
- Cow
- Elephant
- Bear
- Zebra
- Giraffe

It does not recognize every wildlife species.

## Output

Detected images are stored in:

```text
wildlife_captures/
```

Detection records are stored in:

```text
wildlife_detections.csv
```

## Important

The system is an experimental wildlife monitoring prototype. AI detections can be incorrect or missed. Use suitable outdoor protection and follow local wildlife and privacy regulations.
