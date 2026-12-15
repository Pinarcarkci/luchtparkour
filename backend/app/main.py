import hashlib
import os
import secrets
from contextlib import asynccontextmanager

from fastapi import Depends, FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy import select
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from . import models, schemas
from .database import Base, SessionLocal, engine, get_db
from .seed import seed

VERSIE = "0.3.0"  # Sprint 4 – MVP Complete (deel 1: account)


@asynccontextmanager
async def lifespan(app: FastAPI):
    # Bij het starten: tabellen aanmaken en testgegevens toevoegen.
    Base.metadata.create_all(bind=engine)
    with SessionLocal() as db:
        seed(db)
    yield


app = FastAPI(
    title="Luchtparkour API",
    description="Backend voor de low-poly luchtparkour game (Unreal) en de website (Vue).",
    version=VERSIE,
    lifespan=lifespan,
)

# CORS: zonder dit blokkeert de browser de aanroepen van de Vue-website.
# Unreal heeft hier geen last van, dat is geen browser.
cors_origins = os.getenv(
    "CORS_ORIGINS", "http://localhost:5173,http://127.0.0.1:5173"
).split(",")
app.add_middleware(
    CORSMiddleware,
    allow_origins=[origin.strip() for origin in cors_origins],
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/api/health", response_model=schemas.HealthOut, tags=["test"])
def health():
    """Test of de API draait. Handig als eerste verbindingstest vanuit Unreal en Vue."""
    return {"status": "ok", "service": "luchtparkour-api", "version": VERSIE}


@app.get("/api/players/{player_id}", response_model=schemas.PlayerOut, tags=["spelers"])
def get_player(player_id: int, db: Session = Depends(get_db)):
    """Spelersgegevens en muntensaldo. Gebruikt door de game (bij starten) en de website."""
    player = db.get(models.Player, player_id)
    if player is None:
        raise HTTPException(status_code=404, detail="Speler niet gevonden")
    return player


@app.post("/api/coins/pickup", response_model=schemas.CoinPickupOut, tags=["munten"])
def pickup_coin(data: schemas.CoinPickupIn, db: Session = Depends(get_db)):
    """Unreal stuurt dit bij elke opgepakte munt. Dezelfde pickup_id telt maar één keer."""
    player = db.get(models.Player, data.player_id)
    if player is None:
        raise HTTPException(status_code=404, detail="Speler niet gevonden")

    bestaand = db.scalar(
        select(models.CoinPickup).where(models.CoinPickup.pickup_id == data.pickup_id)
    )
    if bestaand is not None:
        if bestaand.player_id != data.player_id:
            raise HTTPException(
                status_code=409, detail="Deze pickup_id hoort bij een andere speler"
            )
        # Melding is al verwerkt (bijv. opnieuw verstuurd): niets bijschrijven.
        return {"player_id": player.id, "coins": player.coins, "already_processed": True}

    db.add(models.CoinPickup(pickup_id=data.pickup_id, player_id=player.id))
    player.coins += 1
    try:
        db.commit()
    except IntegrityError:
        # Twee gelijke meldingen tegelijk binnen: de tweede telt niet mee.
        db.rollback()
        db.refresh(player)
        return {"player_id": player.id, "coins": player.coins, "already_processed": True}

    return {"player_id": player.id, "coins": player.coins, "already_processed": False}


@app.get("/api/skins", response_model=list[schemas.SkinOut], tags=["skins"])
def list_skins(db: Session = Depends(get_db)):
    """Alle skins met prijs, voor de shop op de website."""
    return db.scalars(select(models.Skin).order_by(models.Skin.price)).all()


# ---------------------------------------------------------------------------
# Account: registreren, inloggen, game koppelen
# ---------------------------------------------------------------------------


def hash_wachtwoord(wachtwoord: str, salt: str) -> str:
    """Maakt een hash van het wachtwoord. Het echte wachtwoord slaan we nooit op."""
    return hashlib.pbkdf2_hmac("sha256", wachtwoord.encode(), salt.encode(), 100_000).hex()


@app.post("/api/register", response_model=schemas.PlayerOut, status_code=201, tags=["account"])
def register(data: schemas.RegisterIn, db: Session = Depends(get_db)):
    """Nieuw account maken op de website. Wachtwoord wordt gehasht opgeslagen."""
    if db.scalar(select(models.Player).where(models.Player.username == data.username)):
        raise HTTPException(status_code=409, detail="Gebruikersnaam bestaat al")

    salt = secrets.token_hex(8)
    player = models.Player(
        username=data.username,
        password_hash=salt + "$" + hash_wachtwoord(data.password, salt),
        koppelcode=secrets.token_hex(3).upper(),  # bijv. "A1B2C3"
    )
    db.add(player)
    db.commit()
    db.refresh(player)
    return player


@app.post("/api/login", response_model=schemas.LoginOut, tags=["account"])
def login(data: schemas.LoginIn, db: Session = Depends(get_db)):
    """Inloggen. Bij juiste gegevens krijg je een token terug."""
    player = db.scalar(select(models.Player).where(models.Player.username == data.username))
    if player is None or player.password_hash is None:
        raise HTTPException(status_code=401, detail="Verkeerde gebruikersnaam of wachtwoord")

    salt, opgeslagen_hash = player.password_hash.split("$")
    if hash_wachtwoord(data.password, salt) != opgeslagen_hash:
        raise HTTPException(status_code=401, detail="Verkeerde gebruikersnaam of wachtwoord")

    player.token = secrets.token_hex(32)
    db.commit()
    return {"player_id": player.id, "token": player.token, "koppelcode": player.koppelcode}


@app.post("/api/game/koppel", response_model=schemas.PlayerOut, tags=["account"])
def koppel_game(data: schemas.KoppelIn, db: Session = Depends(get_db)):
    """Unreal stuurt de koppelcode (van de website) en krijgt de juiste speler terug."""
    code = data.koppelcode.upper()
    player = db.scalar(select(models.Player).where(models.Player.koppelcode == code))
    if player is None:
        raise HTTPException(status_code=404, detail="Koppelcode niet gevonden")
    return player

