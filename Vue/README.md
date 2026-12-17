# Luchtparkour website (Vue 3 + Vite)

Website bij de low-poly luchtparkour game. Praat met de FastAPI uit
https://github.com/Pinarcarkci/luchtparkour (map `backend/`).

## Starten

1. API starten (zie `../backend-patch/README.md`, de API moet de nieuwe endpoints hebben).
2. `.env` controleren: `VITE_API_BASE_URL=http://localhost:8000` (in de klas: `http://<ip-van-pinar>:8000`).
3. `npm install`
4. `npm run dev` en open http://localhost:5173 (die poort staat in de CORS van de API).

## Pagina's

| Route | Inhoud | MoSCoW |
|---|---|---|
| `/` | Home: uitleg game, screenshots, skins uit de API, koppelstappen | Should |
| `/registreren`, `/login` | Account maken en inloggen via de API | Must |
| `/account` | Gegevens, muntensaldo, koppelcode, gekochte skins | Must |
| `/shop` | Skins + prijzen, kopen, in bezit/te koop, meldingen, filters, favorieten | Must/Should/Could |
| `/download` | Testdownload (.docx), nieuwste versie + geschiedenis | Must/Could |

Uitloggen zit in de navigatie. De navigatie heeft Home, Shop, Download en Account.

## Aanpassen

| Wat | Waar |
|---|---|
| Echte gamebuild op de downloadpagina | `src/config/game.js` (`DOWNLOAD.file`, `isTestDownload: false`) en het bestand in `public/downloads/` |
| Echte screenshots | zet plaatjes in `public/screenshots/`, vul `src` in `SCREENSHOTS` in `src/config/game.js` |
| Versiegeschiedenis | `VERSIONS` in `src/config/game.js` |
| API-aanroepen | `src/api/client.js` |

## Buiten deze versie (Won't)

Beheerdersdashboard en automatisch updateprogramma.
