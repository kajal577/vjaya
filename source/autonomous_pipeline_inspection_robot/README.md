
# Autonomous Pipeline Inspection Robot

An advanced Raspberry Pi 5-based robotic system
designed to inspect pipeline interiors.

## Features

- Autonomous pipeline movement
- Live camera streaming
- Visual crack detection
- Obstacle detection
- DC motor control
- Automatic image capture
- Inspection history
- Report generation
- FastAPI backend

## Hardware

- Raspberry Pi 5
- Raspberry Pi Camera Module 3
- L298N motor driver
- DC geared motors
- HC-SR04 ultrasonic sensor
- Robot chassis
- LED illumination module
- External motor power supply

## Software

- Python 3
- OpenCV
- NumPy
- FastAPI
- Picamera2
- GPIO Zero

## Installation

Update Raspberry Pi:

```bash
sudo apt update
sudo apt upgrade -y
```

Install camera and GPIO libraries:

```bash
sudo apt install -y python3-picamera2 python3-lgpio
```

Create virtual environment:

```bash
python3 -m venv --system-site-packages venv
```

Activate:

```bash
source venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

## Configuration

Copy `.env.example` to `.env`.

Configure the camera, GPIO and hardware settings
inside config.py.

## Run

```bash
python main.py
```

## API

API documentation:

http://RASPBERRY_PI_IP:8000/docs

Robot status:

http://RASPBERRY_PI_IP:8000/api/status

Live camera:

http://RASPBERRY_PI_IP:8000/api/video

## Safety

Test motors with the robot raised off the ground.

Use a voltage divider or suitable level shifter
between the HC-SR04 Echo output and Raspberry Pi GPIO.

Never connect motor power directly to Raspberry Pi GPIO.

The visual crack detector is an experimental image
processing system and must be validated against
known pipeline defects before practical inspection.
