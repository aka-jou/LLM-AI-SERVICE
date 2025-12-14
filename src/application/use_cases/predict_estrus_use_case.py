from datetime import datetime
from ..services.forecasting_service_impl import ForecastingServiceImpl
from ...domain.entities import EstrusPrediction, MLPrediction
from ...domain.ports import PredictionRepository


class PredictEstrusUseCase:
    
    def __init__(
        self,
        forecasting_service: ForecastingServiceImpl,
        prediction_repository: PredictionRepository
    ):
        self.forecasting_service = forecasting_service
        self.prediction_repository = prediction_repository
    
    def execute(self, cattle_id: str) -> EstrusPrediction:
        
        prediction = self.forecasting_service.predict_estrus(cattle_id)
        
        ml_prediction = MLPrediction(
            id=None,
            cattle_id=prediction.cattle_id,
            prediction_type='estrus',
            score=prediction.predicted_interval,
            explanation=f'Proximo celo en {prediction.days_until_estrus} dias - {prediction.alert_level}',
            created_at=datetime.now()
        )
        
        self.prediction_repository.save(ml_prediction)
        
        return prediction