
# SMART AIR POLLUTION MONITORING NETWORK

An advanced Raspberry Pi-based environmental monitoring system that
measures air pollution, tracks GPS coordinates, and displays live
air quality information on a geographical dashboard.

## 1. Project Overview

The Smart Air Pollution Monitoring Network collects environmental
data using multiple sensors connected to a Raspberry Pi.

The system monitors:

- PM2.5 particulate matter
- PM10 particulate matter
- CO2 concentration
- GPS coordinates
- Air Quality Index (AQI)

Sensor readings are stored in an SQLite database and displayed
through a Flask-powered web dashboard.

## 2. Hardware Requirements

- Raspberry Pi 5 (recommended)
- PMS5003 particulate matter sensor
- MH-Z19B CO2 sensor
- USB GPS receiver
- USB-to-TTL serial adapters if required
- Jumper wires
- Power supply
- microSD card

## 3. Software Requirements

- Raspberry Pi OS
- Python 3.10 or newer
- Flask
- PySerial
- pynmea2
- SQLite
- Leaflet.js
- OpenStreetMap

## 4. Features

- Live air pollution monitoring
- PM2.5 and PM10 detection
- CO2 concentration monitoring
- GPS location tracking
- Estimated PM2.5-based US EPA AQI
- Interactive geographical dashboard
- Pollution warning notifications
- Historical database storage
- Environmental statistics
- Multiple monitoring station support can be
  added using networked devices and a central server

## 5. Installation

Clone or copy the project onto your Raspberry Pi.

Open the project directory:

    cd SMART_AIR_POLLUTION_MONITORING_NETWORK

Create a virtual environment:

    python3 -m venv venv

Activate it:

    source venv/bin/activate

Install dependencies:

    pip install -r requirements.txt

Create your environment file:

    cp .env.example .env

Edit the sensor serial ports:

    nano .env

## 6. Raspberry Pi UART Configuration

Enable UART using:

    sudo raspi-config

Navigate to:

    Interface Options
    Serial Port

Disable the serial login shell and enable serial hardware.

Reboot:

    sudo reboot

For UART access, ensure the Raspberry Pi user has permission
to access the serial devices.

For example:

    sudo usermod -aG dialout $USER

Log out and log back in.

## 7. Hardware Connections

### PMS5003

| PMS5003 | Raspberry Pi |
|---|---|
| VCC | Suitable 5V supply |
| GND | GND |
| TX | UART RX (GPIO15) |
| RX | UART TX (GPIO14) |

### MH-Z19B

| MH-Z19B | USB-to-TTL adapter |
|---|---|
| VIN | Suitable 5V supply |
| GND | GND |
| TX | Adapter RX |
| RX | Adapter TX |

Connect the USB-to-TTL adapter to the Raspberry Pi.

### GPS Module

Connect the USB GPS receiver to a Raspberry Pi USB port.

## 8. Important Serial Configuration

Configure each sensor with its own serial device.

Example:

    PM25_PORT=/dev/serial0
    CO2_PORT=/dev/ttyUSB0
    GPS_PORT=/dev/ttyACM0

Your actual device names may differ.

Do not connect multiple sensors to the same UART unless
you use an appropriate multiplexer or separate interfaces.

Check connected devices using:

    ls -l /dev/serial* /dev/ttyUSB* /dev/ttyACM*

## 9. Run the Application

Activate the virtual environment:

    source venv/bin/activate

Start the monitoring network:

    python main.py

Open a browser on the Raspberry Pi:

    http://localhost:5000

To access it from another device on the same network:

    http://RASPBERRY_PI_IP:5000

## 10. Dashboard API

Latest sensor readings:

    /api/latest

Historical readings:

    /api/history

Monitoring statistics:

    /api/statistics

System status:

    /api/health

## 11. Database

The SQLite database is automatically created at:

    storage/pollution_data/pollution.db

Historical sensor readings are stored with timestamps and GPS
coordinates.

## 12. AQI Information

The dashboard calculates an estimated PM2.5-based US EPA AQI.

It is not an official Indian CPCB AQI calculation.
For official Indian AQI reporting, implement the CPCB
pollutant-specific calculation and required pollutant sensors.

## 13. Safety and Deployment

- Use suitable regulated power supplies for sensors.
- Verify UART voltage compatibility.
- Do not connect 5V serial signals directly to Raspberry Pi GPIO.
- Keep sensor inlets unobstructed.
- Calibrate and validate sensors before using readings
  for public health decisions.
- Protect the dashboard before exposing it to the internet.
- Use HTTPS and authentication for remote deployment.

## 14. Project Developer

VJaYa Robotics

Smart Air Pollution Monitoring Network

Built using Raspberry Pi, Python, sensors, GPS and Flask.
