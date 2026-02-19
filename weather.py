from fastapi import APIRouter, HTTPException
from weather_service import get_current_weather, get_forecast, get_all_cities

router = APIRouter(prefix="/weather", tags=["Weather"])


@router.get("/cities")
def list_cities():
    return {"cities": get_all_cities()}


@router.get("/{city}")
def current_weather(city: str):
    data = get_current_weather(city)
    if not data:
        raise HTTPException(status_code=404, detail=f"'{city}' tapılmadı.")
    return data


@router.get("/{city}/forecast")
def weather_forecast(city: str):
    data = get_forecast(city)
    if not data:
        raise HTTPException(status_code=404, detail=f"'{city}' tapılmadı.")
    return {"city": city, "forecast": data}