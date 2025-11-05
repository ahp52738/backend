from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from .schemas import DailyRequest, DailyResponse, JourneyWithFare
from .fare_engine import FareEngine
import json, os

app = FastAPI(
    title="PearlCard Fare API",
    version="1.0.0",
    description="Calculates metro fares per journey and total daily fare."
)

# CORS for local React dev server
origins = ["http://localhost:5173", "http://127.0.0.1:5173"]
app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Load fare matrix
MATRIX_PATH = os.path.join(os.path.dirname(__file__), "..", "fare_matrix.json")
with open(MATRIX_PATH, "r") as f:
    matrix = json.load(f)
engine = FareEngine(matrix)

@app.get("/api/v1/zones")
def list_zones():
    return {"zones": engine.available_zones()}

@app.post("/api/v1/fare/calculate", response_model=DailyResponse)
def calculate_fare(payload: DailyRequest):
    journeys_with_fare = []
    total = 0
    for j in payload.journeys:
        try:
            fare = engine.get_fare(j.from_zone, j.to_zone)
        except KeyError as e:
            raise HTTPException(status_code=400, detail=str(e))
        journeys_with_fare.append(JourneyWithFare(from_zone=j.from_zone, to_zone=j.to_zone, fare=fare))
        total += fare
    return DailyResponse(journeys=journeys_with_fare, total_fare=total)
