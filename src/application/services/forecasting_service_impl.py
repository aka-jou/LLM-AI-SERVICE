from typing import List
from datetime import datetime, timedelta
import numpy as np
from ...domain.ports import ForecastingService
from ...domain.entities import EstrusPrediction
from ...domain.exceptions import CattleNotFoundException, InsufficientDataException
from ...infrastructure.adapters.ml import LSTMAdapter
from ...infrastructure.persistence.repositories import CattleRepository, EventRepository


class ForecastingServiceImpl(ForecastingService):
    
    def __init__(
        self,
        lstm_adapter: LSTMAdapter,
        cattle_repository: CattleRepository,
        event_repository: EventRepository
    ):
        self.lstm_adapter = lstm_adapter
        self.cattle_repository = cattle_repository
        self.event_repository = event_repository
    
    def predict_estrus(self, cattle_id: str) -> EstrusPrediction:
        
        cattle = self.cattle_repository.get_cattle_by_id(cattle_id)
        
        if not cattle:
            raise CattleNotFoundException(f'Ganado {cattle_id} no encontrado')
        
        estrus_events = self.event_repository.get_estrus_intervals(cattle_id)
        
        if len(estrus_events) < 10:
            raise InsufficientDataException(f'Ganado {cattle_id} necesita minimo 10 ciclos registrados')
        
        intervals = np.array([event['days_since_last_estrus'] for event in estrus_events])
        last_estrus_date = estrus_events[-1]['event_date']
        
        predicted_interval = self.lstm_adapter.predict(intervals)
        
        predicted_next_estrus = last_estrus_date + timedelta(days=int(predicted_interval))
        days_until = (predicted_next_estrus - datetime.now()).days
        
        alert_level = self._calculate_alert_level(days_until, intervals.std())
        
        return EstrusPrediction(
            cattle_id=cattle_id,
            last_estrus_date=last_estrus_date,
            predicted_next_estrus=predicted_next_estrus,
            predicted_interval=float(predicted_interval),
            days_until_estrus=days_until,
            avg_interval=float(intervals.mean()),
            std_interval=float(intervals.std()),
            alert_level=alert_level
        )
    
    def predict_ranch_estrus(self, ranch_id: str) -> List[EstrusPrediction]:
        
        cattle_list = self.cattle_repository.get_ranch_cattle_ids(ranch_id)
        
        results = []
        
        for cattle_id in cattle_list:
            try:
                prediction = self.predict_estrus(cattle_id)
                results.append(prediction)
            except Exception as e:
                print(f'Error predicting estrus for cattle {cattle_id}: {str(e)}')
                continue
        
        return results
    
    def _calculate_alert_level(self, days_until: int, std_interval: float) -> str:
        
        if days_until <= 3:
            return 'Urgente'
        elif days_until <= 7:
            return 'Proximo'
        elif std_interval > 5:
            return 'Irregular'
        else:
            return 'Normal'