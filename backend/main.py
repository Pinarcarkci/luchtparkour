from fastapi import FastAPI, HTTPException
from pydantic import BaseModel  # controleert of de binnenkomende gegevens kloppen
from fastapi.middleware.cors import CORSMiddleware  # bepaalt welke websites de API mogen aanroepen
import sqlite3  # database die standaard in Python zit

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],  # alleen de Vue-website mag de API aanroepen
    allow_methods=["*"],
    allow_headers=["*"],
)

DATABASE = "luchtparkour.db"  # dit bestand wordt automatisch gemaakt


def maak_database():
    con = sqlite3.connect(DATABASE)
    con.execute(
        "CREATE TABLE IF NOT EXISTS spelers ("
        "player_id INTEGER PRIMARY KEY, "
        "coins INTEGER NOT NULL DEFAULT 0)"
    )
    # testspeler 1 aanmaken als die nog niet bestaat
    con.execute("INSERT OR IGNORE INTO spelers (player_id, coins) VALUES (1, 0)")
    con.commit()
    con.close()


def haal_speler_op(player_id: int):
    con = sqlite3.connect(DATABASE)
    rij = con.execute(
        "SELECT player_id, coins FROM spelers WHERE player_id = ?", (player_id,)
    ).fetchone()
    con.close()
    if rij is None:
        raise HTTPException(status_code=404, detail="Speler niet gevonden")
    return {"player_id": rij[0], "coins": rij[1]}


maak_database()  # draait één keer bij het starten van de API


class MuntMelding(BaseModel):
    player_id: int


@app.get("/api/health")
def health():
    return {"status": "ok"}


@app.get("/api/players/{player_id}")
def get_speler(player_id: int):
    return haal_speler_op(player_id)


@app.post("/api/coins/pickup")
def munt_opgepakt(melding: MuntMelding):
    con = sqlite3.connect(DATABASE)
    con.execute(
        "UPDATE spelers SET coins = coins + 1 WHERE player_id = ?", (melding.player_id,)
    )
    con.commit()
    con.close()
    return haal_speler_op(melding.player_id)