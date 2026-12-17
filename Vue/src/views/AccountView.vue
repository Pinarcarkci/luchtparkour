<script setup>
import { ref, onMounted } from 'vue'
import { getPlayer, getSkins, getOwnedSkins } from '@/api/client'
import { session, setSession } from '@/stores/auth'
import SkinArt from '@/components/SkinArt.vue'
import CoinIcon from '@/components/CoinIcon.vue'

const player = ref(null)
const owned = ref([])
const loading = ref(true)
const error = ref('')
const warning = ref('')
const copied = ref(false)

async function load() {
  loading.value = true
  error.value = ''
  warning.value = ''
  try {
    player.value = await getPlayer(session.playerId)
    setSession({ ...session, username: player.value.username })
  } catch (e) {
    error.value = e.message
  }
  try {
    const [ownedIds, all] = await Promise.all([getOwnedSkins(session.playerId), getSkins()])
    const ids = new Set(ownedIds.map((s) => s.skin_id))
    owned.value = all.filter((s) => ids.has(s.skin_id))
  } catch (e) {
    if (session.token) warning.value = `Je skins konden niet worden opgehaald: ${e.message}`
  }
  loading.value = false
}

async function copyCode() {
  try {
    await navigator.clipboard.writeText(session.koppelcode)
    copied.value = true
    setTimeout(() => (copied.value = false), 2000)
  } catch {
    /* klembord niet beschikbaar */
  }
}

onMounted(load)
</script>

<template>
  <h1>Mijn account</h1>
  <p v-if="error" class="alert error" role="alert">{{ error }} <button class="btn small ghost" @click="load">Opnieuw proberen</button></p>

  <div v-if="player" class="grid info">
    <div class="card card-pad">
      <p class="muted label">Gebruikersnaam</p>
      <p class="big">{{ player.username }}</p>
      <p class="muted label">Speler-ID</p>
      <p>{{ player.player_id }}</p>
    </div>
    <div class="card card-pad">
      <p class="muted label">Muntensaldo</p>
      <p class="big"><CoinIcon /> {{ player.coins }}</p>
      <RouterLink to="/shop" class="btn small">Naar de shop</RouterLink>
    </div>
    <div class="card card-pad">
      <p class="muted label">Koppelcode voor de game</p>
      <p class="big code">{{ session.koppelcode || '—' }}</p>
      <button v-if="session.koppelcode" class="btn small ghost" @click="copyCode">{{ copied ? 'Gekopieerd ✓' : 'Kopieer code' }}</button>
      <p class="hint" style="margin-top:.6rem">Typ deze code één keer in de game om je account te koppelen.</p>
    </div>
  </div>
  <p v-else-if="loading" class="muted">Gegevens ophalen…</p>

  <h2 style="margin-top: 2.5rem">Mijn skins</h2>
  <p v-if="warning" class="alert info">{{ warning }}</p>
  <p v-else-if="!loading && !owned.length" class="muted">
    Je hebt nog geen skins. <RouterLink to="/shop">Bekijk de shop</RouterLink>.
  </p>
  <div class="grid">
    <article v-for="s in owned" :key="s.skin_id" class="card">
      <SkinArt :name="s.name" />
      <div class="card-pad"><h3>{{ s.name }}</h3><span class="badge owned">In bezit</span></div>
    </article>
  </div>

  <p style="margin-top: 2rem"><button class="btn ghost small" :disabled="loading" @click="load">Gegevens vernieuwen</button></p>
</template>

<style scoped>
.info { grid-template-columns: repeat(auto-fit, minmax(260px, 1fr)); }
.label { margin: 0; font-size: .85rem; text-transform: uppercase; letter-spacing: .05em; }
.big { font-size: 1.8rem; font-weight: 800; margin-bottom: .8rem; }
.code { font-family: ui-monospace, Consolas, monospace; letter-spacing: .15em; color: var(--accent); }
</style>
