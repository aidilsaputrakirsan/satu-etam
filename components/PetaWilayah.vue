<script setup>
// Peta wilayah bertingkat: Kota → Kecamatan → Kelurahan → RT → Rumah, dengan animasi "terbang" ke titik.
// Batas kecamatan & kelurahan = data asli (Satu Data Balikpapan). RT contoh, gang, dan rumah = DIBANGKITKAN.
// Per klik (frontmatter `clicks: 4`): 1 Balikpapan Selatan · 2 Sepinggan Baru · 3 RT contoh · 4 rumah A/27.
// Presenter juga bisa memilih langsung lewat pilihan di atas peta atau mengklik wilayah di peta.
// Tombol Satelit memuat ubin Esri World Imagery (butuh internet). Ekspor: keadaan akhir, tanpa animasi.
import { computed, onBeforeUnmount, onMounted, ref, shallowRef, watch } from 'vue'
import { useSlideContext, useNav, useIsSlideActive } from '@slidev/client'
import { wilayah, ubinUntuk, terbang, bingkai } from '../utils/peta.js'

const { $clicks } = useSlideContext()
const { isPrintMode } = useNav()
const aktifSlide = useIsSlideActive()

const W = 1120, H = 404, PANEL = 330
const diam = typeof window !== 'undefined' && window.matchMedia('(prefers-reduced-motion: reduce)').matches

const KEC = wilayah.kecamatan
const KEL = wilayah.kelurahan
const RT = wilayah.rt
const RUMAH_SOROT = 'A/27'

// ---------- keadaan pilihan ----------
const kec = ref(null), kel = ref(null), rt = ref(false), rumah = ref(null)
const lapisan = ref('huni')
const satelit = ref(false)

const tingkat = computed(() => (rumah.value ? 'rumah' : rt.value ? 'rt' : kel.value ? 'kel' : kec.value ? 'kec' : 'kota'))
const kecTerpilih = computed(() => KEC.find((k) => k.code === kec.value))
const kelTerpilih = computed(() => KEL.find((k) => k.code === kel.value))
const kelDiKec = computed(() => KEL.filter((k) => k.induk === kec.value))
const rumahTerpilih = computed(() => RT.rumah.find((r) => r.no === rumah.value))
const adaRt = computed(() => kel.value === RT.kelurahan)

function pilihKec(code) { kec.value = code || null; kel.value = null; rt.value = false; rumah.value = null }
function pilihKel(code) {
  if (code) kec.value = KEL.find((k) => k.code === code).induk
  kel.value = code || null; rt.value = false; rumah.value = null
}
function pilihRt(on) {
  if (on) { kec.value = '647105'; kel.value = RT.kelurahan }
  rt.value = !!on; rumah.value = null
}
function pilihRumah(no) { if (no) pilihRt(true); rumah.value = no || null }

function dariKlik(n) {
  if (n <= 0) pilihKec(null)
  else if (n === 1) pilihKec('647105')
  else if (n === 2) pilihKel(RT.kelurahan)
  else if (n === 3) pilihRt(true)
  else pilihRumah(RUMAH_SOROT)
}
const cetak = computed(() => isPrintMode.value)
watch(() => (cetak.value ? 4 : $clicks.value), dariKlik, { immediate: true })

// ---------- kamera ----------
const rtBbox = (() => {
  const xs = RT.titik.map((t) => t.x), ys = RT.titik.map((t) => t.y)
  return [Math.min(...xs), Math.min(...ys), Math.max(...xs), Math.max(...ys)]
})()
const target = computed(() => {
  const opsi = { W, H, areaKiri: W - PANEL - 20 }
  if (tingkat.value === 'rumah') {
    const r = rumahTerpilih.value
    return bingkai([r.x - 48, r.y - 30, r.x + 48, r.y + 30], { ...opsi, pad: 0 })
  }
  if (tingkat.value === 'rt') return bingkai(rtBbox, { ...opsi, pad: 0.22 })
  if (tingkat.value === 'kel') return bingkai(kelTerpilih.value.bbox, { ...opsi, pad: 0.08 })
  if (tingkat.value === 'kec') return bingkai(kecTerpilih.value.bbox, { ...opsi, pad: 0.06 })
  return bingkai(wilayah.kota.bbox, { ...opsi, pad: 0.07 })
})
const vb = shallowRef(target.value)
let hentikan = null
watch(target, (ke) => {
  hentikan?.()
  if (cetak.value || diam || !aktifSlide.value) { vb.value = ke; return }
  const durasi = tingkat.value === 'rumah' ? 1500 : 1700
  hentikan = terbang(vb.value, ke, durasi, (v) => (vb.value = v), () => (hentikan = null))
})
watch(aktifSlide, (a) => { if (!a) { hentikan?.(); vb.value = target.value } })
onBeforeUnmount(() => hentikan?.())

