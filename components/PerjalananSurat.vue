<script setup>
// Empat lapis Satu Etam, dijelaskan lewat SATU permintaan: warga minta surat domisili lewat WhatsApp.
// Paket (titik biru) turun dari kanal → modul → jalur data → identitas, lalu kembali sebagai surat ber-QR.
// Per klik (frontmatter `clicks: 5`). Ekspor: rute penuh + daftar ringkas. Balikpapan tidak memakai RW → tidak ada RW.
import { computed } from 'vue'
import { useSlideContext, useNav } from '@slidev/client'

const { $clicks } = useSlideContext()
const { isPrintMode } = useNav()
const cetak = computed(() => isPrintMode.value)
const k = computed(() => (cetak.value ? 5 : Math.min($clicks.value, 5)))

const IKON = {
  hp: 'M-6 -11 h12 a2 2 0 0 1 2 2 v18 a2 2 0 0 1 -2 2 h-12 a2 2 0 0 1 -2 -2 v-18 a2 2 0 0 1 2 -2 Z M-2 7 h4',
  chat: 'M-10 -7 a3 3 0 0 1 3 -3 h14 a3 3 0 0 1 3 3 v8 a3 3 0 0 1 -3 3 h-8 l-6 5 v-5 h-0 a3 3 0 0 1 -3 -3 Z',
  gedung: 'M-11 10 h22 M-8 10 v-11 h16 v11 M-11 -1 l11 -9 l11 9 M-3 10 v-6 h6 v6',
  monitor: 'M-11 -8 h22 v13 h-22 Z M-4 10 h8 M0 5 v5',
  koin: 'M-9 0 a9 9 0 1 0 18 0 a9 9 0 1 0 -18 0 M0 -5 v10 M-3 -2 h6 M-3 2 h6',
  dok: 'M-7 -10 h9 l5 5 v15 h-14 Z M2 -10 v5 h5 M-4 0 h8 M-4 4 h8',
  hati: 'M0 9 l-8 -8 a4.5 4.5 0 0 1 8 -6 a4.5 4.5 0 0 1 8 6 Z',
  megafon: 'M-10 -3 v6 h4 l10 6 v-18 l-10 6 Z M-6 3 l2 6 M8 -3 v6',
  awas: 'M0 -10 l10 18 h-20 Z M0 -3 v5 M0 5 v1',
  db: 'M-8 -7 a8 3 0 1 0 16 0 a8 3 0 1 0 -16 0 v14 a8 3 0 0 0 16 0 v-14 M-8 0 a8 3 0 0 0 16 0',
  log: 'M-7 -10 h14 v20 h-14 Z M-4 -5 h8 M-4 -1 h8 M-4 3 h5',
  kartu: 'M-11 -7 h22 v14 h-22 Z M-6 -1 a2.4 2.4 0 1 0 0.01 0 M-8 4 h6 M2 -2 h6 M2 2 h5',
  kunci: 'M-9 0 a4 4 0 1 0 8 0 a4 4 0 1 0 -8 0 M-1 0 h10 M6 0 v4 M9 0 v3',
  pena: 'M-8 7 l2 -5 l11 -11 l3 3 l-11 11 Z M2 -6 l3 3 M-10 11 h20',
  perisai: 'M0 -10 l8 3 v6 c0 6 -4 9 -8 11 c-4 -2 -8 -5 -8 -11 v-6 Z M-3 0 l2 2 l4 -4',
}

const W = 1120, X0 = 250, X1 = 1090, TINGGI = 70, ATAS = 8
const lapis = [
  { no: '04', nama: 'kanal', simpul: [['hp', 'aplikasi warga'], ['chat', 'WhatsApp'], ['gedung', 'kios kelurahan'], ['monitor', 'dasbor pemkot']] },
  { no: '03', nama: 'modul layanan', simpul: [['koin', 'iuran'], ['dok', 'surat'], ['hati', 'posyandu'], ['megafon', 'aduan'], ['awas', 'bencana']] },
  { no: '02', nama: 'jalur data', simpul: [['db', 'data warga RT'], ['db', 'Disdukcapil'], ['db', 'Dinas Sosial'], ['log', 'catatan akses']] },
  { no: '01', nama: 'identitas & keamanan', simpul: [['kartu', 'NIK / KTP digital'], ['kunci', 'satu akun'], ['perisai', 'hak akses'], ['pena', 'tanda tangan elektronik']] },
].map((l, i) => ({
  ...l, y: ATAS + i * TINGGI + TINGGI / 2 - 8,
  simpul: l.simpul.map(([ikon, label], j) => ({ ikon, label, x: X0 + ((j + 0.5) * (X1 - X0)) / l.simpul.length })),
}))
const titik = (li, sj) => ({ x: lapis[li].simpul[sj].x, y: lapis[li].y })

