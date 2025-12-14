from datetime import datetime
from ..services.clustering_service_impl import ClusteringServiceImpl
from ...domain.entities import CattleCluster, MLPrediction
from ...domain.ports import PredictionRepository


class ClusterCattleUseCase:
    
    def __init__(
        self,
        clustering_service: ClusteringServiceImpl,
        prediction_repository: PredictionRepository
    ):
        self.clustering_service = clustering_service
        self.prediction_repository = prediction_repository
    
    def execute(self, cattle_id: str) -> CattleCluster:
        
        cluster_result = self.clustering_service.cluster_cattle(cattle_id)
        
        ml_prediction = MLPrediction(
            id=None,
            cattle_id=cluster_result.cattle_id,
            prediction_type='cluster',
            score=float(cluster_result.cluster),
            explanation=cluster_result.cluster_name,
            created_at=datetime.now()
        )
        
        self.prediction_repository.save(ml_prediction)
        
        return cluster_result