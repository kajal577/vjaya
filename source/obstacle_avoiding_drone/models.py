from dataclasses import dataclass
from typing import Optional

@dataclass(frozen=True)
class DistanceReading:
    distance_m: Optional[float]
    quality: int
    timestamp: float
    valid: bool
    source: str

@dataclass(frozen=True)
class ObstacleAssessment:
    status: str
    distance_m: Optional[float]
    reason: str

@dataclass(frozen=True)
class NavigationAdvice:
    action: str
    reason: str
