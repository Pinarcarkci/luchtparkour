<script setup>
import { ref, computed, onMounted, onUnmounted } from 'vue'
import { getSkins, getPlayer, getOwnedSkins, buySkin } from '@/api/client'
import { session, isLoggedIn } from '@/stores/auth'
import { favorites, loadFavorites, isFavorite, toggleFavorite } from '@/stores/favorites'
import SkinArt from '@/components/SkinArt.vue'
import CoinIcon from '@/components/CoinIcon.vue'

const skins = ref([])
const ownedIds = ref([])
const coins = ref(null)
const loading = ref(true)
const loadError = ref('')
const warning = ref('')
const message = ref(null) // { type: 'ok' | 'error', text }
const buying = ref(false)
const confirmSkin = ref(null)

// Filters (COULD)
const search = ref('')
const status = ref('alle') // alle | te-koop | in-bezit | favoriet | betaalbaar
const sort = ref('prijs-op')

const isOwned = (id) => ownedIds.value.includes(id)

const visible = computed(() => {
  const q = search.value.trim().toLowerCase()
  const list = skins.value.filter((s) => {
    if (q && !s.name.toLowerCase().includes(q)) return false
    if (status.value === 'te-koop') return !isOwned(s.skin_id)
    if (status.value === 'in-bezit') return isOwned(s.skin_id)
    if (status.value === 'favoriet') return isFavorite(s.skin_id)
    if (status.value === 'betaalbaar') return !isOwned(s.skin_id) && coins.value !== null && s.price <= coins.value
    return true
  })
  const by = {
    'prijs-op': (a, b) => a.price - b.price,
    'prijs-af': (a, b) => b.price - a.price,
    naam: (a, b) => a.name.localeCompare(b.name),
  }[sort.value]
  return [...list].sort(by)
})

// Bijgewerkt saldo en skins opnieuw ophalen via de API
async function refreshPlayerData() {
  if (!isLoggedIn.value) return
  const player = await getPlayer(session.playerId)
  coins.value = player.coins
  try {
    ownedIds.value = (await getOwnedSkins(session.playerId)).map((s) => s.skin_id)
    warning.value = ''
  } catch (e) {
    warning.value = `Je gekochte skins konden niet worden opgehaald: ${e.message}`
  }
}

async function load() {
  loading.value = true
  loadError.value = ''
  try {
    skins.value = await getSkins()
    if (isLoggedIn.value) {
      loadFavorites()
      await refreshPlayerData()
    }
  } catch (e) {
    loadError.value = e.message
  } finally {
    loading.value = false
  }
}

function askBuy(skin) {
  message.value = null
  confirmSkin.value = skin
}

async function doBuy() {
  const skin = confirmSkin.value
  buying.value = true
  try {
    await buySkin(session.playerId, skin.skin_id)
    confirmSkin.value = null
    await refreshPlayerData()
    message.value = { type: 'ok', text: `Gelukt! Je hebt "${skin.name}" gekocht voor ${skin.price} munten.` }
  } catch (e) {
    confirmSkin.value = null
    message.value = { type: 'error', text: `Aankoop van "${skin.name}" is niet gelukt: ${e.message}` }
    if (isLoggedIn.value) refreshPlayerData().catch(() => {})
  } finally {
    buying.value = false
  }
}

function onKey(e) {
  if (e.key === 'Escape' && !buying.value) confirmSkin.value = null
}
onMounted(() => {
  window.addEventListener('keydown', onKey)
  load()
})
onUnmounted(() => window.removeEventListener('keydown', onKey))
</script>

