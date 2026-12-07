from fastapi import FastAPI,Query

# print("Imported !!!")
app = FastAPI()
@app.get("/health")
def health_check():
    return{
        "status" : "Healthy",
        "message" : "Weather app running successfully"
    }

@app.get("/weather")
def get_weather(city : str = Query(...,min_length = 2,max_length = 100)):
    return {
        "city" : city
    }