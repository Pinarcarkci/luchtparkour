import os
import tempfile

# Eigen testdatabase, vóór het importeren van de app instellen.
_tmp = tempfile.mkdtemp()
os.environ["DATABASE_URL"] = f"sqlite:///{_tmp}/test.db"

import pytest  # noqa: E402
from fastapi.testclient import TestClient  # noqa: E402

from app.main import app  # noqa: E402


@pytest.fixture(scope="module")
def client():
    with TestClient(app) as c:  # "with" start de lifespan (tabellen + testgegevens)
        yield c


def test_health(client):
    r = client.get("/api/health")
    assert r.status_code == 200
    assert r.json()["status"] == "ok"


def test_testspeler_bestaat(client):
    r = client.get("/api/players/1")
    assert r.status_code == 200
    assert r.json() == {"player_id": 1, "username": "testspeler", "coins": 0}


def test_onbekende_speler_geeft_404(client):
    assert client.get("/api/players/999").status_code == 404


def test_munt_oppakken_en_dubbele_melding(client):
    body = {"player_id": 1, "pickup_id": "poging1-munt_01"}

    eerste = client.post("/api/coins/pickup", json=body).json()
    assert eerste == {"player_id": 1, "coins": 1, "already_processed": False}

    # Zelfde melding nog een keer: saldo blijft gelijk.
    tweede = client.post("/api/coins/pickup", json=body).json()
    assert tweede == {"player_id": 1, "coins": 1, "already_processed": True}

    # Andere munt telt wel.
    derde = client.post(
        "/api/coins/pickup", json={"player_id": 1, "pickup_id": "poging1-munt_02"}
    ).json()
    assert derde["coins"] == 2

    # Website ziet hetzelfde saldo.
    assert client.get("/api/players/1").json()["coins"] == 2


def test_munt_ongeldige_invoer(client):
    r = client.post("/api/coins/pickup", json={"player_id": 1, "pickup_id": ""})
    assert r.status_code == 422


def test_skins(client):
    r = client.get("/api/skins")
    assert r.status_code == 200
    skins = r.json()
    assert len(skins) == 3
    assert set(skins[0]) == {"skin_id", "name", "price"}


def test_cors_voor_vue(client):
    r = client.options(
        "/api/skins",
        headers={
            "Origin": "http://localhost:5173",
            "Access-Control-Request-Method": "GET",
        },
    )
    assert r.headers["access-control-allow-origin"] == "http://localhost:5173"


def test_registreren_inloggen_en_koppelen(client):
    # Registreren
    r = client.post("/api/register", json={"username": "pinar", "password": "geheim123"})
    assert r.status_code == 201
    player_id = r.json()["player_id"]

    # Zelfde naam nog een keer: niet toegestaan
    assert client.post("/api/register", json={"username": "pinar", "password": "x123456"}).status_code == 409

    # Verkeerd wachtwoord
    assert client.post("/api/login", json={"username": "pinar", "password": "fout"}).status_code == 401

    # Inloggen
    login = client.post("/api/login", json={"username": "pinar", "password": "geheim123"}).json()
    assert login["player_id"] == player_id
    assert len(login["token"]) == 64

    # Game koppelen met koppelcode
    r = client.post("/api/game/koppel", json={"koppelcode": login["koppelcode"]})
    assert r.json()["player_id"] == player_id

    # Onbekende koppelcode
    assert client.post("/api/game/koppel", json={"koppelcode": "ZZZZZZ"}).status_code == 404