const s = computed(() => vb.value.w / W) // satuan per piksel layar
const viewBox = computed(() => `${vb.value.x} ${vb.value.y} ${vb.value.w} ${vb.value.h}`)
const zoomRt = computed(() => s.value < 0.5) // cukup dekat untuk menggambar rumah

// ---------- satelit ----------
const ubinDasar = ubinUntuk(bingkai(wilayah.kota.bbox, { W, H, pad: 0.1 }), W, 12, 12)
const ubinDetail = computed(() => (satelit.value ? ubinUntuk(target.value, W, 11, 18) : []))
const ubin = computed(() => (satelit.value ? [...ubinDasar, ...ubinDetail.value] : []))

// ---------- gaya rumah per lapisan ----------
const SUDUT = -14
function warnaRumah(r) {
  if (lapisan.value === 'huni') return r.kosong ? '#cbd0d9' : '#10131a'
  if (lapisan.value === 'desil') {
    if (r.kosong) return '#e1e4ea'
    if (r.desil <= 2) return '#c0392b'
    if (r.desil <= 4) return '#a86b00'
    if (r.desil <= 7) return '#7b8190'
    return '#0b7a6e'
  }
  if (r.kosong) return '#e1e4ea'
  if (r.balita) return '#1f62d6'
  if (r.lansia) return '#0b7a6e'
  if (r.bansos) return '#a86b00'
  return '#cbd0d9'
}
const LEGENDA = {
  huni: [['#10131a', 'berpenghuni'], ['#cbd0d9', 'kosong']],
  desil: [['#c0392b', 'desil 1–2'], ['#a86b00', '3–4'], ['#7b8190', '5–7'], ['#0b7a6e', '8–10']],
  sasaran: [['#1f62d6', 'ada balita'], ['#0b7a6e', 'ada lansia'], ['#a86b00', 'penerima bansos']],
}
const ringkasRt = computed(() => {
  const isi = RT.rumah.filter((r) => !r.kosong)
  return {
    rumah: RT.rumah.length, huni: isi.length, jiwa: isi.reduce((a, r) => a + r.jiwa, 0),
    balita: isi.filter((r) => r.balita).length, lansia: isi.filter((r) => r.lansia).length,
    desilRendahTanpaBansos: isi.filter((r) => r.desil <= 2 && !r.bansos).length,
    bansosDesilTinggi: isi.filter((r) => r.desil >= 8 && r.bansos).length,
  }
})

const angka = (n) => n.toLocaleString('id-ID')
const koordinat = (r) => `${r.lat.toFixed(5).replace('.', ',')}; ${r.lon.toFixed(5).replace('.', ',')}`
function lepasFokus(e) { e.target.blur() }

// Label kecamatan agak dipendekkan ("Balikpapan Selatan" → "Selatan") di level kota
const pendek = (n) => n.replace('Balikpapan ', '')

onMounted(() => { vb.value = target.value })
</script>

