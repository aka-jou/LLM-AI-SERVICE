from pydantic import BaseModel
from datetime import datetime
from typing import Optional


class ClusterCattleRequest(BaseModel):
    cattle_id: str


class ClusterRanchRequest(BaseModel):
    ranch_id: str


class ClusterCattleResponse(BaseModel):
    cattle_id: str
    cluster: int
    cluster_name: str
    current_weight_kg: float
    avg_weight_gain_kg_per_month: float
    health_score: int
    efficiency_score: float
    confidence: Optional[float] = None


class BatchClusterResponse(BaseModel):
    total_cattle: int
    clustered: int
    results: list[ClusterCattleResponse]


class PredictEstrusRequest(BaseModel):
    cattle_id: str


class PredictRanchEstrusRequest(BaseModel):
    ranch_id: str


class PredictEstrusResponse(BaseModel):
    cattle_id: str
    last_estrus_date: datetime
    predicted_next_estrus: datetime
    predicted_interval: float
    days_until_estrus: int
    avg_interval: float
    std_interval: float
    alert_level: str
    confidence: Optional[float] = None


class BatchPredictEstrusResponse(BaseModel):
    total_cattle: int
    predictions_generated: int
    urgent_alerts: int
    upcoming_alerts: int
    results: list[PredictEstrusResponse]


class ErrorResponse(BaseModel):
    error: str
    detail: str