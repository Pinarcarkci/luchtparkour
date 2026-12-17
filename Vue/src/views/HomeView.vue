<script setup>
import { ref, onMounted } from 'vue'
import { getSkins } from '@/api/client'
import { isLoggedIn } from '@/stores/auth'
import { SCREENSHOTS } from '@/config/game'
import SceneArt from '@/components/SceneArt.vue'
import SkinArt from '@/components/SkinArt.vue'
import CoinIcon from '@/components/CoinIcon.vue'

const skins = ref([])
const skinError = ref('')

onMounted(async () => {
  try {
    skins.value = (await getSkins()).slice(0, 3)
  } catch (e) {
    skinError.value = e.message
  }
})
</script>

<template>
  <section class="hero">
    <div>
      <p class="eyebrow">Low-poly parkour in de wolken</p>
      <h1>Spring, klim en vlieg door de lucht.</h1>
      <p class="lead">
        Luchtparkour is een low-poly parkourgame vol zwevende platforms. Verzamel munten, koop
        unieke skins in de shop en laat zien wie het snelst bovenaan is.
      </p>
      <div class="cta">
        <RouterLink to="/download" class="btn">Download de game</RouterLink>
        <RouterLink to="/shop" class="btn ghost">Bekijk de shop</RouterLink>
      </div>
    </div>
    <div class="hero-art card"><SceneArt :variant="0" /></div>
  </section>

  <section class="block">
    <h2>Over de game</h2>
    <div class="grid three">
      <article class="card card-pad">
        <h3>🪂 Parkour in de lucht</h3>
        <p class="muted">Rennen, springen en zweven over platforms in een kleurrijke low-poly wereld.</p>
      </article>
      <article class="card card-pad">
        <h3>🪙 Verzamel munten</h3>
        <p class="muted">Elke munt die je in de game oppakt wordt opgeslagen op je account.</p>
      </article>
      <article class="card card-pad">
        <h3>🎨 Koop skins</h3>
        <p class="muted">Geef je personage een eigen look met skins uit de shop, betaald met je munten.</p>
      </article>
    </div>
  </section>

  <section class="block">
    <h2>Screenshots</h2>
    <div class="grid shots">
      <figure v-for="(s, i) in SCREENSHOTS" :key="s.title" class="card shot">
        <img v-if="s.src" :src="s.src" :alt="s.title" />
        <SceneArt v-else :variant="i" />
        <figcaption>{{ s.title }}</figcaption>
      </figure>
    </div>
  </section>

  <section class="block">
    <h2>Populaire skins</h2>
    <p v-if="skinError" class="alert error">Skins laden lukt niet: {{ skinError }}</p>
    <div v-else class="grid">
      <article v-for="s in skins" :key="s.skin_id" class="card">
        <SkinArt :name="s.name" />
        <div class="card-pad">
          <h3>{{ s.name }}</h3>
          <p class="muted"><CoinIcon /> {{ s.price }} munten</p>
        </div>
      </article>
    </div>
    <p><RouterLink to="/shop">Naar de hele shop →</RouterLink></p>
  </section>

  <section class="block card card-pad steps">
    <h2>Zo koppel je je account aan de game</h2>
    <ol>
      <li><RouterLink v-if="!isLoggedIn" to="/registreren">Maak een account</RouterLink><span v-else>Je bent al ingelogd</span> op de website.</li>
      <li>Open je <RouterLink to="/account">accountpagina</RouterLink> en kopieer je koppelcode.</li>
      <li>Typ de code één keer in de game. Je munten en skins staan nu overal gelijk.</li>
    </ol>
  </section>
</template>

<style scoped>
.hero { display: grid; grid-template-columns: 1.1fr 1fr; gap: 2.5rem; align-items: center; padding: 1rem 0 2.5rem; }
.eyebrow { color: var(--accent); font-weight: 700; text-transform: uppercase; letter-spacing: .1em; font-size: .85rem; margin-bottom: .5rem; }
.cta { display: flex; gap: .8rem; flex-wrap: wrap; margin-top: 1.4rem; }
.hero-art { aspect-ratio: 16 / 10; }
.block { margin-top: 3rem; }
.three { grid-template-columns: repeat(auto-fit, minmax(240px, 1fr)); }
.shots { grid-template-columns: repeat(auto-fit, minmax(260px, 1fr)); }
.shot { margin: 0; }
.shot > :first-child { aspect-ratio: 16 / 10; width: 100%; object-fit: cover; display: block; }
figcaption { padding: .7rem 1rem; color: var(--muted); }
.steps ol { margin: 0; padding-left: 1.2rem; }
.steps li { margin-bottom: .4rem; }
@media (max-width: 800px) { .hero { grid-template-columns: 1fr; } }
</style>
