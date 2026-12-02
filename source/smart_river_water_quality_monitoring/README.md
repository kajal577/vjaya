
# Smart River Water Quality Monitoring

An IoT-based river water quality monitoring system using Raspberry Pi.

## Features

- Real-time pH monitoring
- Water turbidity monitoring
- Waterproof temperature measurement
- GPS location tracking
- Pollution threshold alerts
- SQLite data storage
- Live Flask dashboard
- Historical readings
- CSV report export
- Hardware simulation mode

## Hardware

- Raspberry Pi 5
- Analog pH sensor
- Turbidity sensor
- DS18B20 waterproof temperature sensor
- NEO-6M GPS module
- ADS1115 ADC
- Suitable power supply
- Waterproof enclosure

## Installation

Create a virtual environment:

    python3 -m venv venv

Activate it:

    source venv/bin/activate

Install dependencies:

    pip install -r requirements.txt

Copy environment configuration:

    cp .env.example .env

## Run in simulation mode

Keep:

    HARDWARE_MODE=mock

Start:

    python main.py

Open:

    http://localhost:5000

## Raspberry Pi hardware setup

Enable I2C and 1-Wire using Raspberry Pi configuration tools.

Enable UART for the GPS module.

Install the required dependencies:

    pip install -r requirements.txt

Edit .env:

    HARDWARE_MODE=real

Set the actual sensor calibration values and GPS serial port.

## ADS1115 channels

A0 = pH sensor output
A1 = Turbidity sensor output

## Database

SQLite database:

    storage/water_quality.db

## Reports

CSV reports are stored in:

    storage/reports/

## Logs

Application logs are stored in:

    storage/logs/

## Important

The pH and turbidity sensors must be calibrated before
their readings are used for environmental assessment.

ADS1115 inputs must never exceed their permitted voltage.

Use appropriate voltage conditioning for sensor outputs.

This project provides screening indicators and does not
replace certified laboratory water-quality testing.
