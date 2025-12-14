from sqlalchemy.orm import Session
from typing import List, Optional
from ....domain.ports import PredictionRepository
from ....domain.entities import MLPrediction
from ..models import PredictionModel
import uuid


class PredictionRepositoryImpl(PredictionRepository):
    
    def __init__(self, db: Session):
        self.db = db
    
    def save(self, prediction: MLPrediction) -> MLPrediction:
        
        db_prediction = PredictionModel(
            id=str(uuid.uuid4()),
            cattle_id=prediction.cattle_id,
            prediction_type=prediction.prediction_type,
            score=prediction.score,
            explanation=prediction.explanation,
            created_at=prediction.created_at
        )
        
        self.db.add(db_prediction)
        self.db.commit()
        self.db.refresh(db_prediction)
        
        return MLPrediction(
            id=db_prediction.id,
            cattle_id=db_prediction.cattle_id,
            prediction_type=db_prediction.prediction_type,
            score=float(db_prediction.score),
            explanation=db_prediction.explanation,
            created_at=db_prediction.created_at
        )
    
    def find_by_cattle_id(self, cattle_id: str, prediction_type: str) -> Optional[MLPrediction]:
        
        db_prediction = self.db.query(PredictionModel).filter(
            PredictionModel.cattle_id == cattle_id,
            PredictionModel.prediction_type == prediction_type
        ).order_by(PredictionModel.created_at.desc()).first()
        
        if not db_prediction:
            return None
        
        return MLPrediction(
            id=db_prediction.id,
            cattle_id=db_prediction.cattle_id,
            prediction_type=db_prediction.prediction_type,
            score=float(db_prediction.score),
            explanation=db_prediction.explanation,
            created_at=db_prediction.created_at
        )
    
    def find_by_ranch_id(self, ranch_id: str, prediction_type: str) -> List[MLPrediction]:
        
        from ..models import CattleModel
        
        db_predictions = self.db.query(PredictionModel).join(
            CattleModel,
            PredictionModel.cattle_id == CattleModel.id
        ).filter(
            CattleModel.ranch_id == ranch_id,
            PredictionModel.prediction_type == prediction_type
        ).order_by(PredictionModel.created_at.desc()).all()
        
        return [
            MLPrediction(
                id=p.id,
                cattle_id=p.cattle_id,
                prediction_type=p.prediction_type,
                score=float(p.score),
                explanation=p.explanation,
                created_at=p.created_at
            )
            for p in db_predictions
        ]