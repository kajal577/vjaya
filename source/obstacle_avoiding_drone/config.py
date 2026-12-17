from pathlib import Path
import yaml

DEFAULTS = {
    "app": {"log_level": "INFO", "loop_period_s": 0.10},
    "lidar": {
        "port": "/dev/serial0", "baudrate": 115200, "timeout_s": 0.15,
        "min_strength": 20, "max_distance_m": 12.0,
        "stale_after_s": 0.5,
    },
    "flight_controller": {
        "connection": "udpin:127.0.0.1:14550",
        "heartbeat_timeout_s": 3.0,
    },
    "obstacle_detection": {
        "stop_distance_m": 1.5, "caution_distance_m": 3.0,
        "minimum_quality": 20, "stale_after_s": 0.5,
    },
    "navigation": {"allow_advisory_only": True},
    "simulation": {
        "distances_m": [5.0, 4.2, 3.4, 2.7, 2.0, 1.3, 0.9, 1.8, 3.5, 5.0],
        "quality": 100, "step_period_s": 0.35,
    },
}

def _merge(base, override):
    for key, value in (override or {}).items():
        if isinstance(value, dict) and isinstance(base.get(key), dict):
            _merge(base[key], value)
        else:
            base[key] = value
    return base

def load_config(path: str = "drone_config.yaml") -> dict:
    config = {k: (v.copy() if isinstance(v, dict) else v) for k, v in DEFAULTS.items()}
    file_path = Path(path)
    if file_path.exists():
        with file_path.open("r", encoding="utf-8") as handle:
            user_config = yaml.safe_load(handle) or {}
        _merge(config, user_config)
    return config
