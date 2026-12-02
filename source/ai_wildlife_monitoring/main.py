
import signal
import sys
import time
from datetime import datetime

from wildlife_monitor import config
from wildlife_monitor.camera import WildlifeCamera
from wildlife_monitor.detector import WildlifeDetector
from wildlife_monitor.gps import GPSReader
from wildlife_monitor.notifier import TelegramNotifier
from wildlife_monitor.storage import WildlifeStorage

running = True


def stop_handler(signum, frame):
    global running
    running = False


def main():
    global running

    signal.signal(signal.SIGINT, stop_handler)
    signal.signal(signal.SIGTERM, stop_handler)

    config.SAVE_DIR.mkdir(parents=True, exist_ok=True)

    camera = WildlifeCamera()
    detector = WildlifeDetector()
    storage = WildlifeStorage()
    notifier = TelegramNotifier()

    gps = GPSReader(config.GPS_PORT, config.GPS_BAUD) if config.GPS_ENABLED else None

    last_alert = {}

    try:
        if gps:
            gps.start()
            print("[GPS] Reader started.")

        camera.start()

        print("[SYSTEM] AI Wildlife Monitoring Started.")
        print("[SYSTEM] Press Ctrl+C to stop.")

        while running:

            started = time.time()

            frame = camera.read()

            if frame is None:
                print("[CAMERA] No frame received.")
                time.sleep(1)
                continue

            detections, annotated = detector.detect(frame)

            now = time.time()

            for item in detections:

                species = item["species"]
                confidence = item["confidence"]

                previous = last_alert.get(species, 0)

                if now - previous < config.DETECTION_COOLDOWN_SECONDS:
                    continue

                location = gps.get_location() if gps else None

                image_path = storage.save_detection(
                    annotated,
                    species,
                    confidence,
                    location
                )

                print(
                    f"[{datetime.now().isoformat(timespec='seconds')}] "
                    f"{species} ({confidence:.1%})"
                )

                notifier.send_detection(
                    image_path,
                    species,
                    confidence,
                    location
                )

                last_alert[species] = now

            elapsed = time.time() - started

            time.sleep(
                max(0, config.FRAME_INTERVAL_SECONDS - elapsed)
            )

    finally:
        camera.stop()

        if gps:
            gps.stop()

        print("[SYSTEM] Monitoring stopped.")


if __name__ == "__main__":

    try:
        main()

    except Exception as exc:
        print(f"[FATAL] {exc}")
        sys.exit(1)
