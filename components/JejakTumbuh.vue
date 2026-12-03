<script setup>
// Garis waktu 2026: sistem iuran RT 44 tumbuh jadi Satu Etam. Tanggal = riwayat migrasi basis data aplikasi.
// Per klik (frontmatter `clicks: 4`): 1 RT 44 · 2 pengurus RT & multi-RT · 3 pemkot & Satu Data · 4 peta rumah + "berikutnya".
import { computed } from 'vue'
import { useSlideContext, useNav } from '@slidev/client'

const { $clicks } = useSlideContext()
const { isPrintMode } = useNav()
const k = computed(() => (isPrintMode.value ? 99 : $clicks.value))

const W = 1120, Y = 170
const bulanX = (b, h = 1) => 40 + ((b - 2 + (h - 1) / 30) / 10.4) * 900 // Feb → Des
const BULAN = ['feb', 'mar', 'apr', 'mei', 'jun', 'jul', 'agu', 'sep', 'okt', 'nov', 'des']

// t = tingkat label: negatif di atas garis, positif di bawah (1 atau 2 baris jauhnya)
const peristiwa = [
  { b: 2, h: 10, grup: 1, t: -1, judul: 'Iuran RT 44', ket: '142 rumah, tagihan, bukti bayar, laporan kas' },
  { b: 5, h: 28, grup: 1, t: 1, judul: 'Data warga', ket: 'KTP/KK, pemilik & pengontrak' },
  { b: 6, h: 11, grup: 2, t: -2, judul: 'Surat & posyandu', ket: 'surat pengantar bernomor, ukur balita' },
  { b: 7, h: 6, grup: 2, t: 2, judul: 'Banyak RT', ket: 'satu aplikasi, data tiap RT terpisah' },
  { b: 10, h: 22, grup: 3, t: -1, kanan: true, judul: 'Dasbor pemkot', ket: '24 OPD · 91 indikator Satu Data · tanpa data pribadi' },
  { b: 10, h: 23, grup: 3, t: 1, kanan: true, judul: 'Tanya Data', ket: '8 analisis, jawaban + sumber' },
  { b: 11, h: 11, grup: 4, t: 1, judul: 'Peta rumah', ket: 'titik rumah, desil, sasaran (data demo)' },
]
const yJudul = (t) => (t < 0 ? Y - 80 - (Math.abs(t) - 1) * 50 : Y + 56 + (t - 1) * 50)
const maju = computed(() => {
  const terakhir = [...peristiwa].reverse().find((p) => p.grup <= k.value)
  return terakhir ? bulanX(terakhir.b, terakhir.h) : 40
})
</script>

<template>
  <svg :width="W" height="320" :viewBox="`0 0 ${W} 320`" fill="none" aria-hidden="true" class="jejak">
    <line x1="40" :x2="940" :y1="Y" :y2="Y" stroke="#e1e4ea" stroke-width="2" />
    <line x1="40" x2="940" :y1="Y" :y2="Y" stroke="#0b7a6e" stroke-width="3" class="maju" :style="{ strokeDasharray: 900, strokeDashoffset: 900 - (maju - 40) }" />
    <g v-for="(b, i) in BULAN" :key="b">
      <line :x1="bulanX(i + 2)" :x2="bulanX(i + 2)" :y1="Y - 5" :y2="Y + 5" stroke="#cbd0d9" />
      <text :x="bulanX(i + 2)" :y="Y + 22" text-anchor="middle" class="bln">{{ b }}</text>
    </g>
    <text x="40" :y="Y - 14" class="bln">2026</text>

    <!-- ke depan -->
    <g class="muncul" :class="{ ya: k >= 4 }">
      <line :x1="952" :x2="1080" :y1="Y" :y2="Y" stroke="#1f62d6" stroke-width="2.4" stroke-dasharray="6 7" />
      <path :d="`M1072 ${Y - 8} L1082 ${Y} L1072 ${Y + 8}`" stroke="#1f62d6" stroke-width="2.4" />
      <text x="1080" :y="Y - 18" text-anchor="end" class="judul biru">usulan: satu kota</text>
      <text x="1080" :y="Y + 26" text-anchor="end" class="ket biru">1.784 RT, yang dibahas hari ini</text>
    </g>

    <g v-for="p in peristiwa" :key="p.judul" class="muncul" :class="{ ya: k >= p.grup }">
      <line :x1="bulanX(p.b, p.h)" :x2="bulanX(p.b, p.h)" :y1="p.t < 0 ? yJudul(p.t) + 28 : yJudul(p.t) - 22" :y2="Y" stroke="#cbd0d9" stroke-dasharray="2 4" />
      <circle :cx="bulanX(p.b, p.h)" :cy="Y" r="7" fill="#fff" stroke="#0b7a6e" stroke-width="3" />
      <text :x="bulanX(p.b, p.h) + (p.kanan ? 8 : -4)" :y="yJudul(p.t)" :text-anchor="p.kanan ? 'end' : 'start'" class="judul">{{ p.judul }}</text>
      <text :x="bulanX(p.b, p.h) + (p.kanan ? 8 : -4)" :y="yJudul(p.t) + 20" :text-anchor="p.kanan ? 'end' : 'start'" class="ket">{{ p.ket }}</text>
    </g>
  </svg>
</template>

<style scoped>
.jejak { font-family: 'Plus Jakarta Sans', sans-serif; overflow: visible; }
.bln { font: 13px 'JetBrains Mono', monospace; fill: #646a78; }
.judul { font-size: 18px; font-weight: 800; fill: #10131a; letter-spacing: -0.01em; }
.ket { font-size: 14.5px; fill: #4a5160; }
.biru { fill: #1f62d6; }
.maju { transition: stroke-dashoffset .8s cubic-bezier(.45,.05,.25,1); }
.muncul { opacity: 0; transform: translateY(6px); transition: opacity .5s ease, transform .5s cubic-bezier(.2,.7,.2,1); }
.muncul.ya { opacity: 1; transform: none; }
@media (prefers-reduced-motion: reduce) { .maju, .muncul { transition: none; } }
</style>
