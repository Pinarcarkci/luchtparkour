from fastapi import FastAPI
from pydantic import BaseModel #for unreal
#pydantic controleert of de binnenkomende gegevens kloppen
from fastapi.middleware.cors import CORSMiddleware #bepaalt welke websites de API mogen aanroepen


app = FastAPI()

# Voeg CORS middleware toe
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],  #Alleen de Vue-website mag de API aanroepen
    allow_methods=["*"], #alle methodes zijn toegestaan (GET,POST,PUT,DELETE)
    allow_headers=["*"],
)

speler = {"player_id": 1, "coins": 0}

class MuntMelding(BaseModel):
    player_id: int
    

@app.get("/api/health")
def health():
    return {"status": "ok"}

@app.get("/api/players/1")
def get_speler():
    return speler

@app.post("/api/coins/pickup")
def munt_opgepakt(melding: MuntMelding):
    speler["coins"] = speler["coins"] + 1
    return speler