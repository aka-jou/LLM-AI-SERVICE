from abc import ABC, abstractmethod
from typing import List
from ..entities import EstrusPrediction


class ForecastingService(ABC):
    
    @abstractmethod
    def predict_estrus(self, cattle_id: str) -> EstrusPrediction:
        pass
    
    @abstractmethod
    def predict_ranch_estrus(self, ranch_id: str) -> List[EstrusPrediction]:
        pass