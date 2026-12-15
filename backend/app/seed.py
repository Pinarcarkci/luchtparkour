from sqlalchemy import select
from sqlalchemy.orm import Session

from .models import Player, Skin

# Tijdelijke testgegevens voor Sprint 2. Registreren en inloggen komen in een latere sprint.
TEST_SPELER = {"id": 1, "username": "testspeler", "coins": 0}
TEST_SKINS = [
    {"name": "Rode hoodie", "price": 10},
    {"name": "Gouden helm", "price": 25},
    {"name": "Wolkenpak", "price": 50},
]


def seed(db: Session) -> None:
    """Vult een lege database met een testspeler en een paar skins."""
    if db.get(Player, TEST_SPELER["id"]) is None:
        db.add(Player(**TEST_SPELER))

    if db.scalar(select(Skin).limit(1)) is None:
        db.add_all(Skin(**skin) for skin in TEST_SKINS)

    db.commit()
