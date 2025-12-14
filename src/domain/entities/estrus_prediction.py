from dataclasses import dataclass
from datetime import datetime
from typing import Optional


@dataclass
class EstrusPrediction:
    cattle_id: str
    last_estrus_date: datetime
    predicted_next_estrus: datetime
    predicted_interval: float
    days_until_estrus: int
    avg_interval: float
    std_interval: float
    alert_level: str
    confidence: Optional[float] = None