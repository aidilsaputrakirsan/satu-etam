<script setup>
// Tiga hal yang dibutuhkan untuk mulai, digambar sebagai jalan menuju fase 1 (percontohan satu kelurahan).
// Per klik (frontmatter `clicks: 4`): gerbang 1..3, lalu tujuan menyala. Ekspor: semuanya.
import { computed } from 'vue'
import { useSlideContext, useNav } from '@slidev/client'

const { $clicks } = useSlideContext()
const { isPrintMode } = useNav()
const k = computed(() => (isPrintMode.value ? 99 : $clicks.value))

const gerbang = [
  { judul: 'Keputusan percontohan', ket: 'Satu kelurahan, dengan SK atau surat dukungan dari pemkot.' },
  { judul: 'Akses data rujukan', ket: 'Batas wilayah, kependudukan agregat (DKB), daftar penerima program, lewat jalur resmi.' },
  { judul: 'Tim kecil yang tetap', ket: 'Perwakilan Diskominfo, kelurahan, dan pengembang, plus server di lingkungan pemda.' },
]
// empat kolom @280px: simpul di tepi kiri kolom (teks rata kiri di bawahnya)
const KOL = 280, X = [26, KOL + 26, KOL * 2 + 26], TUJUAN = KOL * 3 + 46, Y = 70
const maju = computed(() => (k.value >= 4 ? TUJUAN : X[Math.min(Math.max(k.value, 1), 3) - 1]))
</script>

<template>
  <div class="mulai">
    <svg width="1120" height="140" viewBox="0 0 1120 140" fill="none" aria-hidden="true">
      <line x1="0" :x2="TUJUAN" :y1="Y" :y2="Y" stroke="#e1e4ea" stroke-width="4" stroke-linecap="round" />
      <line x1="0" :x2="maju" :y1="Y" :y2="Y" stroke="#0b7a6e" stroke-width="4" stroke-linecap="round" class="maju" :class="{ nol: k === 0 }" />
      <g v-for="(g, i) in gerbang" :key="g.judul" :transform="`translate(${X[i]} ${Y})`" class="muncul-g" :class="{ ya: k >= i + 1 }">
        <circle r="26" fill="#fff" stroke="#0b7a6e" stroke-width="3" />
        <text y="7" text-anchor="middle" class="nomor">0{{ i + 1 }}</text>
      </g>
      <g :transform="`translate(${TUJUAN} ${Y})`" class="muncul-g" :class="{ ya: k >= 4 }">
        <circle r="46" fill="rgba(31,98,214,.1)" class="denyut" />
        <circle r="34" fill="#1f62d6" />
        <path d="M-12 1 l8 8 l16 -17" stroke="#fff" stroke-width="4" stroke-linecap="round" stroke-linejoin="round" />
      </g>
    </svg>
    <div class="teks">
      <div v-for="(g, i) in gerbang" :key="g.judul" class="muncul" :class="{ ya: k >= i + 1 }" :style="{ left: i * KOL + 'px' }">
        <p class="judul">{{ g.judul }}</p>
        <p class="ket">{{ g.ket }}</p>
      </div>
      <div class="muncul tujuan" :class="{ ya: k >= 4 }" :style="{ left: KOL * 3 + 'px' }">
        <p class="label-kolom" style="color:#1f62d6 !important">fase 1</p>
        <p class="judul biru">Percontohan Sepinggan Baru</p>
        <p class="ket">Semua RT satu kelurahan. Angka nyatanya jadi dasar keputusan fase berikutnya.</p>
      </div>
    </div>
  </div>
</template>

<style scoped>
.mulai { font-family: 'Plus Jakarta Sans', sans-serif; }
svg { display: block; overflow: visible; }
.nomor { font-weight: 800; font-size: 18px; fill: #0b7a6e; }
.maju.nol { opacity: 0; }
.teks { position: relative; height: 200px; margin-top: 6px; }
.teks > div { position: absolute; top: 0; width: 250px; }
.teks .tujuan { width: 270px; }
.teks p { margin: 0; }
.judul { font-weight: 800; font-size: 23px; letter-spacing: -0.02em; line-height: 1.2; }
.ket { font-size: 16.5px; color: #4a5160; line-height: 1.45; margin-top: 8px !important; }
.biru { color: #1f62d6; }
.muncul { opacity: 0; transform: translateY(10px); transition: opacity .5s ease, transform .5s cubic-bezier(.2,.7,.2,1); }
.muncul.ya { opacity: 1; transform: none; }
.muncul-g { opacity: 0; transition: opacity .5s ease; } /* tanpa CSS transform: posisi <g> memakai atribut transform */
.muncul-g.ya { opacity: 1; }
.denyut { animation: denyut 2s ease-in-out infinite; transform-box: fill-box; transform-origin: center; }
@keyframes denyut { 50% { transform: scale(1.18); opacity: .4; } }
@media (prefers-reduced-motion: reduce) { .denyut { animation: none; } }
</style>
