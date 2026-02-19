from cache import cache_with_ttl

WEATHER = {
    "baku":     {"city": "Bakı",     "temp": 24, "condition": "Partly Cloudy"},
    "london":   {"city": "London",   "temp": 13, "condition": "Rainy"},
    "paris":    {"city": "Paris",    "temp": 18, "condition": "Sunny"},
    "tokyo":    {"city": "Tokyo",    "temp": 28, "condition": "Humid"},
    "new york": {"city": "New York", "temp": 20, "condition": "Clear"},
}

FORECAST = {
    "baku": [
        {"day": "Monday",    "high": 25, "low": 18, "condition": "Sunny"},
        {"day": "Tuesday",   "high": 23, "low": 17, "condition": "Cloudy"},
        {"day": "Wednesday", "high": 21, "low": 15, "condition": "Rainy"},
    ],
    "london": [
        {"day": "Monday",    "high": 14, "low": 9,  "condition": "Rainy"},
        {"day": "Tuesday",   "high": 12, "low": 8,  "condition": "Cloudy"},
        {"day": "Wednesday", "high": 15, "low": 10, "condition": "Partly Cloudy"},
    ],
    "paris": [
        {"day": "Monday",    "high": 20, "low": 13, "condition": "Sunny"},
        {"day": "Tuesday",   "high": 19, "low": 12, "condition": "Sunny"},
        {"day": "Wednesday", "high": 17, "low": 11, "condition": "Cloudy"},
    ],
    "tokyo": [
        {"day": "Monday",    "high": 29, "low": 22, "condition": "Humid"},
        {"day": "Tuesday",   "high": 30, "low": 23, "condition": "Sunny"},
        {"day": "Wednesday", "high": 27, "low": 21, "condition": "Rainy"},
    ],
    "new york": [
        {"day": "Monday",    "high": 22, "low": 15, "condition": "Clear"},
        {"day": "Tuesday",   "high": 20, "low": 14, "condition": "Cloudy"},
        {"day": "Wednesday", "high": 18, "low": 12, "condition": "Rainy"},
    ],
}


@cache_with_ttl(ttl=30)
def get_current_weather(city: str):
    return WEATHER.get(city.lower())


@cache_with_ttl(ttl=60)
def get_forecast(city: str):
    return FORECAST.get(city.lower())


def get_all_cities():
    return list(WEATHER.keys())