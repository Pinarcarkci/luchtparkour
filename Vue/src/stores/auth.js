// Eenvoudige sessie-opslag (zonder Pinia). De token komt van /api/login.
import { reactive, computed } from 'vue'

const KEY = 'luchtparkour_session'
const leeg = { playerId: null, username: '', token: '', koppelcode: '' }

function laden() {
  try {
    return { ...leeg, ...JSON.parse(localStorage.getItem(KEY)) }
  } catch {
    return { ...leeg }
  }
}

export const session = reactive(laden())
export const isLoggedIn = computed(() => !!session.token && !!session.playerId)

export function setSession(data) {
  Object.assign(session, leeg, data)
  try {
    localStorage.setItem(KEY, JSON.stringify({ ...session }))
  } catch {
    /* opslag niet beschikbaar */
  }
}

export function logout() {
  Object.assign(session, leeg)
  try {
    localStorage.removeItem(KEY)
  } catch {
    /* opslag niet beschikbaar */
  }
}
