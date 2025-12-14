from typing import List
from datetime import datetime
from ..services.clustering_service_impl import ClusteringServiceImpl
from ...domain.entities import CattleCluster, MLPrediction
from ...domain.ports import PredictionRepository


class BatchClusterUseCase:
    
    def __init__(
        self,
        clustering_service: ClusteringServiceImpl,
        prediction_repository: PredictionRepository
    ):
        self.clustering_service = clustering_service
        self.prediction_repository = prediction_repository
    
    def execute(self, ranch_id: str) -> List[CattleCluster]:
        
        cluster_results = self.clustering_service.cluster_ranch_cattle(ranch_id)
        
        for cluster_result in cluster_results:
            ml_prediction = MLPrediction(
                id=None,
                cattle_id=cluster_result.cattle_id,
                prediction_type='cluster',
                score=float(cluster_result.cluster),
                explanation=cluster_result.cluster_name,
                created_at=datetime.now()
            )
            
            self.prediction_repository.save(ml_prediction)
        
        return cluster_results