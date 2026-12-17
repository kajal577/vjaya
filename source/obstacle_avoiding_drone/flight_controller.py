import logging
import threading
import time
from dataclasses import dataclass

log = logging.getLogger(__name__)

@dataclass(frozen=True)
class FlightControllerState:
    connected: bool
    last_heartbeat: float
    system_status: str
    mode: str

class FlightControllerMonitor:
    """MAVLink heartbeat monitor only. Intentionally sends no commands."""
    def __init__(self, config: dict, simulation: bool = False):
        self.config = config
        self.simulation = simulation
        self.connection = None
        self._thread = None
        self._stop = threading.Event()
        self._lock = threading.Lock()
        self._last_heartbeat = 0.0
        self._system_status = "UNKNOWN"
        self._mode = "UNKNOWN"

    def start(self):
        if self.simulation:
            self._last_heartbeat = time.monotonic()
            self._system_status = "SIMULATED"
            self._mode = "SIM"
            return
        try:
            from pymavlink import mavutil
        except ImportError as exc:
            raise RuntimeError("pymavlink is missing. Run: pip install -r requirements.txt") from exc
        self.connection = mavutil.mavlink_connection(self.config["connection"])
        self._thread = threading.Thread(target=self._reader, daemon=True)
        self._thread.start()
        log.info("Waiting for MAVLink heartbeat on %s", self.config["connection"])

    def _reader(self):
        from pymavlink import mavutil
        while not self._stop.is_set():
            try:
                msg = self.connection.recv_match(type="HEARTBEAT", blocking=True, timeout=1)
                if msg is None:
                    continue
                with self._lock:
                    self._last_heartbeat = time.monotonic()
                    self._system_status = str(msg.system_status)
                    self._mode = mavutil.mode_string_v10(msg)
            except Exception:
                log.exception("MAVLink receive error")
                time.sleep(1)

    def snapshot(self) -> FlightControllerState:
        with self._lock:
            last = self._last_heartbeat
            status = self._system_status
            mode = self._mode
        connected = (self.simulation or
                     (last > 0 and time.monotonic() - last
                      <= float(self.config["heartbeat_timeout_s"])))
        return FlightControllerState(connected, last, status, mode)

    def close(self):
        self._stop.set()
        if self.connection is not None:
            self.connection.close()
        if self._thread and self._thread.is_alive():
            self._thread.join(timeout=2)
