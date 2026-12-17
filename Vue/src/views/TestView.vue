
<script setup>
import { ref, onMounted } from 'vue'

const player = ref(null)
const loading = ref(false)
const error = ref(null)

const API_URL = import.meta.env.VITE_API_BASE_URL
const API_KEY = import.meta.env.VITE_API_KEY

async function getPlayer() {
    loading.value = true
    error.value = null

    try {
        const response = await fetch(
            `${API_URL}/api/players/1`,
            {
                method: 'GET',
                headers: {
                    'Authorization': `Bearer ${API_KEY}`,
                    'Content-Type': 'application/json'
                }
            }
        )

        if (!response.ok) {
            throw new Error(`API fout: ${response.status}`)
        }

        const data = await response.json()

        player.value = data

    } catch (err) {
        error.value = err.message
    } finally {
        loading.value = false
    }
}

// API automatisch ophalen wanneer de pagina opent
onMounted(() => {
    getPlayer()
})
</script>

<template>
    <main>
        <h1>Speler API</h1>

        <button @click="getPlayer" :disabled="loading">
            Opnieuw ophalen
        </button>

        <p v-if="loading">
            Gegevens ophalen...
        </p>

        <p v-if="error">
            Fout: {{ error }}
        </p>

        <h2>Speler 1 gegevens</h2>

        <pre v-if="player">{{ JSON.stringify(player, null, 2) }}</pre>

        <p v-else-if="!loading">
            Geen gegevens beschikbaar.
        </p>
    </main>
</template>
