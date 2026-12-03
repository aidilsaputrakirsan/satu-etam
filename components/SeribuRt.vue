<script setup>
// 1.784 titik = 1.784 RT di Balikpapan (Bappeda via Satu Data Balikpapan). Lima titik = RT 44, 46, 47, 56, 64
// Sepinggan Baru yang sudah memakai Satu Etam. Per klik (frontmatter `clicks: 2`): 1 lima titik menyala + label · 2 gelombang.
// Digambar di canvas supaya ringan. Ekspor: semua titik menyala.
import { computed, onBeforeUnmount, onMounted, ref, watch } from 'vue'
import { useSlideContext, useNav } from '@slidev/client'

const { $clicks } = useSlideContext()
const { isPrintMode } = useNav()
const k = computed(() => (isPrintMode.value ? 99 : $clicks.value))

const JUMLAH = 1784, KOLOM = 72
const W = 760, JARAK = W / KOLOM, BARIS = Math.ceil(JUMLAH / KOLOM), H = BARIS * JARAK
const SATU = 12 * KOLOM + 30 // pusat kelompok lima RT pengguna
const LIMA = [SATU - KOLOM, SATU - 1, SATU, SATU + 1, SATU + KOLOM] // RT 44, 46, 47, 56, 64
const kanvas = ref(null)
let ctx, raf, mulai = 0

function gambar(waktu) {
  ctx.clearRect(0, 0, W, H)
  const sx = (SATU % KOLOM) * JARAK + JARAK / 2, sy = Math.floor(SATU / KOLOM) * JARAK + JARAK / 2
  const jangkau = k.value >= 2 ? (isPrintMode.value ? 9999 : (waktu - mulai) * 0.32) : -1
  for (let i = 0; i < JUMLAH; i++) {
    const x = (i % KOLOM) * JARAK + JARAK / 2, y = Math.floor(i / KOLOM) * JARAK + JARAK / 2
    const d = Math.hypot(x - sx, y - sy)
    let warna = '#cbd0d9', r = 2.1
    if (LIMA.includes(i) && k.value >= 1) { warna = '#0b7a6e'; r = 3.6 }
    else if (d < jangkau) { const segar = jangkau - d < 30; warna = segar ? '#1f62d6' : 'rgba(11,122,110,.55)'; r = segar ? 2.8 : 2.2 }
    ctx.fillStyle = warna
    ctx.beginPath(); ctx.arc(x, y, r, 0, Math.PI * 2); ctx.fill()
  }
}
function putar(t) {
  gambar(t)
  if (k.value >= 2 && (t - mulai) * 0.32 < W * 1.3) raf = requestAnimationFrame(putar)
}
watch(k, (n, lama) => {
  cancelAnimationFrame(raf)
  if (n >= 2 && !(lama >= 2)) { mulai = performance.now(); raf = requestAnimationFrame(putar) }
  else gambar(performance.now() + 1e6)
})
onMounted(() => {
  const c = kanvas.value, dpr = Math.min(window.devicePixelRatio || 1, 2) * 1.5
  c.width = W * dpr; c.height = H * dpr
  ctx = c.getContext('2d'); ctx.scale(dpr, dpr)
  mulai = -1e6; gambar(0)
})
onBeforeUnmount(() => cancelAnimationFrame(raf))
const posSatu = { x: (SATU % KOLOM) * JARAK + JARAK / 2, y: Math.floor(SATU / KOLOM) * JARAK + JARAK / 2 }
</script>

<template>
  <div class="seribu">
    <div class="kanvas-wrap" :style="{ width: W + 'px', height: H + 'px' }">
      <canvas ref="kanvas" :style="{ width: W + 'px', height: H + 'px' }" aria-hidden="true" />
      <div class="penanda muncul" :class="{ ya: k >= 1 }" :style="{ left: posSatu.x + 'px', top: posSatu.y + 'px' }">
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
    </div>
  </div>
</template>

<style scoped>
.seribu { display: grid; grid-template-columns: 760px 1fr; gap: 48px; align-items: center; }
.kanvas-wrap { position: relative; }
canvas { display: block; }
.penanda { position: absolute; display: flex; align-items: flex-start; pointer-events: none; }
.penanda .garis { width: 60px; height: 1px; background: #0b7a6e; margin-top: 0; transform: translateY(-1px); }
.penanda .teks { font-size: 14px; line-height: 1.3; color: #10131a; background: rgba(246,247,249,.94); padding: 4px 8px; border-left: 2px solid #0b7a6e; margin-top: -14px; }
.samping > div { border-top: 1px solid #e1e4ea; padding: 14px 0 18px; }
.angka { font-weight: 800; font-size: 72px; line-height: 1; letter-spacing: -0.04em; margin: 0; }
.ket { font-size: 18px; color: #4a5160; line-height: 1.4; margin: 6px 0 0; }
.aksen { color: #0b7a6e; } .biru { color: #1f62d6; }
.muncul { opacity: 0; transform: translateY(8px); transition: opacity .5s ease, transform .5s cubic-bezier(.2,.7,.2,1); }
.muncul.ya { opacity: 1; transform: none; }
</style>
