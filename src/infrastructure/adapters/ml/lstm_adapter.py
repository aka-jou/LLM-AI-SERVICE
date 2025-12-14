import numpy as np
import keras
from sklearn.preprocessing import MinMaxScaler
from ....domain.exceptions import ModelNotLoadedException, ModelPredictionException


class LSTMAdapter:
    
    def __init__(self, model, scaler: MinMaxScaler, seq_length: int = 5):
        self.model = model
        self.scaler = scaler
        self.seq_length = seq_length
        
        if self.model is None or self.scaler is None:
            raise ModelNotLoadedException('LSTM model o scaler no cargado')
    
    def predict(self, intervals: np.ndarray) -> float:
        
        try:
            if len(intervals) < self.seq_length:
                raise ModelPredictionException(f'Se necesitan al menos {self.seq_length} intervalos')
            
            last_sequence = intervals[-self.seq_length:]
            
            last_sequence_scaled = self.scaler.transform(last_sequence.reshape(-1, 1))
            
            last_sequence_reshaped = last_sequence_scaled.reshape(1, self.seq_length, 1)
            
            next_interval_scaled = self.model.predict(last_sequence_reshaped, verbose=0)
            
            next_interval = self.scaler.inverse_transform(next_interval_scaled)[0][0]
            
            return float(next_interval)
            
        except Exception as e:
            raise ModelPredictionException(f'Error en prediccion LSTM: {str(e)}')