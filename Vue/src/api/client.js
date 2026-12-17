// Alle communicatie met de FastAPI (luchtparkour-api) loopt via dit bestand.
import { session, logout } from '@/stores/auth'

export const API_URL = (import.meta.env.VITE_API_BASE_URL || 'http://localhost:8000').replace(/\/$/, '')

export class ApiError extends Error {
  constructor(message, status) {
    super(message)
    this.status = status
  }
}

// Vertaalt de foutmeldingen van FastAPI naar een leesbare tekst.
function foutTekst(status, detail) {
  if (Array.isArray(detail)) {
    return detail.map((d) => d.msg).join(', ') || 'Ongeldige invoer'
  }
  if (typeof detail === 'string' && detail) return detail
  if (status === 404) return 'Niet gevonden'
  if (status === 405) return 'Deze functie wordt nog niet door de API ondersteund'
  if (status >= 500) return 'Er ging iets mis op de server'
  return `API fout: ${status}`
}

async function request(path, { method = 'GET', body, auth = false } = {}) {
  const headers = { 'Content-Type': 'application/json' }
  if (auth && session.token) headers.Authorization = `Bearer ${session.token}`

  let response
  try {
    response = await fetch(`${API_URL}${path}`, {
      method,
      headers,
      body: body ? JSON.stringify(body) : undefined,
    })
  } catch {
    throw new ApiError(`Kan de API niet bereiken (${API_URL}). Draait de server?`, 0)
  }

  let data = null
  try {
    data = await response.json()
  } catch {
    /* geen JSON in het antwoord */
  }

  if (!response.ok) {
    // Token verlopen of ongeldig: automatisch uitloggen.
    if (response.status === 401 && auth) logout()
    throw new ApiError(foutTekst(response.status, data?.detail), response.status)
  }
  return data
}

// ---- Bestaande endpoints ----
export const getHealth = () => request('/api/health')
export const getPlayer = (id) => request(`/api/players/${id}`)
export const getSkins = () => request('/api/skins')
export const register = (username, password) =>
  request('/api/register', { method: 'POST', body: { username, password } })
export const login = (username, password) =>
  request('/api/login', { method: 'POST', body: { username, password } })

// ---- Nieuwe endpoints (zie backend-patch/) ----
export const getOwnedSkins = (id) => request(`/api/players/${id}/skins`, { auth: true })
export const buySkin = (playerId, skinId) =>
  request('/api/skins/buy', {
    method: 'POST',
    auth: true,
    body: { player_id: playerId, skin_id: skinId },
  })
