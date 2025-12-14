from typing import List
import numpy as np
import pandas as pd
from ...domain.ports import ClusteringService
from ...domain.entities import CattleCluster
from ...domain.exceptions import CattleNotFoundException, InsufficientDataException
from ...infrastructure.adapters.ml import KMeansAdapter
from ...infrastructure.persistence.repositories import CattleRepository, EventRepository


class ClusteringServiceImpl(ClusteringService):
    
    def __init__(
        self,
        kmeans_adapter: KMeansAdapter,
        cattle_repository: CattleRepository,
        event_repository: EventRepository
    ):
        self.kmeans_adapter = kmeans_adapter
        self.cattle_repository = cattle_repository
        self.event_repository = event_repository
        self.feature_names = [
            'current_weight_kg',
            'avg_weight_gain_kg_per_month',
            'health_score',
            'efficiency_score',
            'body_condition_avg'
        ]
    
    def cluster_cattle(self, cattle_id: str) -> CattleCluster:
        
        cattle_data = self.cattle_repository.get_cattle_with_stats(cattle_id)
        
        if not cattle_data:
            raise CattleNotFoundException(f'Ganado {cattle_id} no encontrado')
        
        if cattle_data['total_weight_records'] < 3:
            raise InsufficientDataException(f'Ganado {cattle_id} no tiene suficientes registros')
        
        features_df = pd.DataFrame([[
            cattle_data['current_weight_kg'],
            cattle_data['avg_weight_gain_kg_per_month'],
            cattle_data['health_score'],
            cattle_data['efficiency_score'],
            cattle_data['body_condition_avg']
        ]], columns=self.feature_names)
        
        cluster, cluster_name = self.kmeans_adapter.predict(features_df)
        
        return CattleCluster(
            cattle_id=cattle_id,
            cluster=int(cluster),
            cluster_name=cluster_name,
            current_weight_kg=cattle_data['current_weight_kg'],
            avg_weight_gain_kg_per_month=cattle_data['avg_weight_gain_kg_per_month'],
            health_score=cattle_data['health_score'],
            efficiency_score=cattle_data['efficiency_score']
        )
    
    def cluster_ranch_cattle(self, ranch_id: str) -> List[CattleCluster]:
        
        cattle_list = self.cattle_repository.get_ranch_cattle_with_stats(ranch_id)
        
        results = []
        
        for cattle_data in cattle_list:
            try:
                if cattle_data['total_weight_records'] >= 3:
                    features_df = pd.DataFrame([[
                        cattle_data['current_weight_kg'],
                        cattle_data['avg_weight_gain_kg_per_month'],
                        cattle_data['health_score'],
                        cattle_data['efficiency_score'],
                        cattle_data['body_condition_avg']
                    ]], columns=self.feature_names)
                    
                    cluster, cluster_name = self.kmeans_adapter.predict(features_df)
                    
                    results.append(CattleCluster(
                        cattle_id=cattle_data['cattle_id'],
                        cluster=int(cluster),
                        cluster_name=cluster_name,
                        current_weight_kg=cattle_data['current_weight_kg'],
                        avg_weight_gain_kg_per_month=cattle_data['avg_weight_gain_kg_per_month'],
                        health_score=cattle_data['health_score'],
                        efficiency_score=cattle_data['efficiency_score']
                    ))
            except Exception:
                continue
        
        return results