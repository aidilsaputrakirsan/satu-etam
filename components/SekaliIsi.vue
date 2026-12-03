<script setup>
// Masalah → solusi. Kiri: satu warga, enam loket, masing-masing meminta fotokopi KK yang sama.
// Per klik (frontmatter `clicks: 2`): 1 garis permintaan berulang (merah) · 2 pola Satu Etam: diisi sekali di RT,
// loket mengambil dari satu sumber dengan izin (teal).
import { computed } from 'vue'
import { useSlideContext, useNav } from '@slidev/client'

const { $clicks } = useSlideContext()
const { isPrintMode } = useNav()
const k = computed(() => (isPrintMode.value ? 99 : $clicks.value))

const W = 1120, H = 400
const warga = { x: 150, y: 165 }
const sumber = { x: 520, y: 165 }
const loket = ['Kelurahan', 'Disdukcapil', 'Dinas Sosial', 'Puskesmas', 'Sekolah', 'Bank / BPJS'].map((n, i) => ({
  nama: n, x: 860, y: 30 + i * 54,
}))
const kurva = (a, b) => `M${a.x} ${a.y} C ${(a.x + b.x) / 2} ${a.y}, ${(a.x + b.x) / 2} ${b.y}, ${b.x} ${b.y}`
</script>

<template>
  <svg :width="W" :height="H" :viewBox="`0 0 ${W} ${H}`" fill="none" aria-hidden="true" class="sekali">
    <!-- 1: setiap loket meminta ulang -->
    <g :class="['lapis', { ya: k >= 1 }]">
      <path v-for="(l, i) in loket" :key="'m' + i" :d="kurva(warga, { x: l.x - 14, y: l.y })" stroke="#c0392b" stroke-width="1.6"
            stroke-dasharray="5 6" class="alir" :style="{ animationDelay: i * 0.12 + 's', opacity: k >= 2 ? 0.28 : 1 }" />
    </g>
    <!-- 2: sekali isi -->
    <g :class="['lapis', { ya: k >= 2 }]">
      <path :d="kurva(warga, sumber)" stroke="#0b7a6e" stroke-width="3" />
      <path v-for="(l, i) in loket" :key="'s' + i" :d="kurva(sumber, { x: l.x - 14, y: l.y })" stroke="#0b7a6e" stroke-width="1.6" class="alir" :style="{ animationDelay: i * 0.1 + 's' }" />
      <circle :cx="sumber.x" :cy="sumber.y" r="34" fill="#fff" stroke="#0b7a6e" stroke-width="3" />
      <text :x="sumber.x" :y="sumber.y + 5" text-anchor="middle" class="kecil tebal aksen">RT</text>
      <text :x="sumber.x" :y="sumber.y + 60" text-anchor="middle" class="kecil">diisi sekali, diperiksa</text>
      <text :x="sumber.x" :y="sumber.y + 78" text-anchor="middle" class="kecil">ketua RT, dipakai bersama</text>
    </g>

    <circle :cx="warga.x" :cy="warga.y" r="30" fill="#10131a" />
    <circle :cx="warga.x" :cy="warga.y - 8" r="9" fill="#fff" />
    <path :d="`M${warga.x - 15} ${warga.y + 16} Q ${warga.x} ${warga.y - 4} ${warga.x + 15} ${warga.y + 16}`" fill="#fff" />
    <text :x="warga.x" :y="warga.y + 58" text-anchor="middle" class="label">satu warga</text>

    <g v-for="(l, i) in loket" :key="l.nama">
      <circle :cx="l.x - 10" :cy="l.y" r="5" :fill="k >= 2 ? '#0b7a6e' : k >= 1 ? '#c0392b' : '#cbd0d9'" />
      <text :x="l.x + 6" :y="l.y + 6" class="loket">{{ l.nama }}</text>
      <text v-if="k >= 1" :x="l.x + 136" :y="l.y + 6" class="kecil merah" :class="{ coret: k >= 2 }" text-anchor="start">fotokopi KK lagi</text>
    </g>
    <!-- keterangan: masalah tetap terbaca di samping solusinya (juga di PDF) -->
    <g :class="['lapis', { ya: k >= 2 }]" class="ket-bawah">
      <line x1="80" x2="116" :y1="H - 34" :y2="H - 34" stroke="#c0392b" stroke-width="1.6" stroke-dasharray="5 6" />
      <text x="126" :y="H - 29" class="kecil"><tspan class="merah tebal-kecil">Hari ini:</tspan> setiap loket meminta fotokopi KK sendiri, menyimpan salinannya sendiri.</text>
      <line x1="80" x2="116" :y1="H - 8" :y2="H - 8" stroke="#0b7a6e" stroke-width="3" />
      <text x="126" :y="H - 3" class="kecil"><tspan class="aksen tebal-kecil">Satu Etam:</tspan> diisi sekali di RT, loket mengambil lewat satu jalur yang tercatat.</text>
    </g>
  </svg>
</template>

<style scoped>
.sekali { font-family: 'Plus Jakarta Sans', sans-serif; overflow: visible; }
.label { font: 14px 'JetBrains Mono', monospace; fill: #4a5160; }
.loket { font-size: 18px; font-weight: 700; fill: #10131a; }
.kecil { font-size: 14px; fill: #4a5160; }
.tebal { font-weight: 800; font-size: 20px; }
.aksen { fill: #0b7a6e; } .merah { fill: #c0392b; }
.coret { text-decoration: line-through; opacity: .6; }
.tebal-kecil { font-weight: 700; }
.ket-bawah .kecil { font-size: 16px; }
.lapis { opacity: 0; transition: opacity .5s ease; }
.lapis.ya { opacity: 1; }
.alir { stroke-dasharray: 5 6; animation: alir 1.2s linear infinite; transition: opacity .5s; }
@keyframes alir { to { stroke-dashoffset: -22; } }
@media (prefers-reduced-motion: reduce) { .alir { animation: none; } }
</style>
