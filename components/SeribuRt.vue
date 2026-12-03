<script setup>
// 1.784 titik = 1.784 RT di Balikpapan, masing-masing di dalam batas kelurahannya (jumlah RT per kelurahan:
// data/jumlah-rt.json, Bappeda via Satu Data Balikpapan). Batas kecamatan/kelurahan = asli (data/wilayah.json).
// POSISI titik di dalam kelurahan = sebaran rata (ilustrasi), BUKAN lokasi RT sebenarnya.
// Lima titik teal = RT 44, 46, 47, 56, 64 Sepinggan Baru (pengguna Satu Etam).
// Per klik (frontmatter `clicks: 2`): 1 lima titik menyala + label · 2 gelombang dari Sepinggan Baru ke seluruh kota.
// Ekspor: keadaan akhir.
import { computed } from 'vue'
import { useSlideContext, useNav } from '@slidev/client'
import { wilayah, bingkai } from '../utils/peta.js'
import jumlah from '../data/jumlah-rt.json'

const { $clicks } = useSlideContext()
const { isPrintMode } = useNav()
const k = computed(() => (isPrintMode.value ? 99 : $clicks.value))

const W = 760, H = 450
const vb = bingkai(wilayah.kota.bbox, { W, H, pad: 0.02 })
const s = vb.w / W
const KODE_SB = '6471051008' // Sepinggan Baru

// Path "M x y L x y ... Z" → cincin poligon
function cincin(d) {
  return d.split('M').filter((t) => t.trim()).map((bag) => {
    const n = bag.replace(/[LZ]/g, ' ').trim().split(/\s+/).map(Number)
    const pts = []
    for (let i = 0; i + 1 < n.length; i += 2) pts.push([n[i], n[i + 1]])
    return pts
  })
}
function di(x, y, rings) { // even-odd
  let masuk = false
  for (const r of rings) {
    for (let i = 0, j = r.length - 1; i < r.length; j = i++) {
      const [xi, yi] = r[i], [xj, yj] = r[j]
      if (yi > y !== yj > y && x < ((xj - xi) * (y - yi)) / (yj - yi) + xi) masuk = !masuk
    }
  }
  return masuk
}
// n titik tersebar rata di dalam poligon: grid yang dirapatkan sampai cukup, lalu diambil merata
function sebar(kel, n) {
  const rings = cincin(kel.d)
  const [x0, y0, x1, y1] = kel.bbox
  let g = Math.sqrt(((x1 - x0) * (y1 - y0)) / n) * 0.9
  for (let iter = 0; iter < 40; iter++) {
    const hasil = []
    for (let y = y0 + g / 2; y < y1; y += g) for (let x = x0 + g / 2; x < x1; x += g) if (di(x, y, rings)) hasil.push([x, y])
    if (hasil.length >= n) return Array.from({ length: n }, (_, i) => hasil[Math.floor((i * hasil.length) / n)])
    g *= 0.88
  }
  return Array.from({ length: n }, () => [kel.cx, kel.cy])
}

const sb = wilayah.kelurahan.find((kl) => kl.code === KODE_SB)
const titik = []
for (const kel of wilayah.kelurahan) {
  const pts = sebar(kel, jumlah.kelurahan[kel.code] || 0)
  // di Sepinggan Baru: lima titik terdekat ke pusat kelurahan = pengguna
  const lima = kel.code === KODE_SB
    ? new Set(pts.map((p, i) => [i, Math.hypot(p[0] - kel.cx, p[1] - kel.cy)]).sort((a, b) => a[1] - b[1]).slice(0, 5).map((a) => a[0]))
    : new Set()
  pts.forEach(([x, y], i) => titik.push({ x, y, pakai: lima.has(i), d: Math.hypot(x - sb.cx, y - sb.cy) }))
}
const dMaks = Math.max(...titik.map((t) => t.d))
const layar = (x, y) => ({ left: ((x - vb.x) / s) + 'px', top: ((y - vb.y) / s) + 'px' })
</script>

