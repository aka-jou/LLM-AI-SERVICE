from fastapi import APIRouter, Depends, HTTPException
from ....application.use_cases import ClusterCattleUseCase, BatchClusterUseCase
from ....domain.exceptions import CattleNotFoundException, InsufficientDataException, ModelException
from .schemas import (
    ClusterCattleRequest,
    ClusterRanchRequest,
    ClusterCattleResponse,
    BatchClusterResponse,
    ErrorResponse
)


router = APIRouter(prefix="/ai/clustering", tags=["clustering"])


def get_cluster_cattle_use_case():
    from ....infrastructure.config.dependencies import get_cluster_cattle_use_case
    return get_cluster_cattle_use_case()


def get_batch_cluster_use_case():
    from ....infrastructure.config.dependencies import get_batch_cluster_use_case
    return get_batch_cluster_use_case()


@router.post("/cluster-cattle", response_model=ClusterCattleResponse)
def cluster_cattle(
    request: ClusterCattleRequest,
    use_case: ClusterCattleUseCase = Depends(get_cluster_cattle_use_case)
):
    try:
        result = use_case.execute(request.cattle_id)
        
        return ClusterCattleResponse(
            cattle_id=result.cattle_id,
            cluster=result.cluster,
            cluster_name=result.cluster_name,
            current_weight_kg=result.current_weight_kg,
            avg_weight_gain_kg_per_month=result.avg_weight_gain_kg_per_month,
            health_score=result.health_score,
            efficiency_score=result.efficiency_score,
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


@router.post("/cluster-ranch", response_model=BatchClusterResponse)
def cluster_ranch(
    request: ClusterRanchRequest,
    use_case: BatchClusterUseCase = Depends(get_batch_cluster_use_case)
):
    try:
        results = use_case.execute(request.ranch_id)
        
        cluster_responses = [
            ClusterCattleResponse(
                cattle_id=r.cattle_id,
                cluster=r.cluster,
                cluster_name=r.cluster_name,
                current_weight_kg=r.current_weight_kg,
                avg_weight_gain_kg_per_month=r.avg_weight_gain_kg_per_month,
                health_score=r.health_score,
                efficiency_score=r.efficiency_score,
                confidence=r.confidence
            )
            for r in results
        ]
        
        return BatchClusterResponse(
            total_cattle=len(cluster_responses),
            clustered=len(cluster_responses),
            results=cluster_responses
        )
        
    except ModelException as e:
        raise HTTPException(status_code=500, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error interno: {str(e)}")