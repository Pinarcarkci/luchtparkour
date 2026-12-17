// Favoriete skins (COULD). Worden per speler in de browser bewaard.
import { reactive } from 'vue'
import { session } from './auth'

const key = () => `luchtparkour_favorieten_${session.playerId}`
export const favorites = reactive({ ids: [] })

export function loadFavorites() {
  try {
    favorites.ids = JSON.parse(localStorage.getItem(key())) || []
  } catch {
    favorites.ids = []
  }
}

export function isFavorite(id) {
  return favorites.ids.includes(id)
}

export function toggleFavorite(id) {
  favorites.ids = isFavorite(id) ? favorites.ids.filter((x) => x !== id) : [...favorites.ids, id]
  try {
    localStorage.setItem(key(), JSON.stringify(favorites.ids))
  } catch {
    /* opslag niet beschikbaar */
  }
}
