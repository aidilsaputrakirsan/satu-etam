<script setup>
// Sampul: garis batas kecamatan Balikpapan (data asli) tergambar perlahan, lalu 34 titik kelurahan
// menyala dan menarik garis ke satu simpul — "satu data". Ekspor/reduced-motion: keadaan akhir.
import { useNav } from '@slidev/client'
import { wilayah, bingkai } from '../utils/peta.js'

const { isPrintMode } = useNav()
const W = 520, H = 470
const vb = bingkai(wilayah.kota.bbox, { W, H, pad: 0.02 })
const s = vb.w / W
// Simpul pusat = Balikpapan Tengah, kira-kira pusat kota
const pusat = wilayah.kecamatan.find((k) => k.code === '647104')
const kel = wilayah.kelurahan
</script>

<template>
  <svg :width="W" :height="H" :viewBox="`${vb.x} ${vb.y} ${vb.w} ${vb.h}`" class="sampul-peta" :class="{ cetak: isPrintMode }" aria-hidden="true">
    <g>
      <path v-for="(k, i) in kel" :key="k.code" :d="k.d" fill="#ffffff" fill-opacity=".55" stroke="#cbd0d9" stroke-width="0.6"
            vector-effect="non-scaling-stroke" class="kel" :style="{ animationDelay: 0.6 + i * 0.03 + 's' }" />
    </g>
    <g>
      <path v-for="(k, i) in wilayah.kecamatan" :key="k.code" :d="k.d" fill="none" stroke="#10131a" stroke-width="1.3"
            vector-effect="non-scaling-stroke" pathLength="1" class="kec" :style="{ animationDelay: i * 0.18 + 's' }" />
    </g>
    <g>
      <line v-for="(k, i) in kel" :key="'g' + k.code" :x1="k.cx" :y1="k.cy" :x2="pusat.cx" :y2="pusat.cy"
            stroke="#0b7a6e" stroke-width="0.8" vector-effect="non-scaling-stroke" pathLength="1" class="garis" :style="{ animationDelay: 2.2 + i * 0.04 + 's' }" />
      <circle v-for="(k, i) in kel" :key="'t' + k.code" :cx="k.cx" :cy="k.cy" :r="4 * s" fill="#0b7a6e" class="titik" :style="{ animationDelay: 1.6 + i * 0.03 + 's' }" />
      <circle :cx="pusat.cx" :cy="pusat.cy" :r="22 * s" fill="none" stroke="#1f62d6" :stroke-width="1.5 * s" class="cincin" />
      <circle :cx="pusat.cx" :cy="pusat.cy" :r="9 * s" fill="#1f62d6" class="inti" />
    </g>
  </svg>
</template>

<style scoped>
.kec { stroke-dasharray: 1; stroke-dashoffset: 1; animation: gambar 1.8s cubic-bezier(.45,.05,.25,1) forwards; }
.kel { opacity: 0; animation: muncul .8s ease forwards; }
.titik { opacity: 0; animation: muncul .4s ease forwards; }
.garis { stroke-dasharray: 1; stroke-dashoffset: 1; opacity: .45; animation: gambar 1s ease forwards; }
.inti { opacity: 0; animation: muncul .5s 3.6s ease forwards; }
.cincin { opacity: 0; transform-box: fill-box; transform-origin: center; animation: denyut 2.4s 3.8s ease-out infinite; }
@keyframes gambar { to { stroke-dashoffset: 0; } }
@keyframes muncul { to { opacity: 1; } }
@keyframes denyut { 0% { opacity: .9; transform: scale(.5); } 100% { opacity: 0; transform: scale(1.6); } }
.cetak *, .cetak { animation: none !important; opacity: 1 !important; stroke-dashoffset: 0 !important; }
.cetak .garis { opacity: .45 !important; }
@media (prefers-reduced-motion: reduce) {
  .kec, .kel, .titik, .garis, .inti, .cincin { animation: none; opacity: 1; stroke-dashoffset: 0; }
}
</style>
