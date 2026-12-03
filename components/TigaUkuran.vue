<script setup>
// Tiga kata di tujuan (cepat · transparan · berorientasi masyarakat), masing-masing dengan gambar kecil yang
// menunjukkan APA yang diukur. Jam & durasi = CONTOH (bukan data). Target angka diisi setelah percontohan.
// Per klik (frontmatter `clicks: 3`): ukuran ke-n muncul. Ekspor: ketiganya.
import { computed } from 'vue'
import { useSlideContext, useNav } from '@slidev/client'

const { $clicks } = useSlideContext()
const { isPrintMode } = useNav()
const k = computed(() => (isPrintMode.value ? 99 : $clicks.value))

const jejak = [
  { nama: 'Warga', st: 'lewat', ket: 'Senin 08.12' },
  { nama: 'Ketua RT', st: 'lewat', ket: 'Senin 10.30' },
  { nama: 'Kelurahan', st: 'kini', ket: 'di meja ini sejak 2 hari' },
  { nama: 'Dinas', st: 'nanti', ket: '' },
]
</script>

<template>
  <div class="tiga">
    <!-- 01 Cepat -->
    <div class="kolom muncul" :class="{ ya: k >= 1 }">
      <svg width="340" height="190" viewBox="0 0 340 190" fill="none" aria-hidden="true">
        <line x1="10" x2="320" y1="96" y2="96" stroke="#e1e4ea" stroke-width="10" stroke-linecap="round" />
        <line x1="10" x2="190" y1="96" y2="96" stroke="#0b7a6e" stroke-width="10" stroke-linecap="round" class="isi-bar" :class="{ ya: k >= 1 }" />
        <circle cx="10" cy="96" r="9" fill="#fff" stroke="#0b7a6e" stroke-width="3" />
        <circle cx="190" cy="96" r="9" fill="#0b7a6e" class="isi-bar-titik" :class="{ ya: k >= 1 }" />
        <text x="4" y="54" class="mono-k">masuk</text><text x="4" y="78" class="jam">08.12</text>
        <text x="190" y="136" class="mono-k" text-anchor="middle">selesai</text><text x="190" y="156" class="jam" text-anchor="middle">09.40</text>
        <line x1="290" x2="290" y1="54" y2="126" stroke="#a86b00" stroke-width="2" stroke-dasharray="4 5" />
        <text x="290" y="44" class="mono-k kuning" text-anchor="middle">batas waktu</text>
      </svg>
      <p class="no">01</p>
      <p class="nama">Cepat</p>
      <p class="ket">Setiap layanan punya batas waktu tertulis. Sistem mencatat jam masuk dan jam selesai, bukan perkiraan.</p>
    </div>

    <!-- 02 Transparan -->
    <div class="kolom muncul" :class="{ ya: k >= 2 }">
      <svg width="340" height="190" viewBox="0 0 340 190" fill="none" aria-hidden="true">
        <line x1="24" x2="24" y1="22" y2="166" stroke="#e1e4ea" stroke-width="2" />
        <line x1="24" x2="24" y1="22" y2="118" stroke="#0b7a6e" stroke-width="2.5" />
        <g v-for="(j, i) in jejak" :key="j.nama" :transform="`translate(24 ${22 + i * 48})`">
          <circle v-if="j.st === 'kini'" r="15" fill="#1f62d6" opacity=".14" class="denyut" />
          <circle r="8" :fill="j.st === 'lewat' ? '#0b7a6e' : j.st === 'kini' ? '#1f62d6' : '#fff'" :stroke="j.st === 'nanti' ? '#cbd0d9' : 'none'" stroke-width="2" />
          <path v-if="j.st === 'lewat'" d="M-3.5 0 l2.5 2.5 l4.5 -5" stroke="#fff" stroke-width="1.8" />
          <text x="22" y="5" :class="['tahap', { redup: j.st === 'nanti' }]">{{ j.nama }}</text>
          <text x="128" y="5" :class="['mono-k', { biru: j.st === 'kini' }]">{{ j.ket }}</text>
        </g>
      </svg>
      <p class="no">02</p>
      <p class="nama">Transparan</p>
      <p class="ket">Pemohon bisa membuka jejaknya sendiri: sedang di meja siapa, sejak kapan.</p>
    </div>

    <!-- 03 Berorientasi pada masyarakat -->
    <div class="kolom muncul" :class="{ ya: k >= 3 }">
      <svg width="340" height="190" viewBox="0 0 340 190" fill="none" aria-hidden="true">
        <circle cx="96" cy="100" r="80" stroke="#cbd0d9" stroke-dasharray="3 6" />
        <circle cx="96" cy="100" r="54" stroke="#0b7a6e" stroke-opacity=".45" />
        <circle cx="96" cy="100" r="30" fill="rgba(11,122,110,.1)" stroke="#0b7a6e" stroke-width="2" />
        <path d="M84 108 v-12 l12 -10 l12 10 v12 Z M92 108 v-7 h8 v7" stroke="#10131a" stroke-width="2" stroke-linejoin="round" fill="#fff" />
        <text x="96" y="64" text-anchor="middle" class="cincin-t">ketua RT</text>
        <text x="96" y="40" text-anchor="middle" class="cincin-t">WhatsApp</text>
        <text x="96" y="16" text-anchor="middle" class="cincin-t redup">kios kelurahan</text>
        <g class="redup-g">
          <text x="200" y="86" class="tahap redup">Dinas mana?</text>
          <text x="200" y="108" class="mono-k">warga tidak</text>
          <text x="200" y="126" class="mono-k">perlu tahu</text>
        </g>
      </svg>
      <p class="no">03</p>
      <p class="nama">Berorientasi pada masyarakat</p>
      <p class="ket">Pintu pertama selalu yang terdekat. Sistem yang meneruskan ke instansi yang berwenang.</p>
    </div>
  </div>
  <p class="catat muncul" :class="{ ya: k >= 1 }">jam & durasi = contoh · target angka tiap ukuran ditetapkan bersama setelah percontohan</p>
