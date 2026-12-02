
import argparse
import logging
import time
import cv2

from config import (
    APP_NAME,
    CAMERA_SOURCE,
    INSPECTION_INTERVAL,
    DISPLAY_WINDOW,
    LOG_LEVEL,
    ensure_directories
)

from camera.camera_manager import CameraManager
from detection.defect_detector import DefectDetector
from inspection.inspection_manager import InspectionManager
from reports.database import InspectionDatabase
from reports.report_generator import ReportGenerator


def setup_logging():
    logging.basicConfig(
        level=getattr(logging, LOG_LEVEL.upper(), logging.INFO),
        format="%(asctime)s | %(levelname)s | %(message)s"
    )


def main():
    parser = argparse.ArgumentParser(
        description="AI Industrial Defect Detection System"
    )

    parser.add_argument(
        "--camera",
        default=CAMERA_SOURCE,
        help="Camera source: 0, 1, or picamera"
    )

    parser.add_argument(
        "--mode",
        choices=["auto", "hailo", "opencv"],
        default="auto",
        help="Detection mode"
    )

    parser.add_argument(
        "--no-display",
        action="store_true",
        help="Run without displaying camera window"
    )

    parser.add_argument(
        "--once",
        action="store_true",
        help="Capture and inspect only one image"
    )

    args = parser.parse_args()

    setup_logging()
    ensure_directories()

    logging.info("=" * 55)
    logging.info(APP_NAME)
    logging.info("=" * 55)

    database = InspectionDatabase()
    report_generator = ReportGenerator(database)

    camera = CameraManager(source=args.camera)

    detector = DefectDetector(mode=args.mode)

    inspection_manager = InspectionManager(
        detector=detector,
        database=database,
        report_generator=report_generator
    )

    show_display = DISPLAY_WINDOW and not args.no_display

    try:
        camera.start()

        logging.info("Camera started successfully.")
        logging.info("Detection mode: %s", detector.active_mode)

        last_inspection = 0
        frame_count = 0

        while True:

            frame = camera.read()

            if frame is None:
                logging.warning("No camera frame received.")
                time.sleep(0.2)
                continue

            frame_count += 1

            current_time = time.time()

            if (
                args.once
                or current_time - last_inspection >= INSPECTION_INTERVAL
            ):

                result = inspection_manager.inspect(frame)

                if result:
                    logging.info(
                        "Inspection #%s | Result: %s | Defects: %s",
                        result["inspection_id"],
                        result["status"],
                        result["defect_count"]
                    )

                last_inspection = current_time

            display_frame = inspection_manager.get_latest_frame()

            if display_frame is None:
                display_frame = frame

            if show_display:

                cv2.imshow(
                    APP_NAME,
                    display_frame
                )

                key = cv2.waitKey(1) & 0xFF

                if key == ord("q"):
                    logging.info("Shutdown requested.")
                    break

                elif key == ord("s"):
                    path = camera.save_frame(frame)
                    logging.info("Image saved: %s", path)

                elif key == ord("r"):
                    report_path = report_generator.generate_daily_report()
                    logging.info("Report generated: %s", report_path)

            if args.once:
                break

    except KeyboardInterrupt:
        logging.info("Application interrupted.")

    except Exception:
        logging.exception("Application error.")

    finally:

        camera.stop()

        if show_display:
            cv2.destroyAllWindows()

        logging.info("Generating final inspection report.")

        report_generator.generate_daily_report()

        database.close()

        logging.info("Application stopped.")


if __name__ == "__main__":
    main()
