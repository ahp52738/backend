import json, os
from app.fare_engine import FareEngine

def test_matrix():
    matrix_path = os.path.join(os.path.dirname(__file__), "..", "fare_matrix.json")
    with open(matrix_path) as f:
        matrix = json.load(f)
    engine = FareEngine(matrix)
    assert engine.get_fare(1,1) == 40
    assert engine.get_fare(2,2) == 35
    assert engine.get_fare(3,3) == 30
    assert engine.get_fare(1,2) == 55
    assert engine.get_fare(2,1) == 55
    assert engine.get_fare(1,3) == 65
    assert engine.get_fare(3,1) == 65
    assert engine.get_fare(2,3) == 45
    assert engine.get_fare(3,2) == 45
