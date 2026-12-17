import logging
import random
import time
from collections import deque

from models import DistanceReading

log = logging.getLogger(__name__)

class TFminiSParser:
    """Parser for Benewake TFmini-S standard 9-byte UART frames (distance in cm)."""
    FRAME_LENGTH = 9
    HEADER = 0x59

    def __init__(self, min_strength: int = 20, max_distance_m: float = 12.0):
        self.buffer = bytearray()
        self.min_strength = min_strength
        self.max_distance_m = max_distance_m

    def feed(self, data: bytes):
        self.buffer.extend(data)
        readings = []
        while len(self.buffer) >= self.FRAME_LENGTH:
            header_index = self.buffer.find(bytes((self.HEADER, self.HEADER)))
            if header_index < 0:
                self.buffer.clear()
                break
            if header_index:
                del self.buffer[:header_index]
            if len(self.buffer) < self.FRAME_LENGTH:
                break

            frame = self.buffer[:self.FRAME_LENGTH]
            checksum = sum(frame[:8]) & 0xFF
            if checksum != frame[8]:
                del self.buffer[0]
                continue

            distance_cm = frame[2] | (frame[3] << 8)
            strength = frame[4] | (frame[5] << 8)
            del self.buffer[:self.FRAME_LENGTH]

            distance_m = distance_cm / 100.0
            valid = (
                distance_cm > 0
                and strength >= self.min_strength
                and distance_m <= self.max_distance_m
            )
            readings.append(DistanceReading(
                distance_m=distance_m if valid else None,
                quality=strength,
                timestamp=time.monotonic(),
                valid=valid,
                source="TFmini-S",
            ))
        return readings

class TFminiSReader:
    def __init__(self, config: dict):
        self.config = config
        self.serial = None
        self.latest = DistanceReading(None, 0, 0.0, False, "TFmini-S")

    def start(self):
        try:
            import serial
        except ImportError as exc:
            raise RuntimeError("pyserial is missing. Run: pip install -r requirements.txt") from exc

        self.serial = serial.Serial(
            port=self.config["port"],
            baudrate=int(self.config["baudrate"]),
            bytesize=serial.EIGHTBITS,
            parity=serial.PARITY_NONE,
            stopbits=serial.STOPBITS_ONE,
            timeout=float(self.config["timeout_s"]),
        )
        log.info("TFmini-S opened on %s at %s baud",
                 self.config["port"], self.config["baudrate"])

    def read(self) -> DistanceReading:
        if self.serial is None:
            raise RuntimeError("Sensor not started")
        parser = getattr(self, "_parser", None)
        if parser is None:
            self._parser = TFminiSParser(
                min_strength=int(self.config["min_strength"]),
                max_distance_m=float(self.config["max_distance_m"]),
            )
            parser = self._parser

        data = self.serial.read(64)
        for reading in parser.feed(data):
            self.latest = reading

        if time.monotonic() - self.latest.timestamp > float(self.config["stale_after_s"]):
            return DistanceReading(None, self.latest.quality, self.latest.timestamp,
                                   False, "TFmini-S (stale)")
        return self.latest

    def close(self):
        if self.serial and self.serial.is_open:
            self.serial.close()

class SimulatedSensor:
    def __init__(self, config: dict):
        self.distances = deque(config["distances_m"])
        self.quality = int(config["quality"])
        self.period = float(config["step_period_s"])
        self.last_update = 0.0
        self.current = float(self.distances[0])

    def start(self):
        self.last_update = time.monotonic()

    def read(self) -> DistanceReading:
        now = time.monotonic()
        if now - self.last_update >= self.period:
            self.current = float(self.distances[0])
            self.distances.rotate(-1)
            self.last_update = now
        return DistanceReading(self.current, self.quality, now, True, "SIMULATED")
    def close(self):
        pass
