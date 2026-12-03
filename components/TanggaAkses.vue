<script setup>
// Akses bertingkat sebagai tangga: makin tinggi jabatan, makin agregat datanya. Tiap anak tangga punya gambar
// "bentuk data" yang dilihat: kartu diri (rinci) → titik warga → batang per RT → satu kolom urusan → satu angka per wilayah.
// Gambar = skematik, tanpa data asli. Per klik (frontmatter `clicks: 5`): anak tangga ke-n muncul. Ekspor: semuanya.
import { computed } from 'vue'
import { useSlideContext, useNav } from '@slidev/client'

const { $clicks } = useSlideContext()
const { isPrintMode } = useNav()
const k = computed(() => (isPrintMode.value ? 99 : $clicks.value))

const anak = [
  { nama: 'Warga', ket: 'Data dirinya sendiri, plus siapa saja yang pernah membukanya.' },
  { nama: 'Ketua RT', ket: 'Warga di RT-nya. Bendahara tidak melihat KTP/KK.', berlaku: true },
  { nama: 'Lurah · Camat', ket: 'Angka per RT, dan kasus yang memang diteruskan kepadanya.' },
  { nama: 'Dinas', ket: 'Sesuai urusannya saja. Dinas Sosial melihat desil, bukan iuran.' },
  { nama: 'Wali Kota', ket: 'Agregat lintas wilayah, tanpa data pribadi & keuangan RT.', berlaku: true },
]
const batang = [34, 52, 26, 44, 60, 38]
</script>

<template>
  <div class="tangga">
    <div class="arah muncul" :class="{ ya: k >= 2 }">
      <span>rinci</span><i /><span class="biru">agregat</span>
    </div>
    <div class="baris-tangga">
      <div v-for="(a, i) in anak" :key="a.nama" class="anak muncul" :class="{ ya: k >= i + 1 }">
        <svg width="180" height="118" viewBox="0 0 180 118" fill="none" aria-hidden="true">
          <!-- 01 kartu diri -->
          <g v-if="i === 0">
            <rect x="22" y="14" width="136" height="88" rx="8" fill="#fff" stroke="#10131a" stroke-width="1.6" />
            <circle cx="50" cy="44" r="12" fill="#e1e4ea" />
            <rect x="72" y="34" width="70" height="6" rx="3" fill="#10131a" />
            <rect x="72" y="48" width="54" height="5" rx="2.5" fill="#cbd0d9" />
            <rect x="36" y="68" width="106" height="5" rx="2.5" fill="#cbd0d9" />
            <rect x="36" y="80" width="80" height="5" rx="2.5" fill="#cbd0d9" />
            <path d="M120 96 q12 -12 24 0 q-12 12 -24 0 Z" fill="#fff" stroke="#0b7a6e" stroke-width="1.6" />
            <circle cx="132" cy="96" r="3" fill="#0b7a6e" />
          </g>
          <!-- 02 titik warga satu RT -->
          <g v-else-if="i === 1">
            <circle v-for="n in 24" :key="n" :cx="36 + ((n - 1) % 6) * 22" :cy="26 + Math.floor((n - 1) / 6) * 22" r="6.5" fill="#0b7a6e" :opacity="n % 7 === 0 ? 0.35 : 0.85" />
          </g>
          <!-- 03 batang per RT -->
          <g v-else-if="i === 2">
            <line x1="26" x2="160" y1="100" y2="100" stroke="#cbd0d9" />
            <rect v-for="(h, j) in batang" :key="j" :x="32 + j * 21" :y="100 - h * 1.3" width="13" :height="h * 1.3" rx="2" fill="#0b7a6e" opacity=".8" />
          </g>
          <!-- 04 satu kolom urusan -->
          <g v-else-if="i === 3">
            <rect v-for="r in 5" :key="r" x="26" :y="12 + (r - 1) * 18" width="128" height="12" rx="3" fill="#e1e4ea" />
            <rect x="104" y="8" width="36" height="96" rx="5" fill="rgba(31,98,214,.12)" stroke="#1f62d6" stroke-width="1.6" />
            <rect v-for="r in 5" :key="'d' + r" x="112" :y="15 + (r - 1) * 18" width="20" height="6" rx="3" fill="#1f62d6" />
            <text x="122" y="116" text-anchor="middle" class="mini biru">desil</text>
          </g>
          <!-- 05 satu angka per kecamatan -->
          <g v-else>
            <g v-for="n in 6" :key="n" :transform="`translate(${28 + ((n - 1) % 3) * 44} ${16 + Math.floor((n - 1) / 3) * 46})`">
              <rect width="38" height="38" rx="6" fill="#1f62d6" :opacity="0.55 + ((n * 37) % 40) / 100" />
            </g>
          </g>
        </svg>
        <div class="anak-tangga" :style="{ height: 36 + i * 30 + 'px' }">
          <span class="no">0{{ i + 1 }}</span>
        </div>
      </div>
    </div>
    <div class="baris-teks">
      <div v-for="(a, i) in anak" :key="a.nama" class="muncul" :class="{ ya: k >= i + 1 }">
        <p class="nama">{{ a.nama }}</p>
        <p class="ket">{{ a.ket }}</p>
        <p v-if="a.berlaku" class="berlaku">✓ sudah berlaku di aplikasi</p>
      </div>
    </div>
  </div>
</template>

<style scoped>
.tangga { font-family: 'Plus Jakarta Sans', sans-serif; position: relative; }
.arah { position: absolute; right: 0; top: -6px; display: flex; align-items: center; gap: 10px; font: 13px 'JetBrains Mono', monospace; color: #646a78; }
.arah i { display: block; width: 120px; height: 2px; background: linear-gradient(90deg, #0b7a6e, #1f62d6); position: relative; }
.arah i::after { content: ''; position: absolute; right: -1px; top: -4px; border: solid #1f62d6; border-width: 0 2px 2px 0; padding: 4px; transform: rotate(-45deg); }
.baris-tangga, .baris-teks { display: grid; grid-template-columns: repeat(5, 1fr); gap: 14px; }
.baris-tangga { align-items: end; }
.anak { display: flex; flex-direction: column; align-items: center; }
.anak svg { display: block; margin-bottom: 8px; }
.anak-tangga { width: 100%; background: linear-gradient(180deg, rgba(11,122,110,.12), rgba(11,122,110,.04)); border-top: 3px solid #0b7a6e; display: flex; align-items: flex-start; padding: 8px 12px; }
.anak:nth-child(4) .anak-tangga, .anak:nth-child(5) .anak-tangga { border-top-color: #1f62d6; background: linear-gradient(180deg, rgba(31,98,214,.12), rgba(31,98,214,.04)); }
.no { font-weight: 800; font-size: 18px; color: #0b7a6e; }
.anak:nth-child(4) .no, .anak:nth-child(5) .no { color: #1f62d6; }
.baris-teks { border-top: 1px solid #cbd0d9; padding-top: 12px; }
.baris-teks p { margin: 0; }
.nama { font-weight: 800; font-size: 20px; letter-spacing: -0.015em; }
.ket { font-size: 15px; color: #4a5160; line-height: 1.4; margin-top: 4px !important; }
.berlaku { font: 12.5px 'JetBrains Mono', monospace; color: #0b7a6e; margin-top: 6px !important; }
.mini { font: 11px 'JetBrains Mono', monospace; }
.biru { fill: #1f62d6; color: #1f62d6; }
.muncul { opacity: 0; transform: translateY(10px); transition: opacity .5s ease, transform .5s cubic-bezier(.2,.7,.2,1); }
.muncul.ya { opacity: 1; transform: none; }
</style>
