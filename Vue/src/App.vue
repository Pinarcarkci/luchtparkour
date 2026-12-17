<script setup>
import { ref, onMounted, watch } from 'vue'
import { useRoute, useRouter } from 'vue-router'
import { session, isLoggedIn, logout } from '@/stores/auth'
import { getHealth, API_URL } from '@/api/client'

const route = useRoute()
const router = useRouter()
const menuOpen = ref(false)
const apiStatus = ref('checking') // checking | online | offline
const apiVersion = ref('')

watch(() => route.fullPath, () => (menuOpen.value = false))

async function checkApi() {
  apiStatus.value = 'checking'
  try {
    const h = await getHealth()
    apiVersion.value = h.version
    apiStatus.value = 'online'
  } catch {
    apiStatus.value = 'offline'
  }
}
onMounted(checkApi)

function doLogout() {
  logout()
  router.push({ name: 'Home' })
}
</script>

<template>
  <header class="topbar">
    <div class="container bar">
      <RouterLink to="/" class="brand" aria-label="Luchtparkour home">
        <svg viewBox="0 0 24 24" width="26" height="26" aria-hidden="true">
          <polygon points="12,2 22,20 2,20" fill="#6ee7b7" />
          <polygon points="12,2 22,20 12,14" fill="#34d399" />
        </svg>
        Luchtparkour
      </RouterLink>

      <button class="burger" :aria-expanded="menuOpen" aria-controls="nav" @click="menuOpen = !menuOpen">
        <span class="sr-only">Menu</span>☰
      </button>

      <nav id="nav" :class="{ open: menuOpen }" aria-label="Hoofdnavigatie">
        <RouterLink to="/">Home</RouterLink>
        <RouterLink to="/shop">Shop</RouterLink>
        <RouterLink to="/download">Download</RouterLink>
        <RouterLink v-if="isLoggedIn" to="/account">Account</RouterLink>
        <template v-if="isLoggedIn">
          <span class="who">{{ session.username }}</span>
          <button class="btn ghost small" @click="doLogout">Uitloggen</button>
        </template>
        <template v-else>
          <RouterLink to="/login" class="btn ghost small">Inloggen</RouterLink>
          <RouterLink to="/registreren" class="btn small">Registreren</RouterLink>
        </template>
      </nav>
    </div>
  </header>

  <main class="page">
    <div class="container">
      <RouterView />
    </div>
  </main>

  <footer class="footer">
    <div class="container foot">
      <span>© 2026 Luchtparkour · Teamproject SPPR</span>
      <button class="status" :class="apiStatus" @click="checkApi" :title="`API: ${API_URL} (klik om te vernieuwen)`">
        <span class="dot"></span>
        <template v-if="apiStatus === 'online'">API online (v{{ apiVersion }})</template>
        <template v-else-if="apiStatus === 'offline'">API offline</template>
        <template v-else>API controleren…</template>
      </button>
    </div>
  </footer>
</template>

<style scoped>
.topbar { position: sticky; top: 0; z-index: 10; background: rgba(14, 22, 48, .85); backdrop-filter: blur(10px); border-bottom: 1px solid var(--line); }
.bar { display: flex; align-items: center; justify-content: space-between; gap: 1rem; min-height: 64px; }
.brand { display: flex; align-items: center; gap: .5rem; font-weight: 800; font-size: 1.2rem; color: var(--text); }
.brand:hover { text-decoration: none; }
nav { display: flex; align-items: center; gap: 1.1rem; }
nav a:not(.btn) { color: var(--muted); font-weight: 600; padding: .3rem 0; border-bottom: 2px solid transparent; }
nav a:not(.btn):hover { color: var(--text); text-decoration: none; }
nav a.router-link-exact-active:not(.btn) { color: var(--text); border-color: var(--accent); }
.who { color: var(--accent); font-weight: 700; }
.burger { display: none; background: none; border: 1px solid var(--line); color: var(--text); border-radius: 8px; font-size: 1.3rem; padding: .2rem .6rem; cursor: pointer; }

.footer { border-top: 1px solid var(--line); padding: 1.2rem 0; color: var(--muted); font-size: .9rem; }
.foot { display: flex; justify-content: space-between; align-items: center; flex-wrap: wrap; gap: .5rem; }
.status { background: none; border: 1px solid var(--line); border-radius: 999px; color: var(--muted); padding: .2rem .8rem; cursor: pointer; font: inherit; font-size: .85rem; display: inline-flex; align-items: center; gap: .5rem; }
.dot { width: 9px; height: 9px; border-radius: 50%; background: var(--warn); }
.online .dot { background: var(--ok); }
.offline .dot { background: var(--danger); }

@media (max-width: 760px) {
  .burger { display: block; }
  nav { display: none; position: absolute; top: 64px; left: 0; right: 0; flex-direction: column; align-items: flex-start; background: var(--bg); padding: 1rem; border-bottom: 1px solid var(--line); }
  nav.open { display: flex; }
}
</style>