<template>
  <div class="seribu">
    <div class="peta" :style="{ width: W + 'px', height: H + 'px' }">
      <svg :width="W" :height="H" :viewBox="`${vb.x} ${vb.y} ${vb.w} ${vb.h}`" aria-hidden="true">
        <path v-for="kl in wilayah.kelurahan" :key="kl.code" :d="kl.d" :fill="kl.code === KODE_SB && k >= 1 ? 'rgba(11,122,110,.12)' : '#fff'"
              stroke="#e1e4ea" stroke-width="0.8" vector-effect="non-scaling-stroke" style="transition: fill .5s" />
        <path v-for="kc in wilayah.kecamatan" :key="kc.code" :d="kc.d" fill="none" stroke="#cbd0d9" stroke-width="1.3" vector-effect="non-scaling-stroke" />
        <circle v-for="(t, i) in titik" :key="i" :cx="t.x" :cy="t.y" :r="(t.pakai && k >= 1 ? 5 : 1.9) * s"
                :class="['rt', { pakai: t.pakai && k >= 1, ombak: k >= 2 && !t.pakai }]"
                :style="{ transitionDelay: k >= 2 && !t.pakai && !isPrintMode ? (t.d / dMaks) * 1.8 + 's' : '0s' }" />
      </svg>
      <div class="penanda muncul" :class="{ ya: k >= 1 }" :style="layar(sb.cx, sb.cy)">
        <span class="garis" /><span class="teks">RT 44, 46, 47, 56, 64<br><b>Sepinggan Baru, sudah berjalan</b></span>
      </div>
    </div>
    <div class="samping">
      <div class="muncul" :class="{ ya: k >= 1 }">
        <p class="angka aksen">5</p>
        <p class="ket">RT di Kelurahan Sepinggan Baru sudah memakai Satu Etam: iuran, data warga, surat, posyandu.</p>
      </div>
      <div class="muncul" :class="{ ya: k >= 2 }">
        <p class="angka biru">1.784</p>
        <p class="ket">RT di 34 kelurahan Balikpapan. Polanya sama, tinggal diulang.</p>
      </div>
      <p class="catat">satu titik = satu RT · letak titik di dalam kelurahan = ilustrasi</p>
    </div>
  </div>
</template>

<style scoped>
.seribu { display: grid; grid-template-columns: 760px 1fr; gap: 40px; align-items: center; }
.peta { position: relative; }
svg { display: block; overflow: visible; }
.rt { fill: #cbd0d9; transition: fill .5s ease, r .4s ease; }
.rt.ombak { fill: rgba(11, 122, 110, .55); }
.rt.pakai { fill: #0b7a6e; stroke: #fff; stroke-width: 1.5; vector-effect: non-scaling-stroke; }
.penanda { position: absolute; display: flex; align-items: flex-start; pointer-events: none; transform: translate(14px, 22px); }
.penanda .garis { width: 46px; height: 1.5px; background: #0b7a6e; margin-top: 1px; transform: rotate(28deg); transform-origin: left; }
.penanda .teks { font-size: 15px; line-height: 1.3; color: #10131a; background: rgba(246,247,249,.94); padding: 4px 10px; border-left: 2px solid #0b7a6e; margin: 18px 0 0 -4px; white-space: nowrap; }
.samping > div { border-top: 1px solid #e1e4ea; padding: 14px 0 18px; }
.angka { font-weight: 800; font-size: 72px; line-height: 1; letter-spacing: -0.04em; margin: 0; }
.ket { font-size: 18px; color: #4a5160; line-height: 1.4; margin: 6px 0 0; }
.catat { font: 13px 'JetBrains Mono', monospace; color: #646a78; margin: 4px 0 0; border-top: 1px solid #e1e4ea; padding-top: 10px; }
.aksen { color: #0b7a6e; } .biru { color: #1f62d6; }
.muncul { opacity: 0; transform: translateY(8px); transition: opacity .5s ease, transform .5s cubic-bezier(.2,.7,.2,1); }
.muncul.ya { opacity: 1; transform: none; }
.penanda.muncul.ya { transform: translate(14px, 22px); }
@media (prefers-reduced-motion: reduce) { .rt { transition: none; } }
</style>
