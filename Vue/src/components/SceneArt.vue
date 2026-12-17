<script setup>
// Placeholder-screenshot in low-poly stijl. Vervang via src/config/game.js door echte screenshots.
defineProps({ variant: { type: Number, default: 0 } })
const palettes = [
  { sky: ['#1b2a5c', '#e4799b'], m1: '#2a3a78', m2: '#3a4f9c', p: '#6ee7b7' },
  { sky: ['#0f2a4a', '#5ec4e8'], m1: '#1d4570', m2: '#2d6a9c', p: '#fcd34d' },
  { sky: ['#2a1b4d', '#f59e6b'], m1: '#432a78', m2: '#5d3d9c', p: '#f472b6' },
]
</script>

<template>
  <svg viewBox="0 0 320 180" preserveAspectRatio="xMidYMid slice" aria-hidden="true" class="scene">
    <defs>
      <linearGradient :id="`sky${variant}`" x1="0" y1="0" x2="0" y2="1">
        <stop offset="0" :stop-color="palettes[variant % 3].sky[0]" />
        <stop offset="1" :stop-color="palettes[variant % 3].sky[1]" />
      </linearGradient>
    </defs>
    <rect width="320" height="180" :fill="`url(#sky${variant})`" />
    <polygon points="0,180 0,120 50,80 90,115 140,70 190,120 240,85 320,130 320,180" :fill="palettes[variant % 3].m1" />
    <polygon points="0,180 0,150 60,120 110,150 170,115 230,150 290,125 320,150 320,180" :fill="palettes[variant % 3].m2" />
    <g :fill="palettes[variant % 3].p">
      <polygon points="40,70 80,62 92,72 52,80" />
      <polygon points="130,45 170,38 182,48 142,56" opacity=".85" />
      <polygon points="215,80 255,72 267,82 227,90" opacity=".7" />
    </g>
    <polygon points="150,150 160,128 170,150" fill="#fff" opacity=".9" />
  </svg>
</template>

<style scoped>
.scene { width: 100%; height: 100%; display: block; }
</style>