// Rute per langkah: daftar simpul [lapis, simpul] yang dilalui sampai langkah itu
const langkah = [
  { lapis: 0, sorot: [[0, 1]], judul: 'Warga mengetik "minta surat domisili" di WhatsApp.', ket: 'Tidak perlu memasang aplikasi atau datang ke kantor. Pintu mana pun sah.' },
  { lapis: 1, sorot: [[1, 1]], judul: 'Modul surat menerima, dan butuh data KK serta alamat.', ket: 'Modul hanya tahu cara membuat surat; datanya tidak disimpan ulang di modul.' },
  { lapis: 2, sorot: [[2, 0], [2, 3]], judul: 'Data KK diminta dari data warga RT, dan permintaannya dicatat.', ket: 'Warga bisa melihat catatan: "modul surat membaca data KK Anda, 09.12". Tidak ada fotokopi.' },
  { lapis: 3, sorot: [[3, 0], [3, 2], [3, 3]], judul: 'Sistem memastikan pemohon pemilik NIK, lalu ketua RT menandatangani.', ket: 'Tanda tangan elektronik, dengan hak akses sesuai peran dan wilayahnya.' },
  { lapis: 0, sorot: [[0, 1]], judul: 'Surat ber-QR kembali ke WhatsApp warga.', ket: 'Siapa pun bisa memindai QR untuk mengecek keasliannya. Jejaknya tersimpan.' },
]
const RUTE = [[0, 1], [1, 1], [2, 0], [2, 3], [3, 0], [3, 2], [3, 3], [0, 1]]
const panjangRute = [0, 1, 2, 4, 7, 8] // jumlah simpul rute yang sudah dilalui per langkah (k)
// Antar-lapis: lengkung bersudut tegak (tidak menyilang label secara diagonal). Satu lapis: garis lurus.
// Jalan pulang (identitas → WhatsApp) memutar di tepi kanan lalu lewat atas, supaya tidak memotong seluruh diagram.
const ruas = (a, b) => (a.y === b.y ? ` L${b.x} ${b.y}` : ` C${a.x} ${(a.y + b.y) / 2} ${b.x} ${(a.y + b.y) / 2} ${b.x} ${b.y}`)
function pulang(a, b) {
  const xk = W - 8, ya = 2, r = 10
  return ` L${xk - r} ${a.y} Q${xk} ${a.y} ${xk} ${a.y - r} L${xk} ${ya + r} Q${xk} ${ya} ${xk - r} ${ya} L${b.x + r} ${ya} Q${b.x} ${ya} ${b.x} ${ya + r} L${b.x} ${b.y - 19}`
}
const ruteD = computed(() => {
  const n = panjangRute[k.value]
  const pts = RUTE.slice(0, n).map(([l, s]) => titik(l, s))
  if (pts.length < 2) return ''
  let d = `M${pts[0].x} ${pts[0].y}`
  for (let i = 1; i < pts.length; i++) d += i === 7 ? pulang(pts[i - 1], pts[i]) : ruas(pts[i - 1], pts[i])
  return d
})
const paket = computed(() => (k.value === 0 ? titik(0, 1) : titik(...RUTE[panjangRute[k.value] - 1])))
const sorotan = computed(() => new Set((langkah[k.value - 1]?.sorot || []).map(([l, s]) => `${l}-${s}`)))
const dilalui = computed(() => new Set(RUTE.slice(0, panjangRute[k.value]).map(([l, s]) => `${l}-${s}`)))
</script>

