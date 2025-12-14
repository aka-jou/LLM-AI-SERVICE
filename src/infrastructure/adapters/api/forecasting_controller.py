from fastapi import APIRouter, Depends, HTTPException
from ....application.use_cases import PredictEstrusUseCase, BatchPredictEstrusUseCase
from ....domain.exceptions import CattleNotFoundException, InsufficientDataException, ModelException
from .schemas import (
    PredictEstrusRequest,
    PredictRanchEstrusRequest,
    PredictEstrusResponse,
    BatchPredictEstrusResponse,
    ErrorResponse
)


router = APIRouter(prefix="/ai/forecasting", tags=["forecasting"])


def get_predict_estrus_use_case():
    from ....infrastructure.config.dependencies import get_predict_estrus_use_case
    return get_predict_estrus_use_case()


def get_batch_predict_estrus_use_case():
    from ....infrastructure.config.dependencies import get_batch_predict_estrus_use_case
    return get_batch_predict_estrus_use_case()


@router.post("/predict-estrus", response_model=PredictEstrusResponse)
def predict_estrus(
    request: PredictEstrusRequest,
    use_case: PredictEstrusUseCase = Depends(get_predict_estrus_use_case)
):
    try:
        result = use_case.execute(request.cattle_id)
        
        return PredictEstrusResponse(
            cattle_id=result.cattle_id,
            last_estrus_date=result.last_estrus_date,
            predicted_next_estrus=result.predicted_next_estrus,
            predicted_interval=result.predicted_interval,
            days_until_estrus=result.days_until_estrus,
            avg_interval=result.avg_interval,
            std_interval=result.std_interval,
            alert_level=result.alert_level,
            confidence=result.confidence
        )
        
    except CattleNotFoundException as e:
        raise HTTPException(status_code=404, detail=str(e))
    except InsufficientDataException as e:
        raise HTTPException(status_code=400, detail=str(e))
    except ModelException as e:
        raise HTTPException(status_code=500, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error interno: {str(e)}")


@router.post("/predict-ranch-estrus", response_model=BatchPredictEstrusResponse)
def predict_ranch_estrus(
    request: PredictRanchEstrusRequest,
    use_case: BatchPredictEstrusUseCase = Depends(get_batch_predict_estrus_use_case)
):
    try:
        results = use_case.execute(request.ranch_id)
        
        prediction_responses = [
            PredictEstrusResponse(
                cattle_id=r.cattle_id,
                last_estrus_date=r.last_estrus_date,
                predicted_next_estrus=r.predicted_next_estrus,
                predicted_interval=r.predicted_interval,
                days_until_estrus=r.days_until_estrus,
                avg_interval=r.avg_interval,
                std_interval=r.std_interval,
                alert_level=r.alert_level,
                confidence=r.confidence
            )
            for r in results
        ]
        
        urgent_count = sum(1 for r in results if r.alert_level == 'Urgente')
        upcoming_count = sum(1 for r in results if r.alert_level == 'Proximo')
        
        return BatchPredictEstrusResponse(
            total_cattle=len(prediction_responses),
            predictions_generated=len(prediction_responses),
            urgent_alerts=urgent_count,
            upcoming_alerts=upcoming_count,
            results=prediction_responses
        )
        
    except ModelException as e:
        raise HTTPException(status_code=500, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error interno: {str(e)}")