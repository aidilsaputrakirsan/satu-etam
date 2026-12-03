<script setup>
// Cara memetakan batas RT: ketua RT berjalan menyusuri batas dengan ponsel (GPS), titik sudut tercatat,
// tumpang-tindih dengan RT tetangga ditandai, kelurahan mengesahkan. Bentuk = ilustrasi.
// Per klik (frontmatter `clicks: 3`): 1 telusur · 2 tumpang-tindih · 3 disahkan (luas, keliling).
import { computed } from 'vue'
import { useSlideContext, useNav } from '@slidev/client'

const { $clicks } = useSlideContext()
const { isPrintMode } = useNav()
const k = computed(() => (isPrintMode.value ? 99 : $clicks.value))

const titik = [[120, 80], [210, 56], [300, 60], [470, 92], [520, 210], [480, 330], [300, 352], [150, 320], [90, 200]]
const d = 'M' + titik.map((p) => p.join(' ')).join(' L') + ' Z'
const tetangga = 'M445 118 L445 87 L640 70 L690 230 L520 250 L505 236 L470 190 Z'
const timpa = 'M445 87 L470 92 L520 210 L511 236 L505 236 L470 190 L445 118 Z'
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
      <path :d="tetangga" :class="['muncul', { ya: k >= 2 }]" stroke="#7b8190" stroke-dasharray="5 5" stroke-width="1.6" />
      <text x="600" y="160" :class="['muncul', 'mono', 'samar', { ya: k >= 2 }]">RT 45</text>
      <path :d="d" :fill="k >= 3 ? 'rgba(11,122,110,.12)' : 'transparent'" stroke="#0b7a6e" stroke-width="3" pathLength="1"
            class="garis" :style="{ strokeDasharray: 1, strokeDashoffset: k >= 1 ? 0 : 1 }" />
      <path :d="timpa" fill="url(#arsir)" :class="['muncul', { ya: k === 2 }]" />
      <g v-for="(p, i) in titik" :key="i" :class="['muncul', { ya: k >= 1 }]" :style="{ transitionDelay: k === 1 ? i * 0.22 + 's' : '0s' }">
        <circle :cx="p[0]" :cy="p[1]" r="6" fill="#fff" stroke="#0b7a6e" stroke-width="2.5" />
        <text :x="p[0] + (p[0] > 300 ? 12 : -12)" :y="p[1] - 10" :text-anchor="p[0] > 300 ? 'start' : 'end'" class="mono aksen">{{ i + 1 }}</text>
      </g>
      <g v-if="k === 1 && !isPrintMode" class="pejalan">
        <circle r="9" fill="#1f62d6" stroke="#fff" stroke-width="3">
          <animateMotion :path="d" dur="2.4s" repeatCount="1" fill="freeze" />
        </circle>
      </g>
      <g :class="['muncul', { ya: k >= 3 }]">
        <text x="300" y="200" text-anchor="middle" class="besar">5,5 ha</text>
        <text x="300" y="228" text-anchor="middle" class="mono samar">keliling 875 m · 9 titik</text>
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
.aksen { fill: #0b7a6e; font-weight: 700; } .samar { fill: #7b8190; }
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
