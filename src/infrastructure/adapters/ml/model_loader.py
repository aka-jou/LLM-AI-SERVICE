import pickle
import json
from pathlib import Path
import keras
from datetime import datetime


class ModelLoader:
    
    @staticmethod
    def load_kmeans_model(base_path: str = 'models/clustering'):
        
        model_path = Path(base_path) / 'kmeans_model.pkl'
        scaler_path = Path(base_path) / 'scaler.pkl'
        metadata_path = Path(base_path) / 'cluster_metadata.json'
        
        try:
            with open(model_path, 'rb') as f:
                loaded = pickle.load(f)
                
                if isinstance(loaded, dict):
                    model = loaded.get('model') or loaded.get('kmeans')
                    if model is None:
                        raise ValueError('Modelo KMeans no encontrado en archivo pickle')
                else:
                    model = loaded
            
            with open(scaler_path, 'rb') as f:
                loaded_scaler = pickle.load(f)
                
                if isinstance(loaded_scaler, dict):
                    scaler = loaded_scaler.get('scaler')
                    if scaler is None:
                        raise ValueError('Scaler no encontrado en archivo pickle')
                else:
                    scaler = loaded_scaler
            
            with open(metadata_path, 'r') as f:
                metadata = json.load(f)
            
            cluster_names = metadata.get('cluster_names', {})
            cluster_names = {int(k): v for k, v in cluster_names.items()}
            
            print(f'[{datetime.now().strftime("%Y-%m-%d %H:%M:%S")}] [MODEL_LOADER] Modelo KMeans cargado desde {base_path}')
            
            return model, scaler, cluster_names
            
        except FileNotFoundError as e:
            print(f'[{datetime.now().strftime("%Y-%m-%d %H:%M:%S")}] [MODEL_LOADER] [ERROR] Archivo no encontrado: {str(e)}')
            raise
        except Exception as e:
            print(f'[{datetime.now().strftime("%Y-%m-%d %H:%M:%S")}] [MODEL_LOADER] [ERROR] Error cargando KMeans: {str(e)}')
            raise
    
    @staticmethod
    def load_lstm_model(base_path: str = 'models/forecasting'):
        
        model_path = Path(base_path) / 'lstm_estrus_model.h5'
        metadata_path = Path(base_path) / 'lstm_metadata.pkl'
        
        try:
            model = keras.models.load_model(model_path, compile=False)
            
            with open(metadata_path, 'rb') as f:
                metadata = pickle.load(f)
            
            scaler = metadata.get('scaler')
            seq_length = metadata.get('seq_length', 5)
            
            print(f'[{datetime.now().strftime("%Y-%m-%d %H:%M:%S")}] [MODEL_LOADER] Modelo LSTM cargado desde {base_path}')
            
            return model, scaler, seq_length
            
        except FileNotFoundError as e:
            print(f'[{datetime.now().strftime("%Y-%m-%d %H:%M:%S")}] [MODEL_LOADER] [ERROR] Archivo no encontrado: {str(e)}')
            raise
        except Exception as e:
            print(f'[{datetime.now().strftime("%Y-%m-%d %H:%M:%S")}] [MODEL_LOADER] [ERROR] Error cargando LSTM: {str(e)}')
            raise