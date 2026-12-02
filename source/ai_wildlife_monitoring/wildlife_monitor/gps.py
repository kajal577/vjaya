
import threading
import time


class GPSReader:

    def __init__(self, port, baud):

        self.port = port
        self.baud = baud

        self.latest = None
        self.running = False
        self.thread = None

    def start(self):

        try:
            import serial
            import pynmea2
        except ImportError as exc:
            raise RuntimeError(
                "Install pyserial and pynmea2 to use GPS."
            ) from exc

        self.running = True

        self.thread = threading.Thread(
            target=self._read_loop,
            daemon=True
        )

        self.thread.start()

    def _read_loop(self):

        import serial
        import pynmea2

        while self.running:

            try:

                with serial.Serial(
                    self.port,
                    self.baud,
                    timeout=2
                ) as gps:

                    while self.running:

                        line = gps.readline().decode(
                            "ascii",
                            errors="ignore"
                        ).strip()

                        if not line.startswith(
                            ("$GPGGA", "$GNGGA", "$GPRMC", "$GNRMC")
                        ):
                            continue

                        try:

                            msg = pynmea2.parse(line)

                            if (
                                getattr(msg, "latitude", 0)
                                and getattr(msg, "longitude", 0)
                            ):

                                self.latest = {
                                    "latitude": float(msg.latitude),
                                    "longitude": float(msg.longitude)
                                }

                        except pynmea2.ParseError:
                            pass

            except Exception as exc:

                print(f"[GPS] {exc}; retrying in 5 seconds.")

                time.sleep(5)

    def get_location(self):

        return self.latest

    def stop(self):

        self.running = False

        if self.thread:

            self.thread.join(timeout=3)
