<script setup>
// Tanya Data: pertanyaan diketik → langkah nyata yang dijalankan sistem → jawaban + sumber.
// Per klik (frontmatter `clicks: 3`): 1 pertanyaan terketik · 2 langkah · 3 jawaban (batang). ANGKA = DATA CONTOH.
import { computed, onBeforeUnmount, ref, watch } from 'vue'
import { useSlideContext, useNav } from '@slidev/client'

const { $clicks } = useSlideContext()
const { isPrintMode } = useNav()
const k = computed(() => (isPrintMode.value ? 99 : $clicks.value))

const TANYA = 'Kelurahan mana yang cakupan penimbangan balitanya turun tiga bulan terakhir?'
const ketik = ref(isPrintMode.value ? TANYA : '')
let t
watch(k, (n, lama) => {
  clearInterval(t)
  if (n >= 1 && !(lama >= 1) && !isPrintMode.value) {
    ketik.value = ''
    let i = 0
    t = setInterval(() => { ketik.value = TANYA.slice(0, ++i); if (i >= TANYA.length) clearInterval(t) }, 28)
  } else if (n >= 1) ketik.value = TANYA
  else ketik.value = ''
}, { immediate: true })
onBeforeUnmount(() => clearInterval(t))

const langkah = [
  ['cocokkan', 'pertanyaan → analisis "tren posyandu" (kata kunci, bukan tebakan)'],
  ['cakupan', 'akun Wali Kota → 34 kelurahan, hanya angka per RT'],
  ['hitung', 'balita ditimbang ÷ balita terdata, per bulan, Sep–Nov'],
  ['urutkan', 'selisih Nov − Sep, terbesar dulu'],
]
const hasil = [
  ['Kelurahan A', 82, 64], ['Kelurahan B', 77, 66], ['Kelurahan C', 90, 81], ['Kelurahan D', 71, 65],
]
</script>

<template>
  <div class="tanya">
    <div class="kotak" :class="{ ada: k >= 1 }">
      <span class="label-kolom">tanya</span>
      <p class="q">{{ ketik }}<span v-if="k >= 1 && ketik.length < TANYA.length" class="kursor" /></p>
    </div>
    <div class="bawah">
      <div class="langkah">
        <p v-for="(l, i) in langkah" :key="l[0]" class="muncul" :class="{ ya: k >= 2 }" :style="{ transitionDelay: k === 2 ? i * 0.25 + 's' : '0s' }">
          <span class="mono aksen">✓ {{ l[0] }}</span><span>{{ l[1] }}</span>
        </p>
      </div>
      <div class="jawab muncul" :class="{ ya: k >= 3 }">
        <p class="label-kolom">jawaban · data contoh</p>
        <div v-for="([nama, a, b], i) in hasil" :key="nama" class="bar">
          <span class="n">{{ nama }}</span>
          <span class="rel">
            <i class="sebelum" :style="{ width: (k >= 3 ? a : 0) + '%' }" />
            <i class="sesudah" :style="{ width: (k >= 3 ? b : 0) + '%', transitionDelay: 0.2 + i * 0.1 + 's' }" />
          </span>
          <span class="mono merah">−{{ a - b }}</span>
        </div>
        <p class="sumber-kecil">abu = Sep, merah = Nov · sumber: laporan posyandu RT (Satu Etam), dihitung 3 Des</p>
      </div>
    </div>
  </div>
</template>

<style scoped>
.tanya { font-family: 'Plus Jakarta Sans', sans-serif; }
.kotak { border: 1px solid #cbd0d9; border-radius: 14px; padding: 14px 20px; background: #fff; display: flex; gap: 16px; align-items: baseline; transition: border-color .3s, box-shadow .3s; }
.kotak.ada { border-color: #0b7a6e; box-shadow: 0 0 0 4px rgba(11,122,110,.08); }
.q { margin: 0; font-size: 24px; font-weight: 700; letter-spacing: -0.01em; min-height: 36px; }
.kursor { display: inline-block; width: 2px; height: 24px; background: #0b7a6e; margin-left: 2px; vertical-align: -3px; animation: kedip .8s steps(2) infinite; }
@keyframes kedip { to { opacity: 0; } }
.bawah { display: grid; grid-template-columns: 1fr 1fr; gap: 40px; margin-top: 26px; }
.langkah p { display: grid; grid-template-columns: 120px 1fr; gap: 10px; margin: 0; padding: 10px 0; border-top: 1px solid #e1e4ea; font-size: 16px; color: #4a5160; line-height: 1.35; }
.mono { font-family: 'JetBrains Mono', monospace; font-size: 14px; }
.aksen { color: #0b7a6e; } .merah { color: #c0392b; }
.muncul { opacity: 0; transform: translateY(8px); transition: opacity .45s ease, transform .45s cubic-bezier(.2,.7,.2,1); }
.muncul.ya { opacity: 1; transform: none; }
.jawab p { margin: 0 0 10px; }
.bar { display: grid; grid-template-columns: 110px 1fr 40px; gap: 12px; align-items: center; padding: 7px 0; font-size: 15px; }
.rel { position: relative; height: 22px; }
.rel i { position: absolute; left: 0; top: 0; height: 10px; border-radius: 3px; transition: width .8s cubic-bezier(.2,.7,.2,1); }
.rel .sebelum { background: #cbd0d9; }
.rel .sesudah { top: 12px; background: #c0392b; }
.sumber-kecil { font-size: 12px !important; color: #7b8190; margin-top: 10px !important; }
</style>
