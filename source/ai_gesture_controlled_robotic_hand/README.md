
# AI Gesture-Controlled Robotic Hand

An advanced AI-powered robotic hand that recognizes human hand gestures through a camera and reproduces the movements using servo motors.

Developed for VJaYa Robotics.

---

## 1. Project Overview

The AI Gesture-Controlled Robotic Hand uses Raspberry Pi 5, MediaPipe, OpenCV, and servo motors to create a real-time gesture imitation system.

The camera captures human hand movements.

MediaPipe detects 21 hand landmarks.

The gesture recognition module identifies finger positions.

The Raspberry Pi converts the detected finger positions into servo motor angles.

The robotic hand then reproduces the detected movements.

---

## 2. Features

- Real-time hand detection.
- 21-point hand landmark tracking.
- AI-based gesture recognition.
- Individual finger movement.
- Five-servo robotic hand control.
- PCA9685 PWM servo driver.
- Open palm recognition.
- Fist recognition.
- Thumbs-up recognition.
- Victory sign recognition.
- Pointing gesture recognition.
- Live camera preview.

---

## 3. Hardware Requirements

| Component | Quantity |
|-----------|----------|
| Raspberry Pi 5 | 1 |
| Camera Module 3 / USB Camera | 1 |
| PCA9685 Servo Driver | 1 |
| SG90 / MG90S Servo Motors | 5 |
| External regulated 5V supply | 1 |
| 3D Printed Robotic Hand | 1 |
| Jumper Wires | As required |
| MicroSD Card | 1 |

---

## 4. Software Requirements

- Raspberry Pi OS 64-bit
- Python 3.11
- OpenCV
- MediaPipe
- NumPy
- Adafruit Blinka
- PCA9685 CircuitPython Library

---

## 5. Hardware Connections

### Raspberry Pi 5 to PCA9685

| Raspberry Pi | PCA9685 |
|--------------|---------|
| 3.3V | VCC |
| GND | GND |
| GPIO 2 / SDA | SDA |
| GPIO 3 / SCL | SCL |

### PCA9685 to Servo Motors

| Finger | PCA9685 Channel |
|--------|-----------------|
| Thumb | CH0 |
| Index | CH1 |
| Middle | CH2 |
| Ring | CH3 |
| Pinky | CH4 |

### Servo Power

- Connect the external regulated 5V supply positive terminal to PCA9685 V+.
- Connect the external supply negative terminal to PCA9685 GND.
- Ensure the Raspberry Pi and servo power supply share a common ground.
- Never power five servos directly from the Raspberry Pi 5V pin.

---

## 6. Installation

Update Raspberry Pi:

```bash
sudo apt update
sudo apt upgrade -y
```

Install system dependencies:

```bash
sudo apt install -y python3-pip python3-venv python3-opencv python3-picamera2 python3-numpy i2c-tools
```

Enable I2C:

```bash
sudo raspi-config
```

Select:

Interface Options > I2C > Enable

Reboot:

```bash
sudo reboot
```

---

## 7. Python Environment

Navigate to the project directory:

```bash
cd AI_GESTURE_CONTROLLED_ROBOTIC_HAND
```

Create a virtual environment:

```bash
python3 -m venv --system-site-packages venv
```

Activate:

```bash
source venv/bin/activate
```

Install Python dependencies:

```bash
pip install --upgrade pip
pip install -r requirements.txt
```

Note:

MediaPipe wheels must support your Raspberry Pi OS, CPU architecture, and Python version. If the pinned version does not install, use a compatible ARM64 MediaPipe build and adjust the dependency accordingly.

---

## 8. Camera Configuration

For Raspberry Pi Camera Module 3:

```bash
CAMERA_BACKEND=picamera2 python main.py
```

For USB camera:

```bash
CAMERA_BACKEND=opencv python main.py
```

The USB camera index can be changed in config.py.

---

## 9. Check PCA9685

Run:

```bash
i2cdetect -y 1
```

The PCA9685 should normally appear at:

```text
0x40
```

---

## 10. Run the Project

Activate the virtual environment:

```bash
source venv/bin/activate
```

Start the application:

```bash
python main.py
```

Show your hand in front of the camera.

The robotic hand will imitate your finger positions.

Press Q to exit.

---

## 11. Gesture Recognition

| Gesture | Robotic Hand Action |
|---------|---------------------|
| Open Palm | Opens all fingers |
| Fist | Closes all fingers |
| Thumbs Up | Opens thumb |
| Victory | Opens index and middle fingers |
| Pointing | Opens index finger |
| Pinky | Opens little finger |
| Custom Gesture | Follows individual finger positions |

---

## 12. Project Working Principle

1. Camera captures the user's hand.
2. OpenCV processes the camera frame.
3. MediaPipe identifies 21 hand landmarks.
4. Gesture recognition determines which fingers are extended.
5. Hand mapping converts finger states into servo angles.
6. PCA9685 generates PWM signals.
7. Servo motors move the robotic fingers.

---

## 13. Troubleshooting

### Camera Not Detected

Check:

```bash
rpicam-hello
```

For USB cameras, verify the camera index and connection.

### PCA9685 Not Detected

Check:

```bash
i2cdetect -y 1
```

Check SDA, SCL, VCC, and GND wiring.

### Servo Not Moving

Check external 5V power, common ground, channel assignments, and servo wiring.

### MediaPipe Installation Error

Verify Python version, 64-bit OS, and ARM64 wheel compatibility.

### Robotic Finger Moves in Reverse

Adjust OPEN_ANGLES and CLOSED_ANGLES in config.py.

---

## 14. Safety

- Use an external regulated servo supply.
- Keep fingers away from moving linkages.
- Begin calibration with the robotic hand unloaded.
- Never force a servo beyond its mechanical limits.
- Disconnect power before changing servo wiring.

---

## 15. Future Improvements

- Two-hand gesture recognition.
- Advanced gesture classification.
- Wireless robotic hand control.
- Voice-controlled movements.
- Custom gesture learning.
- Web-based monitoring dashboard.
- Real-time gesture recording.

---

## Developed By

VJaYa Robotics

Learn Robotics. Build Intelligence. Create the Future.
