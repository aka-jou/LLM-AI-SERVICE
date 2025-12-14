from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from .infrastructure.adapters.api import clustering_router, forecasting_router
from .infrastructure.config.dependencies import load_models
from .infrastructure.config.settings import settings


app = FastAPI(
    title="Bovara Intelligence Service",
    description="API de Machine Learning para clustering y forecasting de ganado",
    version="1.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.on_event("startup")
async def startup_event():
    print("Iniciando Intelligence Service...")
    load_models()
    print("Intelligence Service iniciado correctamente")


@app.get("/")
def read_root():
    return {
        "service": "Bovara Intelligence Service",
        "version": "1.0.0",
        "status": "running"
    }


@app.get("/health")
def health_check():
    return {"status": "healthy"}


app.include_router(clustering_router)
app.include_router(forecasting_router)


if __name__ == "__main__":
    import uvicorn
    
    uvicorn.run(
        "src.main:app",
        host=settings.API_HOST,
        port=settings.API_PORT,
        reload=settings.DEBUG
    )