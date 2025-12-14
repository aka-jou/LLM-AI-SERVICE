from abc import ABC, abstractmethod
from typing import List, Optional
from ..entities import MLPrediction


class PredictionRepository(ABC):
    
    @abstractmethod
    def save(self, prediction: MLPrediction) -> MLPrediction:
        pass
    
    @abstractmethod
    def find_by_cattle_id(self, cattle_id: str, prediction_type: str) -> Optional[MLPrediction]:
        pass
    
    @abstractmethod
    def find_by_ranch_id(self, ranch_id: str, prediction_type: str) -> List[MLPrediction]:
        pass