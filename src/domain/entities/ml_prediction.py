from dataclasses import dataclass
from datetime import datetime
from typing import Optional


@dataclass
class MLPrediction:
    id: Optional[str]
    cattle_id: str
    prediction_type: str
    score: float
    explanation: str
    created_at: datetime