<template>
  <div class="head">
    <div>
      <h1>Shop</h1>
      <p class="lead">Geef je personage een nieuwe look met skins. Betaal met munten uit de game.</p>
    </div>
    <div v-if="isLoggedIn && coins !== null" class="balance card card-pad" aria-live="polite">
      <span class="muted">Jouw saldo</span>
      <strong><CoinIcon /> {{ coins }}</strong>
    </div>
  </div>

  <p v-if="!isLoggedIn" class="alert info">
    <RouterLink to="/login">Log in</RouterLink> of <RouterLink to="/registreren">maak een account</RouterLink> om skins te kopen.
  </p>
  <p v-if="warning" class="alert info">{{ warning }}</p>
  <p v-if="message" class="alert" :class="message.type" :role="message.type === 'error' ? 'alert' : 'status'">{{ message.text }}</p>

  <p v-if="loadError" class="alert error" role="alert">
    Skins laden lukt niet: {{ loadError }} <button class="btn small ghost" @click="load">Opnieuw proberen</button>
  </p>

  <div v-if="!loadError" class="filters card card-pad">
    <label>Zoeken <input v-model="search" type="search" placeholder="Naam van een skin" /></label>
    <label>Categorie
      <select v-model="status">
        <option value="alle">Alle skins</option>
        <option value="te-koop">Nog te koop</option>
        <option v-if="isLoggedIn" value="in-bezit">In bezit</option>
        <option v-if="isLoggedIn" value="betaalbaar">Kan ik betalen</option>
        <option v-if="isLoggedIn" value="favoriet">Favorieten</option>
      </select>
    </label>
    <label>Sorteren
      <select v-model="sort">
        <option value="prijs-op">Prijs (laag → hoog)</option>
        <option value="prijs-af">Prijs (hoog → laag)</option>
        <option value="naam">Naam (A–Z)</option>
      </select>
    </label>
  </div>

  <p v-if="loading" class="muted">Skins laden…</p>
  <p v-else-if="!loadError && !visible.length" class="muted">Geen skins gevonden met deze filters.</p>

  <div class="grid shop">
    <article v-for="s in visible" :key="s.skin_id" class="card skin" :class="{ owned: isOwned(s.skin_id) }">
      <div class="art">
        <SkinArt :name="s.name" />
        <button
          v-if="isLoggedIn"
          class="fav"
          :aria-pressed="isFavorite(s.skin_id)"
          :aria-label="isFavorite(s.skin_id) ? `${s.name} verwijderen uit favorieten` : `${s.name} als favoriet markeren`"
          @click="toggleFavorite(s.skin_id)"
        >{{ isFavorite(s.skin_id) ? '★' : '☆' }}</button>
      </div>
      <div class="card-pad">
        <h3>{{ s.name }}</h3>
        <p class="price"><CoinIcon /> {{ s.price }}</p>
        <span v-if="isOwned(s.skin_id)" class="badge owned">✓ In bezit</span>
        <template v-else>
          <span class="badge free">Te koop</span>
          <button
            v-if="isLoggedIn"
            class="btn small buy"
            :disabled="coins !== null && coins < s.price"
            @click="askBuy(s)"
          >{{ coins !== null && coins < s.price ? `Nog ${s.price - coins} munten nodig` : 'Kopen' }}</button>
          <RouterLink v-else to="/login" class="btn small ghost buy">Log in om te kopen</RouterLink>
        </template>
      </div>
    </article>
  </div>

  <!-- Bevestiging voor aankoop -->
  <div v-if="confirmSkin" class="overlay" @click.self="confirmSkin = null">
    <div class="modal card card-pad" role="dialog" aria-modal="true" aria-labelledby="dlg-title">
      <h2 id="dlg-title">Skin kopen?</h2>
      <p>Je koopt <strong>{{ confirmSkin.name }}</strong> voor <strong>{{ confirmSkin.price }} munten</strong>.</p>
      <p class="muted">Saldo na aankoop: {{ coins - confirmSkin.price }} munten.</p>
      <div class="actions">
        <button class="btn ghost" :disabled="buying" @click="confirmSkin = null">Annuleren</button>
        <button class="btn" :disabled="buying" autofocus @click="doBuy">{{ buying ? 'Bezig…' : 'Bevestigen' }}</button>
      </div>
    </div>
  </div>
</template>

<style scoped>
.head { display: flex; justify-content: space-between; align-items: flex-start; gap: 1rem; flex-wrap: wrap; }
.balance { display: grid; text-align: right; }
.balance strong { font-size: 1.6rem; }
.filters { display: grid; grid-template-columns: repeat(auto-fit, minmax(200px, 1fr)); gap: 1rem; margin-bottom: 1.5rem; }
.shop { margin-top: 1rem; }
.skin.owned { border-color: var(--ok); }
.art { position: relative; }
.fav { position: absolute; top: .5rem; right: .5rem; width: 2.2rem; height: 2.2rem; border-radius: 50%; border: 0; background: rgba(14, 22, 48, .75); color: var(--warn); font-size: 1.2rem; cursor: pointer; }
.price { font-size: 1.2rem; font-weight: 700; margin-bottom: .6rem; }
.buy { margin-left: .5rem; }
.overlay { position: fixed; inset: 0; background: rgba(5, 8, 20, .7); display: grid; place-items: center; z-index: 50; padding: 1rem; }
.modal { max-width: 420px; width: 100%; }
.actions { display: flex; gap: .6rem; justify-content: flex-end; margin-top: 1rem; }
</style>
