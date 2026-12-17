<script setup>
import { ref } from 'vue'
import { useRoute, useRouter } from 'vue-router'
import { login, getPlayer } from '@/api/client'
import { setSession } from '@/stores/auth'

const route = useRoute()
const router = useRouter()
const username = ref('')
const password = ref('')
const loading = ref(false)
const error = ref('')

async function submit() {
  loading.value = true
  error.value = ''
  try {
    const res = await login(username.value.trim(), password.value)
    const player = await getPlayer(res.player_id)
    setSession({
      playerId: res.player_id,
      token: res.token,
      koppelcode: res.koppelcode,
      username: player.username,
    })
    router.push(route.query.terug || { name: 'Account' })
  } catch (e) {
    error.value = e.message
  } finally {
    loading.value = false
  }
}
</script>

<template>
  <section class="narrow card card-pad">
    <h1>Inloggen</h1>
    <p class="muted">Log in met hetzelfde account als in de game.</p>
    <p v-if="error" class="alert error" role="alert">{{ error }}</p>
    <form class="stack" @submit.prevent="submit">
      <label>Gebruikersnaam
        <input v-model="username" autocomplete="username" required minlength="3" />
      </label>
      <label>Wachtwoord
        <input v-model="password" type="password" autocomplete="current-password" required />
      </label>
      <button class="btn" :disabled="loading">{{ loading ? 'Bezig…' : 'Inloggen' }}</button>
    </form>
    <p class="muted" style="margin-top: 1rem">Nog geen account? <RouterLink to="/registreren">Registreer hier</RouterLink>.</p>
  </section>
</template>

<style scoped>
.narrow { max-width: 440px; margin: 2rem auto; }
</style>
