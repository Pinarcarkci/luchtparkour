# Luchtparkour API (FastAPI)

Backend voor de low-poly luchtparkour game (Unreal) en de website (Vue).
Sprint 4 – MVP Complete: account (registreren, inloggen, koppelcode). Gegevens staan in SQLite.

## Starten

| Stap | Commando |
|---|---|
| 1. Virtuele omgeving | `python -m venv .venv` |
| 2. Activeren (Windows) | `.venv\Scripts\activate` |
| 3. Pakketten | `pip install -r requirements.txt` |
| 4. API starten (alleen eigen pc) | `uvicorn app.main:app --reload` |
| 4b. API starten (team in de klas) | `uvicorn app.main:app --reload --host 0.0.0.0` |
| 5. Testen in browser | http://127.0.0.1:8000/docs |
| 6. Automatische tests | `pytest` |

Bij de eerste start wordt `luchtparkour.db` (SQLite) gemaakt met testspeler `1` en 3 skins.
Opnieuw beginnen (ook na een wijziging in de tabellen!): API stoppen, `luchtparkour.db` verwijderen, opnieuw starten.

**Team in de klas (4b):** anderen gebruiken `http://<jouw-ip>:8000` (IP: `ipconfig`). Windows-firewall moet poort 8000 toestaan.

## Endpoints

Zie [docs/api-afspraken.md](docs/api-afspraken.md).

| Methode | Endpoint |
|---|---|
| GET | `/api/health` |
| GET | `/api/players/{player_id}` |
| POST | `/api/coins/pickup` |
| GET | `/api/skins` |
| POST | `/api/register` |
| POST | `/api/login` |
| POST | `/api/game/koppel` |

## Verbinding testen

### Vue (Bjarne)
```js
const API = "http://127.0.0.1:8000";

const speler = await fetch(`${API}/api/players/1`).then(r => r.json());
console.log(speler.coins);

const skins = await fetch(`${API}/api/skins`).then(r => r.json());
```
CORS staat open voor `http://localhost:5173` (Vite). Andere poort? Start met:
`CORS_ORIGINS=http://localhost:3000 uvicorn app.main:app --reload`

### Unreal (Alex)
| Instelling | Waarde |
|---|---|
| Plugin | VaRest (Blueprint) of HTTP-module (C++) |
| URL | `http://127.0.0.1:8000/api/coins/pickup` |
| Methode | POST |
| Header | `Content-Type: application/json` |
| Body | `{"player_id": 1, "pickup_id": "<poging-id>-<munt-naam>"}` |
| Tonen | `coins` uit de response |

### Handmatig (curl)
```bash
curl http://127.0.0.1:8000/api/health
curl -X POST http://127.0.0.1:8000/api/coins/pickup -H "Content-Type: application/json" -d "{\"player_id\": 1, \"pickup_id\": \"test-munt_01\"}"
curl http://127.0.0.1:8000/api/players/1
```

## Structuur

| Bestand | Inhoud |
|---|---|
| `app/main.py` | App, CORS, endpoints |
| `app/models.py` | Databasetabellen |
| `app/schemas.py` | Gegevensformaten (in/uit) |
| `app/database.py` | Databaseverbinding |
| `app/seed.py` | Testgegevens |
| `tests/test_api.py` | Tests |