</template>

<style scoped>
.tiga { display: grid; grid-template-columns: repeat(3, 1fr); gap: 36px; font-family: 'Plus Jakarta Sans', sans-serif; }
.kolom { border-top: 1px solid #e1e4ea; padding-top: 18px; }
.kolom p { margin: 0; }
.no { font-weight: 800; color: #0b7a6e; font-size: 20px; margin-top: 10px !important; }
.nama { font-weight: 800; font-size: 25px; letter-spacing: -0.02em; line-height: 1.15; margin-top: 2px !important; }
.ket { font-size: 17px; color: #4a5160; line-height: 1.45; margin-top: 8px !important; }
.mono-k { font: 13px 'JetBrains Mono', monospace; fill: #646a78; }
.jam { font-size: 20px; font-weight: 800; fill: #10131a; }
.tahap { font-size: 16px; font-weight: 700; fill: #10131a; }
.cincin-t { font: 13px 'JetBrains Mono', monospace; fill: #0b7a6e; paint-order: stroke; stroke: #f6f7f9; stroke-width: 6px; }
.redup { fill: #646a78 !important; }
.biru { fill: #1f62d6; }
.kuning { fill: #a86b00; }
.isi-bar { stroke-dasharray: 180; stroke-dashoffset: 180; transition: stroke-dashoffset 1.2s .3s cubic-bezier(.45,.05,.25,1); }
.isi-bar.ya { stroke-dashoffset: 0; }
.isi-bar-titik { opacity: 0; transition: opacity .3s 1.4s; }
.isi-bar-titik.ya { opacity: 1; }
.denyut { animation: denyut 1.8s ease-in-out infinite; transform-box: fill-box; transform-origin: center; }
@keyframes denyut { 50% { transform: scale(1.5); opacity: .05; } }
.catat { font: 13px 'JetBrains Mono', monospace; color: #646a78; margin: 18px 0 0; }
.muncul { opacity: 0; transform: translateY(10px); transition: opacity .5s ease, transform .5s cubic-bezier(.2,.7,.2,1); }
.muncul.ya { opacity: 1; transform: none; }
@media (prefers-reduced-motion: reduce) { .denyut { animation: none; } .isi-bar, .isi-bar-titik { transition: none; } }
</style>
