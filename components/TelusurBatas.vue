<script setup>
// Cara memetakan batas RT, memakai bentuk batas RT 44 yang sebenarnya (dari data/wilayah.json): ketua RT menyusuri
// batas dengan ponsel, titik sudut tercatat, irisan dengan RT tetangga ditandai (ILUSTRASI), kelurahan mengesahkan.
// Per klik (frontmatter `clicks: 3`): 1 telusur · 2 irisan · 3 disahkan (luas, keliling).
import { computed } from 'vue'
import { useSlideContext, useNav } from '@slidev/client'
import { wilayah } from '../utils/peta.js'

const { $clicks } = useSlideContext()
const { isPrintMode } = useNav()
const k = computed(() => (isPrintMode.value ? 99 : $clicks.value))

// Normalisasi batas RT 44 ke kotak 720×410
const RT = wilayah.rt
const xs = RT.titik.map((t) => t.x), ys = RT.titik.map((t) => t.y)
const x0 = Math.min(...xs), y0 = Math.min(...ys), sk = Math.min(560 / (Math.max(...xs) - x0), 370 / (Math.max(...ys) - y0))
const ox = 60 + (560 - (Math.max(...xs) - x0) * sk) / 2, oy = 20
const semua = RT.titik.map((t) => [ox + (t.x - x0) * sk, oy + (t.y - y0) * sk])
const d = 'M' + semua.map((p) => p.map((v) => v.toFixed(1)).join(' ')).join(' L') + ' Z'
const titik = semua.filter((_, i) => i % 3 === 0) // penanda titik sudut (disederhanakan)

// RT tetangga ILUSTRASI di sisi timur: segmen batas timur, digeser ke dalam (irisan) dan ke luar
const lebar = (Math.max(...xs) - x0) * sk, tengah = ox + lebar / 2
const timur = semua.filter((p) => p[0] > tengah + lebar * 0.25)
const ruas = timur.slice(1, Math.ceil(timur.length * 0.6))
const geser = (pts, dx) => pts.map(([x, y]) => [x + dx, y])
const jalur = (pts) => 'M' + pts.map((p) => p.map((v) => v.toFixed(1)).join(' ')).join(' L') + ' Z'
const tetangga = jalur([...geser(ruas, -14), ...geser(ruas, 110).reverse()])
const timpa = jalur([...ruas, ...geser(ruas, -14).reverse()])
const posTetangga = [ruas[Math.floor(ruas.length / 2)][0] + 60, ruas[Math.floor(ruas.length / 2)][1]]
const luasHa = (RT.luas_m2 / 10000).toFixed(2).replace('.', ',')
const keliling = RT.keliling_m.toLocaleString('id-ID')

const langkah = [
  { no: '01', judul: 'Telusuri', isi: 'Ketua RT berjalan menyusuri batas. Ponsel mencatat titik sudut (lintang, bujur) setiap belokan.' },
  { no: '02', judul: 'Cocokkan', isi: 'Sistem menandai bagian yang beririsan dengan RT tetangga. Dua ketua RT menyepakatinya di peta.' },
  { no: '03', judul: 'Sahkan', isi: 'Lurah mengesahkan. Batas resmi tersimpan bersama luas, keliling, dan riwayat perubahannya.' },
]
const aktif = computed(() => Math.min(k.value, 3))
</script>

<template>
  <div class="telusur">
    <svg width="720" height="410" viewBox="0 0 720 410" fill="none" aria-hidden="true">
      <defs>
        <pattern id="arsir" width="8" height="8" patternUnits="userSpaceOnUse" patternTransform="rotate(45)">
          <line x1="0" y1="0" x2="0" y2="8" stroke="#c0392b" stroke-width="3" />
        </pattern>
      </defs>
      <!-- kisi samar = peta dasar -->
      <g stroke="#e1e4ea">
        <line v-for="i in 9" :key="'v' + i" :x1="i * 80" :x2="i * 80" y1="0" y2="410" />
        <line v-for="i in 5" :key="'h' + i" x1="0" x2="720" :y1="i * 80" :y2="i * 80" />
      </g>
      <path :d="tetangga" :class="['muncul', { ya: k >= 2 }]" stroke="#646a78" stroke-dasharray="5 5" stroke-width="1.6" />
      <text :x="posTetangga[0]" :y="posTetangga[1]" :class="['muncul', 'mono', 'samar', { ya: k >= 2 }]">RT tetangga</text>
      <path :d="d" :fill="k >= 3 ? 'rgba(11,122,110,.12)' : 'transparent'" stroke="#0b7a6e" stroke-width="3" pathLength="1"
            class="garis" :style="{ strokeDasharray: 1, strokeDashoffset: k >= 1 ? 0 : 1 }" />
      <path :d="timpa" fill="url(#arsir)" :class="['muncul', { ya: k === 2 }]" />
      <g v-for="(p, i) in titik" :key="i" :class="['muncul', { ya: k >= 1 }]" :style="{ transitionDelay: k === 1 ? i * 0.22 + 's' : '0s' }">
        <circle :cx="p[0]" :cy="p[1]" r="5" fill="#fff" stroke="#0b7a6e" stroke-width="2.5" />
        
      </g>
      <g v-if="k === 1 && !isPrintMode" class="pejalan">
        <circle r="9" fill="#1f62d6" stroke="#fff" stroke-width="3">
          <animateMotion :path="d" dur="2.4s" repeatCount="1" fill="freeze" />
        </circle>
      </g>
      <g :class="['muncul', { ya: k >= 3 }]">
        <text x="340" y="200" text-anchor="middle" class="besar">{{ luasHa }} ha</text>
        <text x="340" y="228" text-anchor="middle" class="mono samar">RT 44 · keliling {{ keliling }} m</text>
      </g>
    </svg>
    <div class="langkah">
      <div v-for="(l, i) in langkah" :key="l.no" :class="{ redup: aktif !== i + 1 && !isPrintMode, mati: aktif < i + 1 && !isPrintMode }">
        <p class="no">{{ l.no }}</p>
        <div>
          <p class="judul">{{ l.judul }}</p>
          <p class="isi">{{ l.isi }}</p>
        </div>
      </div>
    </div>
  </div>
</template>

<style scoped>
.telusur { display: grid; grid-template-columns: 720px 1fr; gap: 36px; align-items: center; font-family: 'Plus Jakarta Sans', sans-serif; }
.garis { transition: stroke-dashoffset 2.4s cubic-bezier(.45,.05,.25,1), fill .6s ease; }
.muncul { opacity: 0; transition: opacity .5s ease; }
.muncul.ya { opacity: 1; }
.mono { font-family: 'JetBrains Mono', monospace; font-size: 14px; }
.aksen { fill: #0b7a6e; font-weight: 700; } .samar { fill: #646a78; }
.besar { font-weight: 800; font-size: 44px; fill: #0b7a6e; letter-spacing: -0.03em; }
.langkah > div { display: grid; grid-template-columns: 54px 1fr; gap: 10px; padding: 14px 0; border-top: 1px solid #e1e4ea; transition: opacity .4s; }
.langkah > div.redup { opacity: .45; }
.langkah > div.mati { opacity: .18; }
.langkah p { margin: 0; }
.no { font-family: 'JetBrains Mono', monospace; font-weight: 700; color: #0b7a6e; font-size: 16px; padding-top: 4px; }
.judul { font-weight: 800; font-size: 22px; letter-spacing: -0.02em; }
.isi { font-size: 16px; color: #4a5160; line-height: 1.45; margin-top: 4px !important; }
@media (prefers-reduced-motion: reduce) { .garis, .muncul { transition: none; } }
</style>
