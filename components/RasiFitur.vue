<script setup>
// Rasi fitur: inti "Rumah tangga RT" di tengah, sembilan klaster mengorbit. Tiap fitur = satu bintang kecil,
// warnanya = status (sudah jalan / data contoh / usulan). Per klik (frontmatter `clicks: 10`): klaster ke-n
// disorot + daftar fiturnya di panel kanan. Klaster juga bisa diklik/di-hover langsung. Ekspor: daftar semua.
import { computed, ref, watch } from 'vue'
import { useSlideContext, useNav } from '@slidev/client'
import { KLASTER, STATUS } from '../data/fitur.js'

const props = defineProps({ daftar: Boolean }) // daftar = tampilan lampiran (semua fitur tertulis)
const { $clicks } = useSlideContext()
const { isPrintMode } = useNav()
const pilihan = ref(null)
watch($clicks, () => (pilihan.value = null))
// Ekspor: rasi utuh + ringkasan jumlah per status (daftar lengkap ada di slide lampiran)
const aktif = computed(() => (isPrintMode.value ? 0 : pilihan.value ?? Math.min($clicks.value, KLASTER.length)) - 1) // -1 = belum

const W = 680, H = 450, CX = 330, CY = 226, RX = 262, RY = 158
const inti = KLASTER[0]
const orbit = KLASTER.slice(1).map((kl, i, arr) => {
  const sudut = -Math.PI / 2 + (i / arr.length) * Math.PI * 2
  return { ...kl, i: i + 1, x: CX + Math.cos(sudut) * RX, y: CY + Math.sin(sudut) * RY, sudut }
})
const semua = [{ ...inti, i: 0, x: CX, y: CY, sudut: 0 }, ...orbit]
function bintang(kl) {
  const n = kl.fitur.length, r0 = kl.inti ? 46 : 30
  return kl.fitur.map(([nama, st], j) => {
    const a = (j / n) * Math.PI * 2 + kl.i
    return { nama, st, x: kl.x + Math.cos(a) * r0, y: kl.y + Math.sin(a) * r0 }
  })
}
const total = KLASTER.reduce((a, k) => a + k.fitur.length, 0)
const hitung = (st) => KLASTER.reduce((a, k) => a + k.fitur.filter((f) => f[1] === st).length, 0)
</script>

