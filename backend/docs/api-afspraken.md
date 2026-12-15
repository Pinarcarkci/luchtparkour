# API-afspraken – Sprint 2 (Connect It)

Basis-URL: `http://127.0.0.1:8000` (lokaal) of `http://<ip-van-laptop-pinar>:8000` (in de klas)
Formaat: JSON, veldnamen in `snake_case`. Docs: `/docs`.

## Endpoints

| Methode | Endpoint | Wie gebruikt het | Doel |
|---|---|---|---|
| GET | `/api/health` | Unreal + Vue | Verbindingstest |
| GET | `/api/players/{player_id}` | Unreal + Vue | Spelersgegevens + muntensaldo |
| POST | `/api/coins/pickup` | Unreal | Opgepakte munt bijschrijven |
| GET | `/api/skins` | Vue | Skins + prijzen voor de shop |

## Gegevensformaten

### GET `/api/health` → 200
```json
{ "status": "ok", "service": "luchtparkour-api", "version": "0.2.0" }
```

### GET `/api/players/1` → 200
```json
{ "player_id": 1, "username": "testspeler", "coins": 0 }
```

### POST `/api/coins/pickup`
Request:
```json
{ "player_id": 1, "pickup_id": "1733040000-munt_03" }
```
Response 200:
```json
{ "player_id": 1, "coins": 4, "already_processed": false }
```

| Veld | Type | Afspraak |
|---|---|---|
| `player_id` | int | Sprint 2: altijd `1` (testspeler) |
| `pickup_id` | string (1–100) | `<poging-id>-<munt-naam>`, uniek per munt per poging |
| `coins` | int | Bevestigd saldo → dit tonen in Unreal |
| `already_processed` | bool | `true` = melding was al verwerkt, munt niet opnieuw geteld |

**Poging-id:** nieuw bij elke nieuwe poging (bijv. tijdstip bij de start). Na teleport naar start blijft hij gelijk → zelfde munt telt niet nog een keer.

### GET `/api/skins` → 200
```json
[ { "skin_id": 1, "name": "Rode hoodie", "price": 10 } ]
```

## Foutcodes

| Code | Wanneer |
|---|---|
| 404 | Speler bestaat niet |
| 409 | `pickup_id` al gebruikt door andere speler |
| 422 | Ongeldige invoer (veld ontbreekt / verkeerd type) |

## Nieuw in Sprint 4

| Methode | Endpoint | Wie | Stuurt | Krijgt terug |
|---|---|---|---|---|
| POST | `/api/register` | Vue | `{"username", "password"}` | speler (201) |
| POST | `/api/login` | Vue | `{"username", "password"}` | `{"player_id", "token", "koppelcode"}` |
| POST | `/api/game/koppel` | Unreal | `{"koppelcode": "A1B2C3"}` | speler → `player_id` bewaren |

**Koppelen:** speler logt in op de website → ziet zijn koppelcode → typt die één keer in de game → game gebruikt daarna die `player_id`.

| Code | Wanneer |
|---|---|
| 401 | Verkeerd wachtwoord |
| 409 | Gebruikersnaam bestaat al |

## Nog te bouwen

| Onderwerp |
|---|
| Skin kopen + skins van speler |
| Spelresultaat opslaan |
