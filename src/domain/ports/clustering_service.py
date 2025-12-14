from abc import ABC, abstractmethod
from typing import List
from ..entities import CattleCluster


class ClusteringService(ABC):
    
    @abstractmethod
    def cluster_cattle(self, cattle_id: str) -> CattleCluster:
        pass
    
    @abstractmethod
    def cluster_ranch_cattle(self, ranch_id: str) -> List[CattleCluster]:
        pass