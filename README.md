# PearlCard Backend (FastAPI)

## Quickstart

```bash
# 1) Create & activate a virtual env (recommended)
python -m venv .venv
# Windows PowerShell:
# .venv\Scripts\Activate.ps1
# macOS/Linux:
# source .venv/bin/activate

# 2) Install dependencies
pip install -r requirements.txt

# 3) Run the API
uvicorn app.main:app --reload --port 8000
# API docs:
#   http://127.0.0.1:8000/docs
```

### Endpoints
- `GET /api/v1/zones` → available configured zones
- `POST /api/v1/fare/calculate` → body:
```json
{
  "journeys": [
    {"from_zone": 1, "to_zone": 2},
    {"from_zone": 3, "to_zone": 3}
  ]
}
```
Response:
```json
{
  "journeys": [
    {"from_zone": 1, "to_zone": 2, "fare": 55},
    {"from_zone": 3, "to_zone": 3, "fare": 30}
  ],
  "total_fare": 85
}
```

### Configure fares
Edit `fare_matrix.json`. Add new zones or pairs as needed:
```json
{
  "1": {"1": 40, "2": 55, "3": 65, "4": 75},
  "2": {"1": 55, "2": 35, "3": 45, "4": 60},
  "3": {"1": 65, "2": 45, "3": 30, "4": 55},
  "4": {"1": 75, "2": 60, "3": 55, "4": 25}
}
```
The engine will accept either `A -> B` or `B -> A` if one is present.
