from fastapi import FastAPI
from weather import router as weather_router
from weather_service import get_current_weather, get_forecast

app = FastAPI(title="Weather API")

app.include_router(weather_router)


@app.get("/")
def root():
    return {"message": "Weather API işləyir", "docs": "/docs"}


@app.delete("/cache")
def clear_cache():
    get_current_weather.clear_cache()
    get_forecast.clear_cache()
    return {"message": "Cache təmizləndi"}
