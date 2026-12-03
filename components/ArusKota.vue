<script setup>
// Arus keluar-masuk kota: lima "pintu" Balikpapan (posisi perkiraan) dengan partikel masuk/keluar.
// Per klik (frontmatter `clicks: 4`): 1 pintu & arus · 2 tiga cara menghitung · 3 garis privasi · 4 pintu terdekat = RT.
// Angka per pintu = ILUSTRASI (bukan data). Ekspor: keadaan akhir.
import { computed } from 'vue'
import { useSlideContext, useNav } from '@slidev/client'
import { wilayah, proyeksi, bingkai } from '../utils/peta.js'

const { $clicks } = useSlideContext()
const { isPrintMode } = useNav()
const k = computed(() => (isPrintMode.value ? 99 : $clicks.value))

const W = 560, H = 440
const vb = bingkai(wilayah.kota.bbox, { W, H, pad: 0.16 })
const s = vb.w / W
// [nama, lon, lat, arah keluar (derajat, 0 = timur, 90 = selatan), label: [dx, dy, anchor] dalam piksel layar]
const PINTU = [
  ['Bandara Sepinggan', 116.8947, -1.2683, 100, [14, 20, 'start']],
  ['Pelabuhan Semayang', 116.8060, -1.2690, 150, [-14, -10, 'end']],
  ['Penyeberangan Kariangau', 116.7950, -1.1700, 200, [12, 26, 'start']],
  ['Terminal Batu Ampar', 116.8640, -1.2150, 300, [14, 18, 'start']],
  ['Tol Balikpapan–Samarinda', 116.9000, -1.1420, 290, [14, 5, 'start']],
].map(([nama, lon, lat, arah, [dx, dy, anchor]], i) => {
  const [x, y] = proyeksi(lon, lat)
  const a = (arah * Math.PI) / 180, L = 70 * s
  return { nama, x, y, ox: x + Math.cos(a) * L, oy: y + Math.sin(a) * L, i, lx: x + dx * s, ly: y + dy * s, anchor }
})

const cara = [
  { judul: 'Penghitung di gerbang', isi: 'Sensor menghitung orang lewat, arah, dan jam. Tidak menyimpan wajah.', contoh: 'Amsterdam: kamera tinggi & sensor radar, kota hanya menerima angka agregat.' },
  { judul: 'Data posisi ponsel', isi: 'Operator seluler mengolah sinyal jadi angka asal-tujuan per wilayah.', contoh: 'BPS memakai Mobile Positioning Data untuk statistik wisatawan sejak 2016.' },
  { judul: 'Manifes & tiket', isi: 'Jumlah penumpang per rute dari bandara, pelabuhan, dan operator bus.', contoh: 'Kota meminta rekap harian, bukan daftar nama.' },
]
</script>