<template>
  <div class="peta-wrap" :style="{ width: W + 'px' }">
    <!-- Filter berjenjang -->
    <div class="filter" @keydown.stop>
      <label>
        <span class="label-kolom">kecamatan</span>
        <select :value="kec || ''" @change="pilihKec($event.target.value); lepasFokus($event)">
          <option value="">semua (kota)</option>
          <option v-for="k in KEC" :key="k.code" :value="k.code">{{ k.nama }}</option>
        </select>
      </label>
      <span class="panah">›</span>
      <label :class="{ mati: !kec }">
        <span class="label-kolom">kelurahan</span>
        <select :value="kel || ''" :disabled="!kec" @change="pilihKel($event.target.value); lepasFokus($event)">
          <option value="">—</option>
          <option v-for="k in kelDiKec" :key="k.code" :value="k.code">{{ k.nama }}</option>
        </select>
      </label>
      <span class="panah">›</span>
      <label :class="{ mati: !adaRt }">
        <span class="label-kolom">rt</span>
        <select :value="rt ? 'ya' : ''" :disabled="!adaRt" @change="pilihRt($event.target.value === 'ya'); lepasFokus($event)">
          <option value="">—</option>
          <option value="ya">RT contoh</option>
        </select>
      </label>
      <span class="panah">›</span>
      <label :class="{ mati: !rt }">
        <span class="label-kolom">nomor rumah</span>
        <select :value="rumah || ''" :disabled="!rt" @change="pilihRumah($event.target.value); lepasFokus($event)">
          <option value="">—</option>
          <option v-for="r in RT.rumah" :key="r.no" :value="r.no">{{ r.no }} · {{ r.gang }}</option>
        </select>
      </label>
      <button class="tombol" :class="{ nyala: satelit }" @click="satelit = !satelit; lepasFokus($event)">
        {{ satelit ? '● satelit' : '○ satelit' }}
      </button>
    </div>

    <div class="peta" :style="{ height: H + 'px' }">
      <svg :width="W" :height="H" :viewBox="viewBox" class="svg" :class="{ sat: satelit }">
        <rect :x="vb.x" :y="vb.y" :width="vb.w" :height="vb.h" :fill="satelit ? '#1b2230' : '#e9edf2'" />
        <!-- Citra satelit -->
        <g v-if="satelit">
          <image v-for="u in ubin" :key="u.kunci" :href="u.url" :x="u.x" :y="u.y" :width="u.ukuran + 0.5" :height="u.ukuran + 0.5"
                 preserveAspectRatio="none" :opacity="tingkat === 'rt' || tingkat === 'rumah' ? 0.55 : 0.9" />
        </g>

        <!-- Kelurahan -->
        <g>
          <path v-for="k in KEL" :key="k.code" :d="k.d" vector-effect="non-scaling-stroke"
                :fill="satelit ? 'transparent' : k.code === kel ? '#e4f2ef' : k.induk === kec ? '#ffffff' : kec ? '#f3f5f8' : '#ffffff'"
                :stroke="satelit ? 'rgba(255,255,255,.55)' : '#cbd0d9'" stroke-width="0.8"
                class="wil" :class="{ bisa: tingkat === 'kec' && k.induk === kec || tingkat === 'kel' && k.induk === kec }"
                @click="(tingkat === 'kec' || tingkat === 'kel') && k.induk === kec && pilihKel(k.code)" />
        </g>
        <!-- Kecamatan -->
        <g>
          <path v-for="k in KEC" :key="k.code" :d="k.d" vector-effect="non-scaling-stroke" fill="transparent"
                :stroke="satelit ? '#ffffff' : '#10131a'" :stroke-width="k.code === kec ? 2.4 : 1.2" :stroke-opacity="kec && k.code !== kec ? 0.35 : 0.9"
                class="wil" :class="{ bisa: tingkat === 'kota' }" :style="{ pointerEvents: tingkat === 'kota' ? 'auto' : 'none' }"
                @click="pilihKec(k.code)" />
        </g>
        <!-- Kelurahan terpilih -->
        <path v-if="kelTerpilih" :d="kelTerpilih.d" vector-effect="non-scaling-stroke" fill="none" stroke="#0b7a6e" stroke-width="2.6" style="pointer-events:none" />

        <!-- RT: tetangga, batas, gang, rumah -->
        <g v-if="adaRt">
          <g v-for="t in RT.tetangga" :key="t.nomor">
            <path :d="t.d" fill="none" :stroke="satelit ? '#fff' : '#7b8190'" stroke-dasharray="4 5" vector-effect="non-scaling-stroke" stroke-width="1" />
            <text v-if="zoomRt" :x="t.cx" :y="t.cy" text-anchor="middle" :font-size="12 * s" :fill="satelit ? '#fff' : '#7b8190'" class="mono">RT {{ t.nomor }}</text>
          </g>
          <path :d="RT.d" :fill="rt ? 'rgba(11,122,110,.10)' : 'rgba(11,122,110,.18)'" stroke="#0b7a6e" vector-effect="non-scaling-stroke" :stroke-width="tingkat === 'kel' ? 2 : 2.6"
                class="wil" :class="{ bisa: tingkat === 'kel' }" @click="tingkat === 'kel' && pilihRt(true)" />
          <clipPath id="klip-rt"><path :d="RT.d" /></clipPath>
          <g v-if="zoomRt" style="pointer-events:none" clip-path="url(#klip-rt)">
            <path v-for="g in RT.gang" :key="g.nama" :d="g.d" :stroke="satelit ? 'rgba(255,255,255,.75)' : '#ffffff'" :stroke-width="g.utama ? 4.2 : 2.6" stroke-linecap="round" />
          </g>
          <g v-if="zoomRt">
            <rect v-for="r in RT.rumah" :key="r.no" :x="r.x - r.w / 2" :y="r.y - r.h / 2" :width="r.w" :height="r.h" rx="0.3"
                  :transform="`rotate(${SUDUT} ${r.x} ${r.y})`" :fill="warnaRumah(r)"
                  :stroke="r.no === rumah ? '#1f62d6' : 'rgba(255,255,255,.9)'" :stroke-width="r.no === rumah ? 2.5 : 0.6" vector-effect="non-scaling-stroke"
                  class="rumah" @click="pilihRumah(r.no)" />
          </g>
          <!-- titik batas RT -->
          <g v-if="tingkat === 'rt'" style="pointer-events:none">
            <g v-for="(t, i) in RT.titik" :key="i">
              <circle :cx="t.x" :cy="t.y" :r="4.5 * s" fill="#fff" stroke="#0b7a6e" :stroke-width="2 * s" />
              <text :x="t.x" :y="t.y - 9 * s" text-anchor="middle" :font-size="11 * s" fill="#0b7a6e" class="mono" font-weight="700">{{ i + 1 }}</text>
            </g>
          </g>
        </g>

        <!-- Pin rumah terpilih -->
        <g v-if="rumahTerpilih" :transform="`translate(${rumahTerpilih.x} ${rumahTerpilih.y}) scale(${s})`" style="pointer-events:none">
          <circle r="16" fill="none" stroke="#1f62d6" stroke-width="2" class="denyut" />
          <path d="M0 -6 C -8 -16, -12 -26, 0 -34 C 12 -26, 8 -16, 0 -6 Z" fill="#1f62d6" stroke="#fff" stroke-width="2" transform="translate(0 0)" />
          <circle cy="-24" r="3.6" fill="#fff" />
        </g>

        <!-- Label wilayah -->
        <g style="pointer-events:none" class="label">
          <template v-if="tingkat === 'kota'">
            <text v-for="k in KEC" :key="k.code" :x="k.cx" :y="k.cy" text-anchor="middle" :font-size="15 * s" font-weight="700" :fill="satelit ? '#fff' : '#10131a'">{{ pendek(k.nama) }}</text>
          </template>
          <template v-else-if="tingkat === 'kec'">
            <text v-for="k in kelDiKec" :key="k.code" :x="k.cx" :y="k.cy" text-anchor="middle" :font-size="13 * s" font-weight="600" :fill="satelit ? '#fff' : '#4a5160'">{{ k.nama }}</text>
          </template>
          <template v-else-if="tingkat === 'kel' && adaRt">
            <circle :cx="RT.cx" :cy="RT.cy" :r="26 * s" fill="none" stroke="#0b7a6e" :stroke-width="2 * s" class="denyut-rt" />
            <text :x="RT.cx" :y="RT.cy - 36 * s" text-anchor="middle" :font-size="14 * s" font-weight="800" fill="#0b7a6e">RT contoh</text>
          </template>
        </g>
      </svg>

      <!-- Panel kanan -->
      <div class="panel" :style="{ width: PANEL + 'px' }">
        <Transition name="ganti" mode="out-in">
          <div v-if="tingkat === 'rumah'" :key="'r' + rumah" class="isi">
            <div class="foto"><img :src="'/rumah/' + rumahTerpilih.foto" alt="Contoh foto tampak depan rumah"></div>
            <p class="label-kolom">rumah {{ rumahTerpilih.no }} · {{ rumahTerpilih.gang }}</p>
            <p class="judul">{{ rumahTerpilih.kosong ? 'Rumah kosong' : `${rumahTerpilih.jiwa} jiwa · desil ${rumahTerpilih.desil}` }}</p>
            <p class="ket mono">{{ koordinat(rumahTerpilih) }}</p>
            <p class="ket" v-if="!rumahTerpilih.kosong">
              {{ [rumahTerpilih.balita && 'ada balita', rumahTerpilih.lansia && 'ada lansia', rumahTerpilih.bansos ? 'penerima bansos' : 'bukan penerima bansos'].filter(Boolean).join(' · ') }}
            </p>
            <p class="catatan">Titik, data, dan foto = contoh. Foto Wikimedia Commons (CC BY-SA), bukan rumah ini.</p>
          </div>
          <div v-else-if="tingkat === 'rt'" key="rt" class="isi">
            <p class="label-kolom">rt contoh · kel. sepinggan baru</p>
            <p class="besar">{{ angka(Math.round(RT.luas_m2 / 100) / 100) }} <span>ha</span></p>
            <p class="ket">keliling {{ angka(RT.keliling_m) }} m · {{ RT.titik.length }} titik batas · {{ ringkasRt.rumah }} rumah</p>
            <div class="koor mono">
              <div v-for="(t, i) in RT.titik.slice(0, 3)" :key="i"><b>{{ i + 1 }}</b> {{ koordinat(t) }}</div>
              <div class="samar">… {{ RT.titik.length - 3 }} titik lagi</div>
            </div>
            <div class="lapisan" @keydown.stop>
              <button v-for="l in ['huni', 'desil', 'sasaran']" :key="l" :class="{ nyala: lapisan === l }" @click="lapisan = l; lepasFokus($event)">{{ l }}</button>
            </div>
            <div class="legenda">
              <span v-for="[w, t] in LEGENDA[lapisan]" :key="t"><i :style="{ background: w }" />{{ t }}</span>
            </div>
            <p class="ket" v-if="lapisan === 'desil'"><b class="merah">{{ ringkasRt.desilRendahTanpaBansos }}</b> rumah desil 1–2 belum menerima bansos · <b class="kuning">{{ ringkasRt.bansosDesilTinggi }}</b> penerima di desil 8–10</p>
            <p class="ket" v-else-if="lapisan === 'sasaran'"><b>{{ ringkasRt.balita }}</b> rumah dengan balita · <b>{{ ringkasRt.lansia }}</b> dengan lansia</p>
            <p class="ket" v-else><b>{{ ringkasRt.huni }}</b> berpenghuni · {{ angka(ringkasRt.jiwa) }} jiwa</p>
          </div>
          <div v-else-if="tingkat === 'kel'" key="kel" class="isi">
            <p class="label-kolom">kelurahan · {{ kelTerpilih.code }}</p>
            <p class="judul besar-kecil">{{ kelTerpilih.nama }}</p>
            <p class="ket">Kec. {{ kecTerpilih.nama }}</p>
            <p class="ket" v-if="adaRt">Satu RT contoh sudah dipetakan. Klik batas hijau, atau pilih RT di atas.</p>
            <p class="ket" v-else>Batas RT di kelurahan ini belum dipetakan. Ketua RT menelusuri batasnya dengan ponsel, lalu kelurahan mengesahkan.</p>
          </div>
          <div v-else-if="tingkat === 'kec'" key="kec" class="isi">
            <p class="label-kolom">kecamatan · {{ kecTerpilih.code }}</p>
            <p class="judul besar-kecil">{{ kecTerpilih.nama }}</p>
            <p class="ket">{{ kelDiKec.length }} kelurahan. Klik salah satu di peta.</p>
          </div>
          <div v-else key="kota" class="isi">
            <p class="label-kolom">kota · 6471</p>
            <p class="judul besar-kecil">Balikpapan</p>
            <p class="ket">6 kecamatan · 34 kelurahan · 1.784 RT</p>
            <p class="ket">Pilih kecamatan di atas, atau klik wilayahnya di peta.</p>
          </div>
        </Transition>
      </div>

      <p class="atribusi">Batas kecamatan/kelurahan: Satu Data Balikpapan · RT, gang, rumah: contoh dibangkitkan<span v-if="satelit"> · Citra: Esri, Maxar, Earthstar Geographics</span></p>
    </div>
  </div>
