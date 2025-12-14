import pandas as pd
from typing import Tuple
from ....domain.exceptions import ModelNotLoadedException, ModelPredictionException


class KMeansAdapter:
    
    def __init__(self, model, scaler, cluster_names: dict):
        self.model = model
        self.scaler = scaler
        self.cluster_names = cluster_names
        
        if self.model is None or self.scaler is None:
            raise ModelNotLoadedException('KMeans model o scaler no cargado')
    
    def predict(self, features: pd.DataFrame) -> Tuple[int, str]:
        
        try:
            features_scaled = self.scaler.transform(features)
            
            cluster = self.model.predict(features_scaled)[0]
            
            cluster_name = self.cluster_names.get(int(cluster), 'Desconocido')
            
            return int(cluster), cluster_name
            
        except Exception as e:
            raise ModelPredictionException(f'Error en prediccion KMeans: {str(e)}')