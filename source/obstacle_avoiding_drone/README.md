# VJaYa Robotics — Obstacle-Avoiding Drone

Hardware target:
- Pixhawk 6C flight controller
- Benewake TFmini-S LiDAR
- Raspberry Pi 4 companion computer

## Safety boundary

This starter project is **simulation-first and read-only**. It reads a TFmini-S
range stream and (optionally) a MAVLink heartbeat. It does not arm, take off,
change modes, steer, send velocity/position setpoints, or land the aircraft.
The navigation module prints recommendations only.

A single TFmini-S is one range measurement in one direction. It cannot see
around obstacles or prove that a detour is clear. Real autonomous avoidance
requires a suitable multi-direction/depth sensing arrangement and a flight
stack configured and validated for that sensor arrangement. Do not treat this
program as a flight-ready collision-avoidance system.

## 1. Install on Raspberry Pi OS

```bash
sudo apt update
sudo apt install -y python3-venv python3-pip
mkdir -p ~/obstacle_avoiding_drone
cd ~/obstacle_avoiding_drone
# Copy the project files into this folder.
python3 -m venv .venv
source .venv/bin/activate
pip install --upgrade pip
pip install -r requirements.txt
```

## 2. Run simulation first

No Pixhawk or LiDAR is required for this step:

```bash
python main.py --mode sim
```

One cycle:

```bash
python main.py --mode sim --once
```

The simulator cycles through distances to demonstrate CLEAR, CAUTION and STOP
advisories. It is not a flight dynamics simulator.

## 3. TFmini-S bench test

Use a regulated 5V supply for the TFmini-S. Connect:
- TFmini-S red (+5V) -> regulated 5V supply
- TFmini-S black (GND) -> supply ground and Raspberry Pi GND
- TFmini-S green (TXD) -> Raspberry Pi UART RX (GPIO15 / physical pin 10)
- TFmini-S white (RXD) -> leave disconnected for this read-only test

The TFmini-S UART default is 115200 baud, 8 data bits, no parity, 1 stop bit.
Its standard output is a 9-byte frame beginning `0x59 0x59`; distance is
reported in centimetres and the checksum is the low 8 bits of the sum of the
first eight bytes.

**Electrical caution:** Raspberry Pi GPIO UART is 3.3V logic and is not 5V
tolerant. Confirm the sensor TX logic level and use an appropriate level
shifter if required by the exact sensor revision. Do not power the LiDAR from
the Pi 3.3V pin. Enable the Pi UART and disable the serial login console.
Check the actual device path with `ls -l /dev/serial*`.

Update `lidar.port` in `drone_config.yaml` if needed, then run:

```bash
python main.py --mode hardware
```

## 4. Pixhawk 6C telemetry monitor

Start with simulation/SITL and configure the simulator to send MAVLink UDP
telemetry to `127.0.0.1:14550`. The app only waits for HEARTBEAT messages.

For a physical bench link, prefer a supported USB connection from Pixhawk to
the Pi and identify the actual device with `ls /dev/ttyACM*`. Set
`flight_controller.connection` to a suitable pymavlink connection string,
for example `serial:/dev/ttyACM0:57600`, only after verifying the actual baud
rate and telemetry configuration.

Pixhawk 6C TELEM ports use 3.3V UART signals. If wiring a TELEM port directly
to the Pi UART, cross TX/RX and share ground; verify pinout for your exact
carrier/connector. Do not connect the Pixhawk 5V pin to Pi GPIO. Avoid using
the same serial port for both LiDAR and Pixhawk telemetry.

## 5. Hardware mode

```bash
python main.py --mode hardware
```

This mode reads the TFmini-S and monitors the Pixhawk heartbeat. It still
sends no MAVLink control messages. Keep propellers removed for bench tests.

## 6. Tests

```bash
python -m unittest discover -s tests -v
```

## 7. Before any flight integration

1. Identify whether Pixhawk 6C is running PX4 or ArduPilot and record firmware versions.
2. Verify TFmini-S serial output with the manufacturer's PC tool or a serial monitor.
3. Verify sensor mounting direction, field of view, minimum range, maximum range,
   signal strength and blind spots.
4. Validate the sensor and failsafe behavior in the flight stack's official SITL.
5. Use the official firmware-supported proximity/obstacle interface; do not assume
   that sending raw range data to an arbitrary MAVLink message enables avoidance.
6. Add redundant sensing and test failure modes before considering flight.
7. Follow local aviation rules and conduct supervised tests in an approved area.

## Files

- `main.py`: command-line application
- `config.py`: YAML configuration loader
- `models.py`: shared data classes
- `sensor_manager.py`: TFmini-S parser, serial reader and simulator
- `obstacle_detection.py`: range classification
- `navigation.py`: advisory-only decision logic
- `flight_controller.py`: read-only MAVLink heartbeat monitor
- `tests/`: parser tests
