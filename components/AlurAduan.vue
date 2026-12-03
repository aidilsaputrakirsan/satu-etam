<script setup>
// Satu aduan, satu jejak: dari foto warga sampai warga menilai. Pola gerbang seperti AlurVerifikasi (asli-atau-hoaks).
// Per klik (frontmatter `clicks: 6`): gerbang ke-n aktif + panel fokus. Batas waktu = usulan, bukan data.
import { computed } from 'vue'
import { useSlideContext, useNav } from '@slidev/client'

const { $clicks } = useSlideContext()
const { isPrintMode } = useNav()
const cetak = computed(() => isPrintMode.value)
const aktif = computed(() => (cetak.value ? 7 : Math.min($clicks.value, 6)))

const gerbang = [
  { no: '01', nama: 'Warga', jam: '0', tanya: 'Foto lubang jalan, titik peta terisi otomatis.', siapa: 'Lewat aplikasi atau WhatsApp. Aduan serupa di titik yang sama digabung.' },
  { no: '02', nama: 'RT', jam: '≤ 1 hari', tanya: 'Ketua RT memastikan aduannya nyata.', siapa: 'Satu ketukan: benar / sudah ditangani / bukan wilayah kami.' },
  { no: '03', nama: 'Kelurahan', jam: '≤ 1 hari', tanya: 'Lurah meneruskan ke dinas yang tepat.', siapa: 'Kategori menentukan tujuan, misalnya jalan rusak → Dinas PU, sampah → DLH.' },
  { no: '04', nama: 'Dinas', jam: 'sesuai jenis', tanya: 'Dinas menjadwalkan, lalu mengerjakan.', siapa: 'Batas waktu per jenis aduan terlihat oleh semua orang di jalur ini.' },
  { no: '05', nama: 'Selesai', jam: '', tanya: 'Foto sesudah, dari titik yang sama.', siapa: 'Aduan tidak bisa ditutup tanpa bukti di lokasi.' },
  { no: '06', nama: 'Nilai', jam: '', tanya: 'Warga menilai, dan nilainya masuk rapor dinas.', siapa: 'Wali kota melihat rata-rata waktu selesai per dinas dan per kelurahan.' },
]
const W = 1120, Y = 64, R = 22, x0 = 60, x1 = W - 60
const X = gerbang.map((_, i) => x0 + (i * (x1 - x0)) / (gerbang.length - 1))
const pj = x1 - x0
const majuPj = computed(() => (aktif.value <= 1 ? 0 : aktif.value > 6 ? pj : X[aktif.value - 1] - x0))
</script>

<template>
  <div :style="{ width: W + 'px' }">
    <svg :width="W" :height="Y + 40" :viewBox="`0 0 ${W} ${Y + 40}`" fill="none" aria-hidden="true">
      <line :x1="x0" :x2="x1" :y1="Y" :y2="Y" stroke="#e1e4ea" stroke-width="2" stroke-dasharray="3 7" />
      <line :x1="x0" :x2="x1" :y1="Y" :y2="Y" stroke="#0b7a6e" stroke-width="3" class="maju" :style="{ strokeDasharray: pj, strokeDashoffset: pj - majuPj }" />
      <g v-for="(g, i) in gerbang" :key="g.no">
        <circle :cx="X[i]" :cy="Y" :r="aktif === i + 1 ? R + 4 : R" :fill="aktif > i + 1 ? '#0b7a6e' : '#fff'"
                :stroke="aktif > i ? '#0b7a6e' : '#cbd0d9'" :stroke-width="aktif === i + 1 ? 3 : 2" class="titik" />
        <path v-if="aktif > i + 1" :d="`M${X[i] - 8} ${Y + 1} L${X[i] - 2} ${Y + 7} L${X[i] + 9} ${Y - 6}`" stroke="#fff" stroke-width="3.2" />
        <text v-else :x="X[i]" :y="Y + 5" text-anchor="middle" :fill="aktif === i + 1 ? '#0b7a6e' : '#646a78'" class="no">{{ g.no }}</text>
        <text :x="X[i]" :y="Y - 34" text-anchor="middle" :fill="aktif >= i + 1 ? '#10131a' : '#646a78'" class="nama">{{ g.nama }}</text>
        <text v-if="g.jam" :x="(X[i] + X[i + 1]) / 2" :y="Y + 26" text-anchor="middle" class="jam" :class="{ ya: aktif > i + 1 }">{{ g.jam }}</text>
      </g>
    </svg>

    <div v-if="!cetak" class="fokus">
      <Transition name="ganti" mode="out-in">
        <div v-if="aktif > 0" :key="aktif" class="isi">
          <p class="besar">{{ gerbang[aktif - 1].no }}</p>
          <div>
            <p class="label-kolom">{{ gerbang[aktif - 1].nama.toLowerCase() }}</p>
            <p class="pertanyaan">{{ gerbang[aktif - 1].tanya }}</p>
            <p class="contoh">{{ gerbang[aktif - 1].siapa }}</p>
          </div>
        </div>
      </Transition>
    </div>
    <div v-else class="ringkas">
      <div v-for="g in gerbang" :key="g.no"><span class="nok">{{ g.no }}</span><b>{{ g.nama }}</b><span>{{ g.tanya }}</span></div>
    </div>
  </div>
</template>

<style scoped>
svg { font-family: 'Plus Jakarta Sans', sans-serif; }
.maju { transition: stroke-dashoffset .7s cubic-bezier(.45,.05,.25,1); }
.titik { transition: r .3s ease, fill .3s ease, stroke .3s ease; }
.no { font: 800 14px 'JetBrains Mono', monospace; }
.nama { font-size: 17px; font-weight: 700; }
.jam { font: 12px 'JetBrains Mono', monospace; fill: #cbd0d9; transition: fill .4s; }
.jam.ya { fill: #0b7a6e; }
.fokus { margin-top: 14px; border-top: 1px solid #e1e4ea; padding-top: 26px; min-height: 210px; }
.isi { display: grid; grid-template-columns: 140px 1fr; gap: 24px; align-items: start; }
.isi p { margin: 0; }
.besar { font-weight: 800; font-size: 92px; line-height: .9; letter-spacing: -0.04em; color: #0b7a6e; }
.pertanyaan { font-weight: 800; font-size: 34px; line-height: 1.18; letter-spacing: -0.02em; color: #10131a; margin-top: 6px !important; }
.contoh { font-size: 19px; line-height: 1.45; color: #4a5160; margin-top: 14px !important; max-width: 860px; }
.ganti-enter-active, .ganti-leave-active { transition: opacity .25s ease, transform .3s cubic-bezier(.2,.7,.2,1); }
.ganti-enter-from { opacity: 0; transform: translateY(12px); }
.ganti-leave-to { opacity: 0; transform: translateY(-8px); }
.ringkas { margin-top: 8px; border-top: 1px solid #e1e4ea; }
.ringkas > div { display: grid; grid-template-columns: 44px 120px 1fr; gap: 14px; padding: 9px 0; border-bottom: 1px solid #e1e4ea; font-size: 17px; }
.nok { font-family: 'JetBrains Mono', monospace; color: #0b7a6e; font-size: 14px; }
.ringkas span:last-child { color: #4a5160; }
</style>
