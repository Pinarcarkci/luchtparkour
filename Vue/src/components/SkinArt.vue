<script setup>
// Genereert een low-poly "skin" afbeelding op basis van de naam (geen losse plaatjes nodig).
import { computed } from 'vue'

const props = defineProps({ name: { type: String, required: true } })

function seed(str) {
  let h = 2166136261
  for (const c of str) h = Math.imul(h ^ c.charCodeAt(0), 16777619)
  return () => {
    h = Math.imul(h ^ (h >>> 15), 2246822507)
    h = Math.imul(h ^ (h >>> 13), 3266489909)
    return ((h ^= h >>> 16) >>> 0) / 4294967296
  }
}

const facets = computed(() => {
  const rnd = seed(props.name)
  const hue = Math.floor(rnd() * 360)
  const n = 9
  const pts = Array.from({ length: n }, (_, i) => {
    const a = (i / n) * Math.PI * 2 - Math.PI / 2
    const r = 62 + rnd() * 22
    return [100 + Math.cos(a) * r, 100 + Math.sin(a) * r]
  })
  const centre = [100 + (rnd() - 0.5) * 16, 96 + (rnd() - 0.5) * 16]
  return pts.map((p, i) => {
    const q = pts[(i + 1) % n]
    const light = 38 + rnd() * 32
    return { points: [centre, p, q].map((v) => v.join(',')).join(' '), fill: `hsl(${hue} 70% ${light}%)` }
  })
})
</script>

<template>
  <svg viewBox="0 0 200 200" role="img" :aria-label="`Afbeelding van ${name}`" class="skin-art">
    <rect width="200" height="200" fill="#16213d" />
    <polygon points="0,200 70,140 130,170 200,120 200,200" fill="#1d2b52" />
    <polygon v-for="(f, i) in facets" :key="i" :points="f.points" :fill="f.fill" stroke="rgba(255,255,255,.12)" stroke-width="1" />
  </svg>
</template>

<style scoped>
.skin-art { width: 100%; height: auto; display: block; }
</style>
