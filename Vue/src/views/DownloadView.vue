<script setup>
import { DOWNLOAD, VERSIONS } from '@/config/game'
const latest = VERSIONS[0]
</script>

<template>
  <h1>Download</h1>
  <p class="lead">Download Luchtparkour en log in met je account om je munten en skins mee te nemen.</p>

  <p v-if="DOWNLOAD.isTestDownload" class="alert info">
    Let op: dit is een tijdelijk testbestand (Word-document). Zodra de gamebuild klaar is, staat hier de echte download.
  </p>

  <section class="card card-pad main">
    <div>
      <h2>Luchtparkour v{{ latest.version }}</h2>
      <p class="muted">{{ latest.note }}</p>
      <p class="muted">Platform: {{ DOWNLOAD.platform }} · Grootte: {{ DOWNLOAD.size }}</p>
    </div>
    <a class="btn" :href="DOWNLOAD.file" :download="DOWNLOAD.fileName">⬇ Download {{ DOWNLOAD.isTestDownload ? 'testbestand' : 'game' }}</a>
  </section>

  <h2 style="margin-top: 2.5rem">Versiegeschiedenis</h2>
  <div class="card" style="overflow-x: auto">
    <table>
      <thead><tr><th>Versie</th><th>Datum</th><th>Wijzigingen</th></tr></thead>
      <tbody>
        <tr v-for="v in VERSIONS" :key="v.version">
          <td>v{{ v.version }} <span v-if="v === latest" class="badge owned">nieuwste</span></td>
          <td>{{ v.date }}</td>
          <td>{{ v.note }}</td>
        </tr>
      </tbody>
    </table>
  </div>

  <section class="card card-pad" style="margin-top: 2rem">
    <h3>Na het downloaden</h3>
    <ol>
      <li>Start de game.</li>
      <li>Haal je koppelcode op via je <RouterLink to="/account">account</RouterLink>.</li>
      <li>Typ de code in de game. Klaar!</li>
    </ol>
  </section>
</template>

<style scoped>
.main { display: flex; justify-content: space-between; align-items: center; gap: 1.5rem; flex-wrap: wrap; }
</style>
