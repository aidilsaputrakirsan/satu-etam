<script setup>
// Peta jalan: lingkaran wilayah yang membesar — 5 RT Sepinggan Baru → satu kelurahan → satu kecamatan → satu kota → Kaltim.
// Per klik (frontmatter `clicks: 4`): fase 1..4 menyala. Fase 0 sudah selesai sejak awal. Durasi tidak dicantumkan (diputuskan bersama mitra).
import { computed } from 'vue'
import { useSlideContext, useNav } from '@slidev/client'

const { $clicks } = useSlideContext()
const { isPrintMode } = useNav()
const k = computed(() => (isPrintMode.value ? 99 : $clicks.value))

const fase = [
  { no: 0, cakup: '5 RT', r: 22, judul: 'Sudah berjalan', isi: 'RT 44, 46, 47, 56, 64 Sepinggan Baru: iuran, data warga, surat, posyandu; dasbor pemkot & Tanya Data (2026).' },
  { no: 1, cakup: '1 kelurahan', r: 52, judul: 'Percontohan Sepinggan Baru', isi: 'Semua RT di kelurahan bergabung. Batas RT dipetakan dan disahkan lurah. Lapor tamu & aduan dibuka.' },
  { no: 2, cakup: '1 kecamatan', r: 92, judul: 'Layanan kelurahan', isi: 'Surat bertanda tangan elektronik + QR. Aduan sampai dinas. Pelatihan ketua RT berjenjang.' },
  { no: 3, cakup: '1 kota', r: 140, judul: 'Balikpapan, 1.784 RT', isi: 'Pertukaran data antar-OPD, peta tematik, arus kota, peringatan dini banjir.' },
  { no: 4, cakup: 'Kaltim', r: 196, judul: 'Direplikasi', isi: 'Pola yang sama untuk kota/kabupaten tetangga, termasuk penyangga IKN.' },
]
const aktif = computed(() => Math.min(k.value, 4))
</script>

<template>
  <div class="jalan">
    <svg width="440" height="420" viewBox="0 0 440 420" fill="none" aria-hidden="true">
      <g v-for="f in [...fase].reverse()" :key="f.no">
        <circle cx="220" cy="210" :r="f.r" :fill="f.no === 0 ? '#0b7a6e' : aktif >= f.no ? 'rgba(11,122,110,.06)' : 'transparent'"
                :stroke="aktif >= f.no ? (aktif === f.no ? '#1f62d6' : '#0b7a6e') : '#e1e4ea'" :stroke-width="aktif === f.no ? 2.5 : 1.5"
                :stroke-dasharray="aktif >= f.no ? '' : '4 6'" class="cincin" />
        <rect v-if="f.no > 0" :x="220 - (f.cakup.length * 8 + 16) / 2" :y="210 - f.r - 10" :width="f.cakup.length * 8 + 16" height="20" rx="5" fill="#f6f7f9" />
        <text v-if="f.no > 0" x="220" :y="210 - f.r + 5" text-anchor="middle" class="cakup" :class="{ ya: aktif >= f.no }">{{ f.cakup }}</text>
      </g>
      <text x="220" y="215" text-anchor="middle" class="inti">5 RT</text>
    </svg>
    <div class="daftar">
      <div v-for="f in fase" :key="f.no" :class="{ mati: f.no > aktif, fokus: f.no === aktif && f.no > 0 && !isPrintMode }">
        <p class="no">fase {{ f.no }}</p>
        <div>
          <p class="judul">{{ f.judul }}</p>
          <p class="isi">{{ f.isi }}</p>
        </div>
      </div>
    </div>
  </div>
</template>

<style scoped>
.jalan { display: grid; grid-template-columns: 440px 1fr; gap: 40px; align-items: center; font-family: 'Plus Jakarta Sans', sans-serif; }
.cincin { transition: stroke .4s, fill .4s, stroke-width .3s; }
.cakup { font: 13px 'JetBrains Mono', monospace; fill: #cbd0d9; transition: fill .4s; }
.cakup.ya { fill: #0b7a6e; }
.inti { font-size: 12px; font-weight: 800; fill: #fff; }
.daftar > div { display: grid; grid-template-columns: 70px 1fr; gap: 12px; padding: 10px 0 10px 10px; border-top: 1px solid #e1e4ea; transition: opacity .4s, background .4s; }
.daftar > div.mati { opacity: .22; }
.daftar > div.fokus { background: linear-gradient(90deg, rgba(31,98,214,.07), transparent 80%); }
.daftar p { margin: 0; }
.no { font-family: 'JetBrains Mono', monospace; font-size: 14px; color: #0b7a6e; padding-top: 4px; }
.judul { font-weight: 800; font-size: 20px; letter-spacing: -0.015em; }
.isi { font-size: 15px; color: #4a5160; line-height: 1.4; margin-top: 2px !important; }
</style>
