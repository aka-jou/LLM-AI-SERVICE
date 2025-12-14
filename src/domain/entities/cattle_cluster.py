from dataclasses import dataclass
from typing import Optional


@dataclass
class CattleCluster:
    cattle_id: str
    cluster: int
    cluster_name: str
    current_weight_kg: float
    avg_weight_gain_kg_per_month: float
    health_score: int
    efficiency_score: float
    confidence: Optional[float] = None