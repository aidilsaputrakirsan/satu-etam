<script setup>
// Empat lapis Satu Etam, disusun dari bawah ke atas. Paket data bergerak naik-turun antar lapis.
// Per klik (frontmatter `clicks: 4`): 1 identitas & keamanan · 2 pertukaran data · 3 modul layanan · 4 kanal.
import { computed } from 'vue'
import { useSlideContext, useNav } from '@slidev/client'

const { $clicks } = useSlideContext()
const { isPrintMode } = useNav()
const k = computed(() => (isPrintMode.value ? 99 : $clicks.value))

const lapis = [
  { no: 4, nama: 'Kanal', isi: ['aplikasi warga (PWA)', 'bot WhatsApp', 'kios kelurahan', 'dasbor pemkot', 'ruang kendali'], ket: 'Warga memilih pintu yang paling mudah baginya.' },
  { no: 3, nama: 'Modul layanan', isi: ['RT & RW', 'kelurahan', 'kesehatan', 'sosial', 'aduan', 'kebencanaan', '…'], ket: 'Tiap modul kecil dan bisa dipasang bertahap.' },
  { no: 2, nama: 'Pertukaran data', isi: ['katalog Satu Data', 'API antar-instansi', 'log siapa membaca apa', 'izin per keperluan'], ket: 'Instansi saling meminta data lewat satu jalur yang dicatat, tidak menyalin database.' },
  { no: 1, nama: 'Identitas & keamanan', isi: ['NIK / IKD', 'satu akun (SSO)', 'tanda tangan elektronik', 'peran & wilayah', 'enkripsi'], ket: 'Siapa Anda, dan apa yang boleh Anda lihat.' },
]
const aktif = computed(() => Math.min(k.value, 4))
</script>

<template>
  <div class="lapis-wrap">
    <div v-for="l in lapis" :key="l.no" class="lapis" :class="{ ya: aktif >= l.no, fokus: aktif === l.no && !isPrintMode }">
      <span class="no mono">0{{ l.no }}</span>
      <div class="kepala">
        <p class="nama">{{ l.nama }}</p>
        <p class="ket">{{ l.ket }}</p>
      </div>
      <p class="isi">
        <template v-for="(x, i) in l.isi" :key="x"><span>{{ x }}</span><i v-if="i < l.isi.length - 1"> · </i></template>
      </p>
      <span class="paket" v-if="l.no < 4" :class="{ jalan: aktif > l.no }" />
    </div>
  </div>
</template>

<style scoped>
.lapis-wrap { position: relative; display: flex; flex-direction: column; border-top: 1px solid #e1e4ea; }
.lapis-wrap::before { content: ''; position: absolute; left: -22px; top: 0; bottom: 0; width: 2px; background: #e1e4ea; }
.lapis { position: relative; display: grid; grid-template-columns: 60px 330px 1fr; gap: 20px; align-items: center; padding: 18px 0; border-bottom: 1px solid #e1e4ea;
  opacity: .18; transform: translateY(8px); transition: opacity .5s ease, transform .5s cubic-bezier(.2,.7,.2,1), background .4s; }
.lapis.ya { opacity: 1; transform: none; }
.lapis.fokus { background: linear-gradient(90deg, rgba(11,122,110,.08), transparent 70%); }
.lapis p { margin: 0; }
.no { font-weight: 800; font-size: 26px; color: #0b7a6e; padding-left: 8px; }
.mono { font-family: 'JetBrains Mono', monospace; }
.nama { font-weight: 800; font-size: 26px; letter-spacing: -0.02em; line-height: 1.15; }
.ket { font-size: 15px; color: #4a5160; line-height: 1.35; margin-top: 4px !important; }
.isi { font-family: 'JetBrains Mono', monospace; font-size: 15px; color: #10131a; line-height: 1.7; }
.isi i { color: #cbd0d9; font-style: normal; }
.paket { position: absolute; left: -26px; top: -6px; width: 10px; height: 10px; border-radius: 50%; background: #1f62d6; opacity: 0; }
.paket.jalan { animation: naik 1.8s ease-in-out infinite; }
@keyframes naik { 0% { opacity: 0; transform: translateY(40px); } 30% { opacity: 1; } 100% { opacity: 0; transform: translateY(-16px); } }
@media (prefers-reduced-motion: reduce) { .paket.jalan { animation: none; } .lapis { transition: none; } }
</style>
