from pydantic import BaseModel, ConfigDict, Field

# Deze klassen zijn de afgesproken gegevensformaten (zie docs/api-afspraken.md).


class HealthOut(BaseModel):
    status: str
    service: str
    version: str


class PlayerOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    player_id: int = Field(validation_alias="id")
    username: str
    coins: int


class CoinPickupIn(BaseModel):
    player_id: int = Field(gt=0, examples=[1])
    pickup_id: str = Field(min_length=1, max_length=100, examples=["1733040000-munt_03"])


class CoinPickupOut(BaseModel):
    player_id: int
    coins: int
    already_processed: bool


class SkinOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    skin_id: int = Field(validation_alias="id")
    name: str
    price: int


# --- Account ---


class RegisterIn(BaseModel):
    username: str = Field(min_length=3, max_length=50, examples=["pinar"])
    password: str = Field(min_length=6, max_length=100, examples=["geheim123"])


class LoginIn(BaseModel):
    username: str
    password: str


class LoginOut(BaseModel):
    player_id: int
    token: str
    koppelcode: str  # deze code typt de speler in de game


class KoppelIn(BaseModel):
    koppelcode: str = Field(min_length=6, max_length=6, examples=["AB12CD"])