</template>

<style scoped>
.peta-wrap { font-family: 'Plus Jakarta Sans', sans-serif; }
.filter { display: flex; align-items: flex-end; gap: 12px; margin-bottom: 12px; }
.filter label { display: flex; flex-direction: column; gap: 3px; transition: opacity .3s; }
.filter label.mati { opacity: .4; }
.filter select {
  font: 600 15px 'Plus Jakarta Sans', sans-serif; color: #10131a; background: #fff; border: 1px solid #cbd0d9;
  border-radius: 8px; padding: 6px 28px 6px 10px; min-width: 150px; appearance: none; cursor: pointer;
  background-image: linear-gradient(45deg, transparent 50%, #4a5160 50%), linear-gradient(135deg, #4a5160 50%, transparent 50%);
  background-position: calc(100% - 14px) 50%, calc(100% - 9px) 50%; background-size: 5px 5px; background-repeat: no-repeat;
}
.filter select:disabled { cursor: default; }
.panah { color: #7b8190; font-size: 22px; padding-bottom: 4px; }
.tombol { margin-left: auto; font: 500 13px 'JetBrains Mono', monospace; color: #4a5160; border: 1px solid #cbd0d9; background: #fff; border-radius: 8px; padding: 7px 12px; cursor: pointer; }
.tombol.nyala { color: #fff; background: #10131a; border-color: #10131a; }

.peta { position: relative; border-radius: 14px; overflow: hidden; border: 1px solid #e1e4ea; }
.svg { display: block; }
.wil { transition: fill .4s ease; }
.wil.bisa { cursor: pointer; }
.wil.bisa:hover { fill: #e4f2ef; }
.rumah { cursor: pointer; transition: fill .4s ease; }
.mono, .label { font-family: 'Plus Jakarta Sans', sans-serif; }
text.mono { font-family: 'JetBrains Mono', monospace; }
.label text { paint-order: stroke; stroke: rgba(255,255,255,.85); stroke-width: 0; }
.sat .label text { stroke: rgba(0,0,0,.5); }
.denyut { animation: denyut 1.6s ease-out infinite; transform-origin: 0 0; }
.denyut-rt { transform-box: fill-box; transform-origin: center; animation: denyut-rt 1.8s ease-out infinite; }
@keyframes denyut-rt { from { transform: scale(.5); opacity: 1; } to { transform: scale(1.6); opacity: 0; } }
@keyframes denyut { from { transform: scale(.4); opacity: 1; } to { transform: scale(1.8); opacity: 0; } }

.panel { position: absolute; top: 12px; right: 12px; bottom: 12px; background: rgba(255,255,255,.96); border-radius: 12px; border: 1px solid #e1e4ea; padding: 16px 20px; overflow: hidden; box-shadow: 0 8px 24px rgba(16,19,26,.08); }
.isi p { margin: 0; }
.judul { font-weight: 800; font-size: 22px; line-height: 1.2; letter-spacing: -0.02em; margin-top: 4px !important; }
.judul.besar-kecil { font-size: 30px; }
.besar { font-weight: 800; font-size: 54px; line-height: 1; letter-spacing: -0.04em; color: #0b7a6e; margin-top: 6px !important; }
.besar span { font-size: 24px; letter-spacing: 0; }
.ket { font-size: 15px; line-height: 1.45; color: #4a5160; margin-top: 8px !important; }
.ket.mono { font-family: 'JetBrains Mono', monospace; font-size: 13px; color: #1f62d6; }
.catatan { font-size: 12px; color: #7b8190; line-height: 1.4; margin-top: 10px !important; border-top: 1px solid #e1e4ea; padding-top: 8px; }
.foto { height: 150px; border-radius: 8px; overflow: hidden; background: #e7ebf0; margin-bottom: 12px; animation: muncul .6s .5s both cubic-bezier(.2,.7,.2,1); }
.foto img { width: 100%; height: 100%; object-fit: cover; display: block; }
@keyframes muncul { from { opacity: 0; transform: scale(.96) translateY(8px); } to { opacity: 1; transform: none; } }
.koor { font-size: 12px; color: #4a5160; margin-top: 12px; border-top: 1px solid #e1e4ea; padding-top: 8px; line-height: 1.7; }
.koor b { color: #0b7a6e; display: inline-block; width: 16px; }
.samar { color: #7b8190; }
.lapisan { display: flex; gap: 6px; margin-top: 14px; }
.lapisan button { font: 500 12px 'JetBrains Mono', monospace; padding: 5px 10px; border-radius: 6px; border: 1px solid #cbd0d9; background: #fff; color: #4a5160; cursor: pointer; }
.lapisan button.nyala { background: #10131a; color: #fff; border-color: #10131a; }
.legenda { display: flex; flex-wrap: wrap; gap: 4px 12px; margin-top: 10px; font-size: 13px; color: #4a5160; }
.legenda i { display: inline-block; width: 10px; height: 10px; border-radius: 2px; margin-right: 5px; vertical-align: -1px; }
.merah { color: #c0392b; } .kuning { color: #a86b00; }
.atribusi { position: absolute; left: 12px; top: 10px; margin: 0; font-size: 11px; color: #7b8190; background: rgba(255,255,255,.85); padding: 2px 8px; border-radius: 4px; }
.ganti-enter-active, .ganti-leave-active { transition: opacity .25s ease, transform .3s cubic-bezier(.2,.7,.2,1); }
.ganti-enter-from { opacity: 0; transform: translateY(10px); }
.ganti-leave-to { opacity: 0; transform: translateY(-6px); }
@media (prefers-reduced-motion: reduce) { .denyut, .foto { animation: none; } }
</style>