<template>
  <div :style="{ width: W + 'px' }" class="perjalanan">
    <svg :width="W" :height="ATAS + TINGGI * 4" :viewBox="`0 0 ${W} ${ATAS + TINGGI * 4}`" fill="none" aria-hidden="true" style="overflow: visible">
      <g v-for="(l, i) in lapis" :key="l.no">
        <rect x="0" :y="ATAS + i * TINGGI" :width="W" :height="TINGGI" :fill="k > 0 && langkah[k - 1].lapis === i && !cetak ? 'rgba(11,122,110,.07)' : 'transparent'" class="pita" />
        <line x1="0" :x2="W" :y1="ATAS + (i + 1) * TINGGI" :y2="ATAS + (i + 1) * TINGGI" stroke="#e1e4ea" />
        <text x="6" :y="l.y + 6" class="no">{{ l.no }}</text>
        <text x="42" :y="l.y + 6" class="nama-lapis">{{ l.nama }}</text>
      </g>
      <line x1="0" :x2="W" :y1="ATAS" :y2="ATAS" stroke="#e1e4ea" />

      <!-- rute paket -->
      <path v-if="ruteD" :d="ruteD" stroke="#1f62d6" stroke-width="2.4" stroke-dasharray="6 6" class="rute" />

      <g v-for="(l, i) in lapis" :key="'s' + l.no">
        <g v-for="(s, j) in l.simpul" :key="s.label" :transform="`translate(${s.x} ${l.y})`"
           :class="['simpul', { sorot: sorotan.has(`${i}-${j}`), lalu: dilalui.has(`${i}-${j}`) }]">
          <circle r="19" class="bulat" />
          <path :d="IKON[s.ikon]" class="ikon" stroke-linecap="round" stroke-linejoin="round" />
          <text y="34" text-anchor="middle" class="label">{{ s.label }}</text>
        </g>
      </g>

      <g v-if="!cetak" class="paket" :style="{ transform: `translate(${paket.x}px, ${paket.y - 26}px)` }">
        <circle r="7" fill="#1f62d6" stroke="#fff" stroke-width="2.5" />
        <path v-if="k === 5" d="M-3 0 l2 2 l4 -4" stroke="#fff" stroke-width="1.8" />
      </g>
    </svg>

    <div v-if="!cetak" class="fokus">
      <Transition name="ganti" mode="out-in">
        <div v-if="k > 0" :key="k" class="isi">
          <p class="besar">{{ k }}</p>
          <div>
            <p class="judul">{{ langkah[k - 1].judul }}</p>
            <p class="ket">{{ langkah[k - 1].ket }}</p>
          </div>
        </div>
        <div v-else key="0" class="isi">
          <p class="besar redup">→</p>
          <div><p class="judul">Ikuti satu permintaan surat domisili melewati empat lapis.</p></div>
        </div>
      </Transition>
    </div>
    <div v-else class="ringkas">
      <div v-for="(l, i) in langkah" :key="i"><span class="n">{{ i + 1 }}</span><span>{{ l.judul }}</span></div>
    </div>
  </div>
</template>

<style scoped>
.perjalanan { font-family: 'Plus Jakarta Sans', sans-serif; }
.pita { transition: fill .4s ease; }
.no { font: 700 14px 'JetBrains Mono', monospace; fill: #0b7a6e; }
.nama-lapis { font: 14px 'JetBrains Mono', monospace; fill: #4a5160; }
.simpul .bulat { fill: #fff; stroke: #cbd0d9; stroke-width: 1.5; transition: stroke .3s, fill .3s, r .3s; }
.simpul .ikon { stroke: #646a78; stroke-width: 1.6; fill: none; transition: stroke .3s; }
.simpul .label { font-size: 13px; fill: #646a78; transition: fill .3s; paint-order: stroke; stroke: #f6f7f9; stroke-width: 5px; stroke-linejoin: round; }
.simpul.lalu .bulat { stroke: #1f62d6; }
.simpul.lalu .ikon { stroke: #1f62d6; }
.simpul.sorot .bulat { fill: #1f62d6; stroke: #1f62d6; r: 22; }
.simpul.sorot .ikon { stroke: #fff; }
.simpul.sorot .label, .simpul.lalu .label { fill: #10131a; font-weight: 700; }
.rute { animation: alir 1s linear infinite; }
@keyframes alir { to { stroke-dashoffset: -24; } }
.paket { transition: transform .8s cubic-bezier(.45,.05,.25,1); }
.fokus { margin-top: 10px; min-height: 96px; }
.isi { display: grid; grid-template-columns: 80px 1fr; gap: 18px; align-items: start; }
.isi p { margin: 0; }
.besar { font-weight: 800; font-size: 64px; line-height: .9; letter-spacing: -0.04em; color: #1f62d6; }
.besar.redup { color: #cbd0d9; }
.judul { font-weight: 800; font-size: 26px; line-height: 1.2; letter-spacing: -0.02em; color: #10131a; }
.ket { font-size: 17px; line-height: 1.45; color: #4a5160; margin-top: 6px !important; }
.ringkas > div { display: grid; grid-template-columns: 30px 1fr; padding: 4px 0; font-size: 15px; border-bottom: 1px solid #e1e4ea; }
.ringkas .n { font-family: 'JetBrains Mono', monospace; color: #1f62d6; }
.ganti-enter-active, .ganti-leave-active { transition: opacity .25s ease, transform .3s cubic-bezier(.2,.7,.2,1); }
.ganti-enter-from { opacity: 0; transform: translateY(10px); }
.ganti-leave-to { opacity: 0; transform: translateY(-6px); }
@media (prefers-reduced-motion: reduce) { .rute { animation: none; } .paket { transition: none; } }
</style>
