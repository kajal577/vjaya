
# AI Autonomous Security Patrol Robot

An autonomous mobile security robot built using Raspberry Pi 5,
ROS 2 Jazzy, Camera, LiDAR and OpenCV.

## Features

- Autonomous patrol waypoint management
- ROS 2 navigation integration
- LiDAR obstacle monitoring
- OpenCV human detection
- Restricted-zone intrusion event handling
- Security image capture
- Security event logging
- Browser-based monitoring dashboard
- Robot movement control through ROS 2

## Hardware Requirements

- Raspberry Pi 5
- Raspberry Pi Camera Module 3 or USB camera
- ROS 2 compatible 2D LiDAR
- Differential-drive robot chassis
- DC geared motors
- Motor driver
- Battery and power management system

## Software Requirements

- Ubuntu 24.04
- Python 3.12
- ROS 2 Jazzy
- Nav2
- OpenCV
- NumPy

## Installation

### 1. Update Ubuntu

```bash
sudo apt update
sudo apt upgrade -y
```

### 2. Install ROS 2 Jazzy

Follow the official installation instructions:

https://docs.ros.org/en/jazzy/Installation.html

### 3. Install ROS 2 packages

```bash
sudo apt install -y \
ros-jazzy-desktop \
ros-jazzy-navigation2 \
ros-jazzy-nav2-bringup \
ros-jazzy-slam-toolbox \
ros-jazzy-rplidar-ros \
ros-jazzy-tf-transformations \
python3-colcon-common-extensions \
python3-opencv \
python3-numpy
```

Install the appropriate LiDAR driver for your actual hardware.

### 4. Create Python environment

```bash
python3 -m venv --system-site-packages venv
source venv/bin/activate
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

### 6. Configure environment

```bash
cp .env.example .env
```

Edit `.env` according to your camera, LiDAR and robot configuration.

### 7. Source ROS 2

```bash
source /opt/ros/jazzy/setup.bash
```

### 8. Start the robot navigation stack

Start the appropriate robot drivers, SLAM/localization and Nav2.

The robot must publish:

- /scan
- /odom

Nav2 must provide:

- /navigate_to_pose

The robot must also accept velocity commands on:

- /cmd_vel

Verify that these topics match your actual robot configuration.

### 9. Start the application

```bash
python3 main.py
```

### 10. Open the dashboard

On the Raspberry Pi:

http://127.0.0.1:8080

## Project Structure

```text
AI_AUTONOMOUS_SECURITY_PATROL_ROBOT/
│
├── main.py
├── config.py
├── requirements.txt
├── README.md
├── .env.example
│
├── navigation/
├── perception/
├── security/
├── ros2/
├── dashboard/
│
└── storage/
    ├── captured_images/
    ├── security_events/
    └── patrol_logs/
```

## Storage

### captured_images/

Stores captured security images.

### security_events/

Stores human detection and security event records.

### patrol_logs/

Stores patrol history.

## Important Notes

1. Configure Nav2 and robot localization before autonomous movement.
2. Verify motor direction and emergency stop operation.
3. Test obstacle stopping at low speed before enabling patrol.
4. Configure LiDAR mounting position and sensor frame.
5. Camera-based human detection is not identity recognition.
6. Restricted-zone intrusion detection requires map-coordinate
   localization of camera detections.
7. The dashboard binds to localhost by default. Do not expose it
   to an untrusted network without authentication and encryption.
8. Keep a physical emergency stop available.

## License

Educational and robotics development project.

Developed for VJaYa Robotics.
