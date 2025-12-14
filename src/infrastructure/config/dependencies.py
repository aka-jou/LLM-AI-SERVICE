from ..adapters.ml import ModelLoader, KMeansAdapter, LSTMAdapter
from ..persistence.repositories import CattleRepository, EventRepository, PredictionRepositoryImpl
from ...application.services import ClusteringServiceImpl, ForecastingServiceImpl
from ...application.use_cases import (
    ClusterCattleUseCase,
    BatchClusterUseCase,
    PredictEstrusUseCase,
    BatchPredictEstrusUseCase
)
from .database import get_db
from .settings import settings


_kmeans_model = None
_kmeans_scaler = None
_cluster_names = None

_lstm_model = None
_lstm_scaler = None
_lstm_seq_length = None


def load_models():
    global _kmeans_model, _kmeans_scaler, _cluster_names
    global _lstm_model, _lstm_scaler, _lstm_seq_length
    
    print('Cargando modelos ML...')
    
    _kmeans_model, _kmeans_scaler, _cluster_names = ModelLoader.load_kmeans_model(
        settings.KMEANS_MODEL_PATH
    )
    
    _lstm_model, _lstm_scaler, _lstm_seq_length = ModelLoader.load_lstm_model(
        settings.LSTM_MODEL_PATH
    )
    
    print('Modelos ML cargados correctamente')


def get_kmeans_adapter():
    return KMeansAdapter(_kmeans_model, _kmeans_scaler, _cluster_names)


def get_lstm_adapter():
    return LSTMAdapter(_lstm_model, _lstm_scaler, _lstm_seq_length)


def get_cattle_repository(db = next(get_db())):
    return CattleRepository(db)


def get_event_repository(db = next(get_db())):
    return EventRepository(db)


def get_prediction_repository(db = next(get_db())):
    return PredictionRepositoryImpl(db)


def get_clustering_service():
    return ClusteringServiceImpl(
        get_kmeans_adapter(),
        get_cattle_repository(),
        get_event_repository()
    )


def get_forecasting_service():
    return ForecastingServiceImpl(
        get_lstm_adapter(),
        get_cattle_repository(),
        get_event_repository()
    )


def get_cluster_cattle_use_case():
    return ClusterCattleUseCase(
        get_clustering_service(),
        get_prediction_repository()
    )


def get_batch_cluster_use_case():
    return BatchClusterUseCase(
        get_clustering_service(),
        get_prediction_repository()
    )


def get_predict_estrus_use_case():
    return PredictEstrusUseCase(
        get_forecasting_service(),
        get_prediction_repository()
    )


def get_batch_predict_estrus_use_case():
    return BatchPredictEstrusUseCase(
        get_forecasting_service(),
        get_prediction_repository()
    )