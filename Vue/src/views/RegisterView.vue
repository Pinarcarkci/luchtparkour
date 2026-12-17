<script setup>
import { ref } from 'vue'
import { useRouter } from 'vue-router'
import { register, login, getPlayer } from '@/api/client'
import { setSession } from '@/stores/auth'

const router = useRouter()
const username = ref('')
const password = ref('')
const password2 = ref('')
const loading = ref(false)
const error = ref('')

async function submit() {
  error.value = ''
  if (password.value !== password2.value) {
    error.value = 'De wachtwoorden zijn niet gelijk.'
    return
  }
  loading.value = true
  try {
    const name = username.value.trim()
    await register(name, password.value)
    // Direct inloggen na registreren
    const res = await login(name, password.value)
    const player = await getPlayer(res.player_id)
    setSession({ playerId: res.player_id, token: res.token, koppelcode: res.koppelcode, username: player.username })
    router.push({ name: 'Account' })
  } catch (e) {
    error.value = e.message
  } finally {
    loading.value = false
  }
}
</script>

<template>
  <section class="narrow card card-pad">
    <h1>Account maken</h1>
    <p class="muted">Eén account voor de website én de game.</p>
    <p v-if="error" class="alert error" role="alert">{{ error }}</p>
    <form class="stack" @submit.prevent="submit">
      <label>Gebruikersnaam
        <input v-model="username" autocomplete="username" required minlength="3" maxlength="50" />
        <span class="hint">3 tot 50 tekens</span>
      </label>
      <label>Wachtwoord
        <input v-model="password" type="password" autocomplete="new-password" required minlength="6" maxlength="100" />
        <span class="hint">Minimaal 6 tekens</span>
      </label>
      <label>Herhaal wachtwoord
        <input v-model="password2" type="password" autocomplete="new-password" required />
      </label>
      <button class="btn" :disabled="loading">{{ loading ? 'Bezig…' : 'Registreren' }}</button>
    </form>
    <p class="muted" style="margin-top: 1rem">Al een account? <RouterLink to="/login">Log in</RouterLink>.</p>
  </section>
</template>

<style scoped>
.narrow { max-width: 440px; margin: 2rem auto; }
</style>
