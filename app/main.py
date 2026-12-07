from fastapi import FastAPI,Query,HTTPException
import os
import httpx
from dotenv import load_dotenv


load_dotenv()
OPENWEATHER_API_KEY = os.getenv("OPENWEATHER_API_KEY")
BASE_URL = "https://api.openweathermap.org/data/2.5/weather"
app = FastAPI()
@app.get("/health")
def health_check():
    return{
        "status" : "Healthy",
        "message" : "Weather app running successfully"
    }

@app.get("/weather")
async def get_weather(city : str = Query(...,min_length = 2,max_length = 100)):
    if not OPENWEATHER_API_KEY:
        raise HTTPException(status_code = 500,detail="OpenWeather API key is not configured.")
    params = {
        "q":city,
        "appid":OPENWEATHER_API_KEY,
        "units":"metric"
    }
    async with httpx.AsyncClient(timeout = 10.0) as client:
        try:
            response = await client.get(BASE_URL, params=params)
        except httpx.RequestError:
            raise HTTPException(status_code = 503,detail="Unable to reach OpenWeather service.")

    if response.status_code == 404:
        raise HTTPException(status_code=404, detail=f"City '{city}' not found.")
    if response.status_code == 401:
        raise HTTPException(status_code=401, detail="Invalid or inactive OpenWeather API key.")
    if response.status_code != 200:
        raise HTTPException(status_code=response.status_code, detail="Failed to fetch weather data.")

    data = response.json()

    return {
        "city": data["name"],
        "country": data["sys"]["country"],
        "temperature_celsius": data["main"]["temp"],
        "feels_like_celsius": data["main"]["feels_like"],
        "humidity_percent": data["main"]["humidity"],
        "condition": data["weather"][0]["main"],
        "description": data["weather"][0]["description"],
        "wind_speed_mps": data["wind"]["speed"]
    }