# Luchtparkour API – Sprint 2

## Starten

| Stap | Commando |
|---|---|
| Virtuele omgeving maken | `python -m venv .venv` |
| Scripts toestaan | `Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass` |
| Activeren | `.venv\Scripts\activate` |
| Pakketten installeren | `pip install fastapi uvicorn` |
| Naar backend-map | `cd backend` |
| API starten | `uvicorn main:app --reload` |
| Testen | http://127.0.0.1:8000/docs |

## Endpoints

| Methode | Endpoint | Gebruikt door | Doel |
|---|---|---|---|
| GET | `/api/health` | Unreal + Vue | Verbinding testen |
| GET | `/api/players/1` | Vue | Muntensaldo ophalen |
| POST | `/api/coins/pickup` | Unreal | Opgepakte munt doorgeven |

## Gegevensformaten (afspraken)

**GET `/api/health`** → `{"status": "ok"}`

**GET `/api/players/1`** → `{"player_id": 1, "coins": 0}`

**POST `/api/coins/pickup`**
- Unreal stuurt: `{"player_id": 1}`
- API stuurt terug: `{"player_id": 1, "coins": 1}`

## Let op
- Gegevens staan tijdelijk in het geheugen (nog geen database). Na herstarten is het saldo weer 0.
- Testspeler heeft altijd `player_id` 1.
- Vue moet draaien op `http://localhost:5173` (CORS).