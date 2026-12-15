from datetime import datetime, timezone

from sqlalchemy import DateTime, ForeignKey, Integer, String
from sqlalchemy.orm import Mapped, mapped_column

from .database import Base


def nu() -> datetime:
    return datetime.now(timezone.utc)


class Player(Base):
    """Eén speler, gedeeld door de game (Unreal) en de website (Vue)."""

    __tablename__ = "players"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    username: Mapped[str] = mapped_column(String(50), unique=True)
    coins: Mapped[int] = mapped_column(Integer, default=0)
    # Leeg bij de testspeler, die heeft geen wachtwoord.
    password_hash: Mapped[str | None] = mapped_column(String(255), nullable=True)
    token: Mapped[str | None] = mapped_column(String(64), nullable=True, unique=True)
    koppelcode: Mapped[str | None] = mapped_column(String(6), nullable=True, unique=True)


class CoinPickup(Base):
    """Elke opgepakte munt. pickup_id is uniek, zodat een munt nooit dubbel telt."""

    __tablename__ = "coin_pickups"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    pickup_id: Mapped[str] = mapped_column(String(100), unique=True)
    player_id: Mapped[int] = mapped_column(ForeignKey("players.id"))
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), default=nu)


class Skin(Base):
    """Een skin die later in de webshop gekocht kan worden."""

    __tablename__ = "skins"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    name: Mapped[str] = mapped_column(String(50), unique=True)
    price: Mapped[int] = mapped_column(Integer)

