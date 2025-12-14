# Bovara Intelligence Service

Servicio de Machine Learning para clustering de productividad y forecasting de celo en ganado bovino.

## Estructura del Proyecto

```
intelligence-service/
├── src/
│   ├── domain/              
│   ├── application/         
│   ├── infrastructure/      
│   └── main.py             
├── models/                  
├── tests/                   
├── requirements.txt         
├── .env                     
└── README.md               
```

## Instalacion

```bash
python -m venv venv
.\venv\Scripts\activate
pip install -r requirements.txt
```

## Configuracion

Crear archivo `.env` basado en `.env.example`:

```
DATABASE_URL=mysql+pymysql://user:password@localhost:3306/bovara_ops_db
KMEANS_MODEL_PATH=models/clustering
LSTM_MODEL_PATH=models/forecasting
API_HOST=0.0.0.0
API_PORT=8000
DEBUG=False
```

## Modelos ML

Colocar los modelos entrenados en:

```
models/
├── clustering/
│   ├── kmeans_model.pkl
│   ├── scaler.pkl
│   └── cluster_metadata.json
└── forecasting/
    ├── lstm_estrus_model.h5
    └── lstm_metadata.pkl
```

## Ejecucion

```bash
python src/main.py
```

O con uvicorn:

```bash
uvicorn src.main:app --host 0.0.0.0 --port 8000 --reload
```

## Endpoints

### Clustering

**POST /ai/clustering/cluster-cattle**

Request:
```json
{
  "cattle_id": "cattle-001"
}
```

Response:
```json
{
  "cattle_id": "cattle_0001",
  "cluster": 0,
  "cluster_name": "Alto Rendimiento",
  "current_weight_kg": 450.5,
  "avg_weight_gain_kg_per_month": 15.2,
  "health_score": 92,
  "efficiency_score": 0.45
}
```

**POST /ai/clustering/cluster-ranch**

Request:
```json
{
  "ranch_id": "ranch-001"
}
```

### Forecasting

**POST /ai/forecasting/predict-estrus**

Request:
```json
{
  "cattle_id": "cattle-001"
}
```

Response:
```json
{
  "cattle_id": "cattle_0001",
  "last_estrus_date": "2025-11-23T00:00:00",
  "predicted_next_estrus": "2025-12-13T00:00:00",
  "predicted_interval": 20.4,
  "days_until_estrus": 7,
  "avg_interval": 20.3,
  "std_interval": 1.6,
  "alert_level": "Proximo"
}
```

**POST /ai/forecasting/predict-ranch-estrus**

Request:
```json
{
  "ranch_id": "ranch-001"
}
```

## Documentacion

Swagger UI: http://localhost:8000/docs

ReDoc: http://localhost:8000/redoc