<template>
  <div class="rasi" v-if="!props.daftar">
    <svg :width="W" :height="H" :viewBox="`0 0 ${W} ${H}`" fill="none" style="overflow:visible">
      <ellipse :cx="CX" :cy="CY" :rx="RX" :ry="RY" stroke="#e1e4ea" stroke-dasharray="3 7" />
      <line v-for="kl in orbit" :key="'l' + kl.kode" :x1="CX" :y1="CY" :x2="kl.x" :y2="kl.y"
            :stroke="aktif === kl.i ? '#0b7a6e' : '#e1e4ea'" :stroke-width="aktif === kl.i ? 2 : 1" class="trans" />
      <g v-for="kl in semua" :key="kl.kode" class="klaster" :class="{ redup: aktif >= 0 && aktif !== kl.i }"
         @mouseenter="pilihan = kl.i + 1" @click="pilihan = kl.i + 1">
        <circle :cx="kl.x" :cy="kl.y" :r="kl.inti ? 62 : 44" fill="#fff" :stroke="aktif === kl.i ? '#0b7a6e' : '#e1e4ea'" :stroke-width="aktif === kl.i ? 2.5 : 1" class="trans" />
        <circle v-for="b in bintang(kl)" :key="b.nama" :cx="b.x" :cy="b.y" :r="aktif === kl.i ? 5 : 3.6" :fill="STATUS[b.st].warna" class="trans" />
        <text :x="kl.x" :y="kl.inti ? kl.y + 5 : kl.y + (kl.y > CY + 10 ? 62 : kl.y < CY - 10 ? -52 : 62)" text-anchor="middle"
              :class="['nama', { tebal: kl.inti || aktif === kl.i }]">{{ kl.nama }}</text>
      </g>
    </svg>
    <div class="panel">
      <Transition name="ganti" mode="out-in">
        <div v-if="aktif >= 0" :key="aktif">
          <p class="label-kolom">klaster {{ String(aktif + 1).padStart(2, '0') }} / {{ KLASTER.length }}</p>
          <p class="judul">{{ KLASTER[aktif].nama }}</p>
          <div class="daftar">
            <p v-for="[nama, st] in KLASTER[aktif].fitur" :key="nama"><i :style="{ background: STATUS[st].warna }" />{{ nama }}</p>
          </div>
        </div>
        <div v-else key="awal">
          <p class="judul"><span class="besar">{{ total }}</span> fitur dalam 10 klaster</p>
          <div class="daftar">
            <p v-for="(v, kunci) in STATUS" :key="kunci"><i :style="{ background: v.warna }" /><b>{{ hitung(kunci) }}</b>&nbsp;{{ v.label }}</p>
          </div>
          <p class="ket">Semua berangkat dari inti yang sama: data rumah dan warga yang dirawat ketua RT.</p>
        </div>
      </Transition>
    </div>
  </div>
  <div v-else class="ringkas">
    <p class="legenda-r"><span v-for="(v, kunci) in STATUS" :key="kunci"><i :style="{ background: v.warna }" />{{ v.label }} ({{ hitung(kunci) }})</span></p>
    <div v-for="kl in KLASTER" :key="kl.kode">
      <b>{{ kl.nama }}</b>
      <span><template v-for="([nama, st], j) in kl.fitur" :key="nama"><i :style="{ background: STATUS[st].warna }" />{{ nama }}<template v-if="j < kl.fitur.length - 1">&ensp;</template></template></span>
    </div>
  </div>
</template>

<style scoped>
.rasi { display: grid; grid-template-columns: 680px 1fr; gap: 28px; align-items: center; font-family: 'Plus Jakarta Sans', sans-serif; }
.klaster { cursor: pointer; transition: opacity .35s ease; }
.klaster.redup { opacity: .35; }
.trans { transition: r .3s ease, stroke .3s ease, stroke-width .3s ease; }
.nama { font-size: 14px; font-weight: 600; fill: #4a5160; }
.nama.tebal { font-weight: 800; fill: #10131a; font-size: 15px; }
.panel { min-height: 330px; border-left: 1px solid #e1e4ea; padding-left: 26px; }
.panel p { margin: 0; }
.judul { font-weight: 800; font-size: 28px; letter-spacing: -0.02em; line-height: 1.15; margin: 4px 0 12px !important; }
.besar { font-size: 56px; color: #0b7a6e; letter-spacing: -0.04em; }
.daftar p { font-size: 16.5px; line-height: 1.35; padding: 6px 0; border-bottom: 1px solid #eef0f3; display: flex; align-items: baseline; }
.daftar i { flex: none; width: 9px; height: 9px; border-radius: 50%; margin-right: 10px; transform: translateY(-1px); }
.ket { font-size: 16px; color: #4a5160; margin-top: 14px !important; line-height: 1.45; }
.ringkas { font-family: 'Plus Jakarta Sans', sans-serif; }
.ringkas > div { display: grid; grid-template-columns: 190px 1fr; gap: 14px; padding: 4px 0; border-bottom: 1px solid #e1e4ea; font-size: 13px; line-height: 1.38; }
.ringkas span { color: #4a5160; }
.ringkas i { display: inline-block; width: 8px; height: 8px; border-radius: 50%; margin-right: 6px; transform: translateY(-1px); }
.legenda-r { display: flex; gap: 22px; font-size: 14px; color: #4a5160; margin: 0 0 8px; }
.ganti-enter-active, .ganti-leave-active { transition: opacity .2s ease, transform .25s cubic-bezier(.2,.7,.2,1); }
.ganti-enter-from { opacity: 0; transform: translateY(10px); }
.ganti-leave-to { opacity: 0; transform: translateY(-6px); }
</style>