<template>
  <div class="arus">
    <svg :width="W" :height="H" :viewBox="`${vb.x} ${vb.y} ${vb.w} ${vb.h}`" aria-hidden="true">
      <rect :x="vb.x" :y="vb.y" :width="vb.w" :height="vb.h" fill="#e9edf2" rx="0" />
      <path v-for="kc in wilayah.kecamatan" :key="kc.code" :d="kc.d" fill="#fff" stroke="#cbd0d9" stroke-width="1" vector-effect="non-scaling-stroke" />
      <g v-for="p in PINTU" :key="p.nama" :class="['muncul', { ya: k >= 1 }]">
        <line :x1="p.x" :y1="p.y" :x2="p.ox" :y2="p.oy" stroke="#cbd0d9" :stroke-width="1.5" stroke-dasharray="4 6" vector-effect="non-scaling-stroke" />
        <template v-if="!isPrintMode">
          <circle v-for="n in 3" :key="'m' + n" :r="3.2 * s" fill="#0b7a6e">
            <animateMotion :path="`M${p.ox} ${p.oy} L${p.x} ${p.y}`" :dur="2.2 + p.i * 0.3 + 's'" :begin="n * 0.7 + 's'" repeatCount="indefinite" />
          </circle>
          <circle v-for="n in 2" :key="'k' + n" :r="3.2 * s" fill="#1f62d6">
            <animateMotion :path="`M${p.x} ${p.y} L${p.ox} ${p.oy}`" :dur="2.6 + p.i * 0.2 + 's'" :begin="n * 1.1 + 's'" repeatCount="indefinite" />
          </circle>
        </template>
        <template v-else>
          <!-- ekspor: arus digambar diam (dua masuk, satu keluar) -->
          <circle v-for="t in [0.3, 0.65]" :key="'pm' + t" :cx="p.ox + (p.x - p.ox) * t" :cy="p.oy + (p.y - p.oy) * t" :r="3.2 * s" fill="#0b7a6e" />
          <circle :cx="p.x + (p.ox - p.x) * 0.85" :cy="p.y + (p.oy - p.y) * 0.85" :r="3.2 * s" fill="#1f62d6" />
        </template>
        <circle :cx="p.x" :cy="p.y" :r="7 * s" fill="#10131a" stroke="#fff" :stroke-width="2 * s" />
        <text :x="p.lx" :y="p.ly" :text-anchor="p.anchor" :font-size="13 * s" :stroke-width="4 * s" class="nama">{{ p.nama }}</text>
      </g>
      <!-- garis privasi: lingkar kota -->
      <g :class="['muncul', { ya: k >= 3 }]">
        <ellipse :cx="(wilayah.kota.bbox[0] + wilayah.kota.bbox[2]) / 2" :cy="(wilayah.kota.bbox[1] + wilayah.kota.bbox[3]) / 2"
                 :rx="(wilayah.kota.bbox[2] - wilayah.kota.bbox[0]) * 0.66" :ry="(wilayah.kota.bbox[3] - wilayah.kota.bbox[1]) * 0.64"
                 fill="none" stroke="#c0392b" stroke-width="2" stroke-dasharray="8 8" vector-effect="non-scaling-stroke" />
      </g>
    </svg>

    <div class="kanan">
      <div class="legenda muncul" :class="{ ya: k >= 1 }">
        <span><i class="masuk" /> masuk</span><span><i class="keluar" /> keluar</span><span class="samar">posisi pintu perkiraan · arus ilustrasi</span>
      </div>
      <div v-if="isPrintMode" class="isi ringkas">
        <p class="label-kolom">tiga cara menghitung</p>
        <div v-for="(c, i) in cara" :key="c.judul" class="baris-r"><span class="no">0{{ i + 1 }}</span><p><b>{{ c.judul }}.</b> {{ c.isi }}</p></div>
        <p class="label-kolom" style="margin-top: 14px !important">garis privasi (lingkar merah)</p>
        <p class="ket">Pemkot menerima angka per jam, per pintu, per asal-tujuan. Nama tetap di Imigrasi, maskapai, dan operator.</p>
        <p class="label-kolom" style="margin-top: 14px !important">pintu terdekat</p>
        <p class="ket">Satu-satunya jalur bernama: lapor tamu & pindah-datang lewat ketua RT, karena warga sendiri yang melapor.</p>
      </div>
      <Transition v-else name="ganti" mode="out-in">
        <div v-if="k >= 4" key="4" class="isi">
          <p class="label-kolom">pintu terdekat</p>
          <p class="judul">Pintu paling dekat ke warga tetap <span class="aksen">RT</span>.</p>
          <p class="ket">Lapor tamu 1×24 jam dan pindah-datang dicatat ketua RT, lalu diteruskan ke Disdukcapil. Hanya jalur ini yang memuat nama, karena warganya sendiri yang melapor.</p>
        </div>
        <div v-else-if="k >= 3" key="3" class="isi">
          <p class="label-kolom">garis privasi</p>
          <p class="judul">Kota melihat <span class="aksen">arus</span>. Nama tetap di pemiliknya.</p>
          <p class="ket">Data penumpang tetap di Imigrasi, maskapai, dan operator. Pemkot menerima angka per jam, per pintu, per asal-tujuan. Nama hanya dibuka lewat proses hukum (UU PDP No. 27/2022).</p>
        </div>
        <div v-else-if="k >= 2" key="2" class="isi cara">
          <p class="label-kolom">tiga cara menghitung</p>
          <div v-for="(c, i) in cara" :key="c.judul">
            <p class="no">0{{ i + 1 }}</p>
            <div><p class="sub">{{ c.judul }}</p><p class="ket">{{ c.isi }}</p><p class="contoh">{{ c.contoh }}</p></div>
          </div>
        </div>
        <div v-else-if="k >= 1" key="1" class="isi">
          <p class="label-kolom">lima pintu kota</p>
          <p class="judul">Udara, laut, darat. Setiap pintu punya pemilik data yang berbeda.</p>
          <p class="ket">Pertanyaan yang berguna bagi kota: berapa orang keluar-masuk hari ini, dari mana, ke mana, dan jam berapa paling padat.</p>
        </div>
      </Transition>
    </div>
  </div>
</template>

<style scoped>
.arus { display: grid; grid-template-columns: 560px 1fr; gap: 36px; align-items: center; font-family: 'Plus Jakarta Sans', sans-serif; }
svg { border-radius: 14px; border: 1px solid #e1e4ea; display: block; }
.nama { font-weight: 700; fill: #10131a; paint-order: stroke; stroke: #e9edf2; stroke-linejoin: round; }
.muncul { opacity: 0; transition: opacity .5s ease; }
.muncul.ya { opacity: 1; }
.legenda { display: flex; gap: 16px; font-size: 14px; color: #4a5160; margin-bottom: 14px; }
.legenda i { display: inline-block; width: 9px; height: 9px; border-radius: 50%; margin-right: 6px; }
.masuk { background: #0b7a6e; } .keluar { background: #1f62d6; }
.samar { color: #646a78; font-family: 'JetBrains Mono', monospace; font-size: 13px; }
.isi p { margin: 0; }
.judul { font-weight: 800; font-size: 30px; line-height: 1.18; letter-spacing: -0.02em; margin: 6px 0 12px !important; }
.aksen { color: #0b7a6e; }
.ket { font-size: 17px; color: #4a5160; line-height: 1.45; }
.cara > div { display: grid; grid-template-columns: 40px 1fr; gap: 8px; padding: 10px 0; border-top: 1px solid #e1e4ea; }
.no { font-family: 'JetBrains Mono', monospace; color: #0b7a6e; font-weight: 700; font-size: 14px; padding-top: 3px; }
.sub { font-weight: 800; font-size: 19px; }
.cara .ket { font-size: 15px; margin-top: 2px !important; }
.ringkas .ket { font-size: 15px; }
.baris-r { display: grid; grid-template-columns: 34px 1fr; padding: 6px 0; border-top: 1px solid #e1e4ea; font-size: 15px; line-height: 1.4; color: #4a5160; }
.baris-r b { color: #10131a; }
.contoh { font-size: 14px; color: #1f62d6; margin-top: 4px !important; }
.ganti-enter-active, .ganti-leave-active { transition: opacity .25s ease, transform .3s cubic-bezier(.2,.7,.2,1); }
.ganti-enter-from { opacity: 0; transform: translateY(10px); }
.ganti-leave-to { opacity: 0; transform: translateY(-6px); }
</style>
