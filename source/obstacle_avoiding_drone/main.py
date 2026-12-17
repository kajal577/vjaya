import argparse
import logging
import signal
import time

from config import load_config
from flight_controller import FlightControllerMonitor
from obstacle_detection import ObstacleDetector
from navigation import NavigationAdvisor
from sensor_manager import SimulatedSensor, TFminiSReader

def setup_logging(level: str) -> None:
    logging.basicConfig(
        level=getattr(logging, level.upper(), logging.INFO),
        format="%(asctime)s | %(levelname)s | %(name)s | %(message)s",
    )

def main() -> int:
    parser = argparse.ArgumentParser(
        description="VJaYa Obstacle-Avoiding Drone - simulation/read-only monitoring"
    )
    parser.add_argument("--mode", choices=("sim", "hardware"), default="sim",
                        help="sim is the safe default; hardware reads sensors/telemetry only")
    parser.add_argument("--config", default="drone_config.yaml")
    parser.add_argument("--once", action="store_true", help="print one sensor cycle and exit")
    args = parser.parse_args()

    cfg = load_config(args.config)
    setup_logging(cfg["app"]["log_level"])
    log = logging.getLogger("vijaya.main")

    if args.mode == "sim":
        sensor = SimulatedSensor(cfg["simulation"])
        fc = FlightControllerMonitor(cfg["flight_controller"], simulation=True)
        log.warning("SIMULATION MODE: no real hardware is connected.")
    else:
        sensor = TFminiSReader(cfg["lidar"])
        fc = FlightControllerMonitor(cfg["flight_controller"], simulation=False)
        log.warning("HARDWARE MONITOR MODE: telemetry is READ-ONLY; no flight commands are sent.")
        log.warning("Remove propellers during bench testing. Keep the aircraft restrained and unarmed.")

    detector = ObstacleDetector(cfg["obstacle_detection"])
    advisor = NavigationAdvisor(cfg["navigation"])

    try:
        sensor.start()
        fc.start()
        while True:
            reading = sensor.read()
            state = fc.snapshot()
            assessment = detector.assess(reading)
            advice = advisor.recommend(assessment, state)

            distance = "NO DATA" if reading.distance_m is None else f"{reading.distance_m:.2f} m"
            print(
                f"MODE={args.mode.upper():8} "
                f"LIDAR={distance:8} "
                f"QUALITY={reading.quality!s:>5} "
                f"OBSTACLE={assessment.status:12} "
                f"ADVICE={advice.action:18} "
                f"FCU={'CONNECTED' if state.connected else 'NO LINK'}"
            )
            if advice.reason:
                print(f"  Reason: {advice.reason}")

            if args.once:
                break
            time.sleep(cfg["app"]["loop_period_s"])
    except KeyboardInterrupt:
        log.info("Stopping monitor.")
    finally:
        sensor.close()
        fc.close()
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
