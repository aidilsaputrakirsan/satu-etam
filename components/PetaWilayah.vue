<script setup>
// Peta wilayah bertingkat: Kota → Kecamatan → Kelurahan → RT 44 → Rumah, dengan animasi "terbang" ke titik.
// Batas kecamatan & kelurahan = Satu Data Balikpapan. RT 44 (Sepinggan Pratama Blok G & H): batas & pemisah blok
// ditelusuri dari tangkapan Google Maps yang ditandai pengurus; atap rumah & jalan = OpenStreetMap; nomor rumah = data RT.
// Pencocokan nomor → atap masih PERKIRAAN. Blok H & sebagian G14 belum punya titik (citra satelit masih lahan kosong).
// Kartu rumah hanya: nomor, blok, koordinat, citra atap. TANPA nama/kontak/status apa pun.
// Per klik (frontmatter `clicks: 4`): 1 Balikpapan Selatan · 2 Sepinggan Baru · 3 RT 44 · 4 rumah sorotan.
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
const RUMAH_SOROT = 'G12/6'

// ---------- keadaan pilihan ----------
const kec = ref(null), kel = ref(null), rt = ref(false), rumah = ref(null)
const satelit = ref(false)

const tingkat = computed(() => (rumah.value ? 'rumah' : rt.value ? 'rt' : kel.value ? 'kel' : kec.value ? 'kec' : 'kota'))
const kecTerpilih = computed(() => KEC.find((k) => k.code === kec.value))
const kelTerpilih = computed(() => KEL.find((k) => k.code === kel.value))
const kelDiKec = computed(() => KEL.filter((k) => k.induk === kec.value))
const rumahTerpilih = computed(() => RT.rumah.find((r) => r.no === rumah.value))
const adaRt = computed(() => kel.value === RT.kelurahan)
const blokG = RT.rumah.filter((r) => r.blok === 'G'), blokH = RT.rumah.filter((r) => r.blok === 'H')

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
    const L = r.titik ? 16 : 70
    return bingkai([r.x - L, r.y - L * 0.6, r.x + L, r.y + L * 0.6], { ...opsi, pad: 0 })
  }
  if (tingkat.value === 'rt') return bingkai(rtBbox, { ...opsi, pad: 0.12 })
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
const zoomRt = computed(() => s.value < 0.6) // cukup dekat untuk menggambar atap rumah

// ---------- satelit ----------
const ubinDasar = ubinUntuk(bingkai(wilayah.kota.bbox, { W, H, pad: 0.1 }), W, 12, 12)
const ubinDetail = computed(() => (satelit.value ? ubinUntuk(target.value, W, 11, 18) : []))
const ubin = computed(() => (satelit.value ? [...ubinDasar, ...ubinDetail.value] : []))

// Citra atap untuk kartu rumah: ubin zoom 18 di sekitar atap (diperbesar)
const KARTU_W = 290, KARTU_H = 130
const vbKartu = computed(() => {
  const r = rumahTerpilih.value
  if (!r?.titik) return null
  const L = 18 // ±86 m: ubin zoom 18 cukup tajam (diperbesar ±2×, bukan 4×) dan atap tetangga ikut terlihat
  return { x: r.x - L, y: r.y - (L * KARTU_H) / KARTU_W, w: L * 2, h: (L * 2 * KARTU_H) / KARTU_W }
})
const ubinKartu = computed(() => (vbKartu.value ? ubinUntuk(vbKartu.value, KARTU_W * 4, 18, 18) : []))

const angka = (n) => n.toLocaleString('id-ID')
const koordinat = (r) => `${r.lat.toFixed(5).replace('.', ',')}; ${r.lon.toFixed(5).replace('.', ',')}`
function lepasFokus(e) { e.target.blur() }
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
          <option value="ya">RT 44 · Sepinggan Pratama</option>
        </select>
      </label>
      <span class="panah">›</span>
      <label :class="{ mati: !rt }">
        <span class="label-kolom">nomor rumah</span>
        <select :value="rumah || ''" :disabled="!rt" @change="pilihRumah($event.target.value); lepasFokus($event)">
          <option value="">—</option>
          <optgroup label="Blok G"><option v-for="r in blokG" :key="r.no" :value="r.no">{{ r.no }}</option></optgroup>
          <optgroup label="Blok H"><option v-for="r in blokH" :key="r.no" :value="r.no">{{ r.no }}</option></optgroup>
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
                 preserveAspectRatio="none" opacity="0.92" />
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
        <path v-if="kelTerpilih" :d="kelTerpilih.d" vector-effect="non-scaling-stroke" fill="none" stroke="#0b7a6e" stroke-width="2.6" style="pointer-events:none" />

        <!-- RT 44: jalan, atap sekitar, batas, pemisah blok, atap rumah -->
        <g v-if="adaRt">
          <g v-if="zoomRt" style="pointer-events:none">
            <path v-for="(j, i) in RT.jalan" :key="'j' + i" :d="j.d" fill="none" :stroke="satelit ? 'rgba(255,255,255,.35)' : '#ffffff'"
                  :stroke-width="j.utama ? 3.4 : 2.4" stroke-linecap="round" stroke-linejoin="round" />
            <path v-for="(d, i) in RT.sekitar" :key="'s' + i" :d="d" :fill="satelit ? 'transparent' : '#dfe3e9'"
                  :stroke="satelit ? 'rgba(255,255,255,.25)' : 'none'" stroke-width="0.6" vector-effect="non-scaling-stroke" />
          </g>
          <path :d="RT.d" :fill="satelit ? 'rgba(11,122,110,.08)' : rt ? 'rgba(11,122,110,.08)' : 'rgba(11,122,110,.22)'" stroke="#0b7a6e"
                vector-effect="non-scaling-stroke" :stroke-width="tingkat === 'kel' ? 2 : 2.8"
                class="wil" :class="{ bisa: tingkat === 'kel' }" @click="tingkat === 'kel' && pilihRt(true)" />
          <clipPath id="klip-rt"><path :d="RT.d" /></clipPath>
          <g v-if="zoomRt" clip-path="url(#klip-rt)" style="pointer-events:none">
            <path :d="RT.pemisah" fill="none" :stroke="satelit ? '#fff' : '#4a5160'" stroke-width="1.6" stroke-dasharray="6 5" vector-effect="non-scaling-stroke" />
          </g>
          <g v-if="zoomRt">
            <path v-for="d in RT.bangunan_h.concat(RT.bangunan_g_sisa)" :key="d" :d="d" :fill="satelit ? 'transparent' : '#b9c0cb'"
                  :stroke="satelit ? '#fff' : 'none'" stroke-width="0.8" vector-effect="non-scaling-stroke" style="pointer-events:none" />
            <path v-for="r in blokG.filter((r) => r.titik)" :key="r.no" :d="r.d"
                  :fill="r.no === rumah ? '#1f62d6' : satelit ? 'rgba(255,255,255,.08)' : '#3b4556'"
                  :stroke="r.no === rumah ? '#1f62d6' : satelit ? '#ffd166' : 'rgba(255,255,255,.9)'" :stroke-width="r.no === rumah ? 2.5 : 0.8"
                  vector-effect="non-scaling-stroke" class="rumah" @click="pilihRumah(r.no)" />
          </g>
          <!-- label blok -->
          <g v-if="zoomRt && tingkat === 'rt'" class="label" style="pointer-events:none">
            <text :x="RT.pusat_g[0]" :y="RT.pusat_g[1]" text-anchor="middle" :font-size="20 * s" font-weight="800" :fill="satelit ? '#fff' : '#0b7a6e'" class="halo">Blok G</text>
            <text :x="RT.pusat_h[0] + 16 * s" :y="RT.pusat_h[1] - 8 * s" text-anchor="middle" :font-size="20 * s" font-weight="800" :fill="satelit ? '#fff' : '#0b7a6e'" class="halo">Blok H</text>
            <text :x="RT.pusat_h[0] + 16 * s" :y="RT.pusat_h[1] + 10 * s" text-anchor="middle" :font-size="12 * s" :fill="satelit ? '#fff' : '#4a5160'" class="halo">{{ RT.jumlah_h }} rumah</text>
            <text :x="RT.pusat_h[0] + 16 * s" :y="RT.pusat_h[1] + 25 * s" text-anchor="middle" :font-size="12 * s" :fill="satelit ? '#fff' : '#4a5160'" class="halo">belum bertitik</text>
          </g>
          <!-- titik batas RT -->
          <g v-if="tingkat === 'rt'" style="pointer-events:none">
            <circle v-for="(t, i) in RT.titik" :key="i" :cx="t.x" :cy="t.y" :r="2.6 * s" fill="#fff" stroke="#0b7a6e" :stroke-width="1.4 * s" />
          </g>
        </g>

        <!-- Rumah terpilih: pin di atap, atau lingkar area bila titik belum ditandai -->
        <g v-if="rumahTerpilih && rumahTerpilih.titik" :transform="`translate(${rumahTerpilih.x} ${rumahTerpilih.y}) scale(${s})`" style="pointer-events:none">
          <circle r="16" fill="none" stroke="#1f62d6" stroke-width="2" class="denyut" />
          <path d="M0 -6 C -8 -16, -12 -26, 0 -34 C 12 -26, 8 -16, 0 -6 Z" fill="#1f62d6" stroke="#fff" stroke-width="2" />
          <circle cy="-24" r="3.6" fill="#fff" />
        </g>
        <g v-else-if="rumahTerpilih" style="pointer-events:none">
          <circle :cx="rumahTerpilih.x" :cy="rumahTerpilih.y" :r="60 * s" fill="rgba(31,98,214,.08)" stroke="#1f62d6" stroke-width="2" stroke-dasharray="6 6" vector-effect="non-scaling-stroke" />
          <text :x="rumahTerpilih.x" :y="rumahTerpilih.y + 5 * s" text-anchor="middle" :font-size="15 * s" font-weight="800" :fill="satelit ? '#fff' : '#1f62d6'" class="halo">{{ rumahTerpilih.no }} · di area ini</text>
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
            <text :x="RT.cx" :y="RT.cy - 36 * s" text-anchor="middle" :font-size="14 * s" font-weight="800" fill="#0b7a6e">RT 44</text>
          </template>
        </g>
      </svg>

      <!-- Panel kanan -->
      <div class="panel" :style="{ width: PANEL + 'px' }">
        <Transition name="ganti" mode="out-in">
          <div v-if="tingkat === 'rumah'" :key="'r' + rumah" class="isi">
            <div class="foto">
              <svg v-if="vbKartu" :width="KARTU_W" :height="KARTU_H" :viewBox="`${vbKartu.x} ${vbKartu.y} ${vbKartu.w} ${vbKartu.h}`">
                <rect :x="vbKartu.x" :y="vbKartu.y" :width="vbKartu.w" :height="vbKartu.h" fill="#2a3240" />
                <image v-for="u in ubinKartu" :key="u.kunci" :href="u.url" :x="u.x" :y="u.y" :width="u.ukuran + 0.05" :height="u.ukuran + 0.05" preserveAspectRatio="none" />
                <path :d="rumahTerpilih.d" fill="none" stroke="#ffd166" stroke-width="2" vector-effect="non-scaling-stroke" />
              </svg>
              <div v-else class="kosong-foto"><span>titik rumah belum ditandai</span></div>
            </div>
            <p class="label-kolom">rumah {{ rumahTerpilih.no }} · blok {{ rumahTerpilih.blok }} · rt 44</p>
            <p class="judul">Sepinggan Pratama, Sepinggan Baru</p>
            <p class="ket mono" v-if="rumahTerpilih.titik">{{ koordinat(rumahTerpilih) }}</p>
            <p class="ket" v-if="rumahTerpilih.titik">Garis kuning = jejak atap (OpenStreetMap).</p>
            <p class="ket" v-else>Citra satelit di area ini masih menunjukkan lahan kosong. Ketua RT menandai titik rumah ini langsung dari lapangan.</p>
            <p class="catatan">Nomor ↔ atap masih perkiraan, dikunci setelah ketua RT menandai rumah patokan. Citra: Esri.</p>
          </div>
          <div v-else-if="tingkat === 'rt'" key="rt" class="isi">
            <p class="label-kolom">rt 44 · blok g & h</p>
            <p class="besar">{{ angka(Math.round(RT.luas_m2 / 100) / 100) }} <span>ha</span></p>
            <p class="ket">keliling {{ angka(RT.keliling_m) }} m · {{ RT.titik.length }} titik batas</p>
            <div class="koor mono">
              <div v-for="(t, i) in RT.titik.slice(0, 2)" :key="i"><b>{{ i + 1 }}</b> {{ koordinat(t) }}</div>
              <div class="samar">… {{ RT.titik.length - 2 }} titik lagi</div>
            </div>
            <div class="angka2">
              <div><p class="n">{{ RT.rumah.length }}</p><p class="k">rumah · G {{ RT.jumlah_g }} · H {{ RT.jumlah_h }}</p></div>
              <div><p class="n aksen">{{ RT.bertitik }}</p><p class="k">sudah punya titik di atap</p></div>
            </div>
            <p class="ket">Klik atap rumah, atau pilih nomornya di atas.</p>
          </div>
          <div v-else-if="tingkat === 'kel'" key="kel" class="isi">
            <p class="label-kolom">kelurahan · {{ kelTerpilih.code }}</p>
            <p class="judul besar-kecil">{{ kelTerpilih.nama }}</p>
            <p class="ket">Kec. {{ kecTerpilih.nama }}</p>
            <p class="ket" v-if="adaRt">Pengguna Satu Etam: RT 44, 46, 47, 56, 64. Batas RT 44 sudah dipetakan; klik batas hijau.</p>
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

      <p class="atribusi">Batas kec./kel.: Satu Data Balikpapan · batas RT 44: pengurus RT · atap & jalan: © OpenStreetMap<span v-if="satelit"> · Citra: Esri, Maxar, Earthstar Geographics</span></p>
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
.panah { color: #646a78; font-size: 22px; padding-bottom: 4px; }
.tombol { margin-left: auto; font: 500 13px 'JetBrains Mono', monospace; color: #4a5160; border: 1px solid #cbd0d9; background: #fff; border-radius: 8px; padding: 7px 12px; cursor: pointer; }
.tombol.nyala { color: #fff; background: #10131a; border-color: #10131a; }

.peta { position: relative; border-radius: 14px; overflow: hidden; border: 1px solid #e1e4ea; }
.svg { display: block; }
.wil { transition: fill .4s ease; }
.wil.bisa { cursor: pointer; }
.wil.bisa:hover { fill: #e4f2ef; }
.rumah { cursor: pointer; transition: fill .3s ease; }
.rumah:hover { fill: #1f62d6; }
.label text { paint-order: stroke; stroke: rgba(255,255,255,.85); stroke-width: 0; }
.halo { paint-order: stroke; stroke: rgba(255,255,255,.9); stroke-width: 3px; stroke-linejoin: round; }
.sat .halo { stroke: rgba(0,0,0,.6); }
.denyut { animation: denyut 1.6s ease-out infinite; transform-origin: 0 0; }
.denyut-rt { transform-box: fill-box; transform-origin: center; animation: denyut-rt 1.8s ease-out infinite; }
@keyframes denyut-rt { from { transform: scale(.5); opacity: 1; } to { transform: scale(1.6); opacity: 0; } }
@keyframes denyut { from { transform: scale(.4); opacity: 1; } to { transform: scale(1.8); opacity: 0; } }

.panel { position: absolute; top: 12px; right: 12px; bottom: 12px; background: rgba(255,255,255,.96); border-radius: 12px; border: 1px solid #e1e4ea; padding: 16px 20px; overflow: hidden; box-shadow: 0 8px 24px rgba(16,19,26,.08); }
.isi p { margin: 0; }
.judul { font-weight: 800; font-size: 20px; line-height: 1.2; letter-spacing: -0.02em; margin-top: 4px !important; }
.judul.besar-kecil { font-size: 30px; }
.besar { font-weight: 800; font-size: 54px; line-height: 1; letter-spacing: -0.04em; color: #0b7a6e; margin-top: 6px !important; }
.besar span { font-size: 24px; letter-spacing: 0; }
.ket { font-size: 14.5px; line-height: 1.45; color: #4a5160; margin-top: 8px !important; }
.ket.mono { font-family: 'JetBrains Mono', monospace; font-size: 13px; color: #1f62d6; }
.catatan { font-size: 12px; color: #646a78; line-height: 1.4; margin-top: 8px !important; border-top: 1px solid #e1e4ea; padding-top: 6px; }
.foto { height: 130px; border-radius: 8px; overflow: hidden; background: #2a3240; margin-bottom: 10px; animation: muncul .6s .6s both cubic-bezier(.2,.7,.2,1); }
.foto svg { display: block; }
.kosong-foto { height: 100%; display: flex; align-items: center; justify-content: center; background: repeating-linear-gradient(45deg, #eef1f5 0 10px, #e4e8ee 10px 20px); }
.kosong-foto span { font: 13px 'JetBrains Mono', monospace; color: #4a5160; background: #fff; padding: 4px 10px; border-radius: 4px; }
@keyframes muncul { from { opacity: 0; transform: scale(.96) translateY(8px); } to { opacity: 1; transform: none; } }
.koor { font-size: 12px; color: #4a5160; margin-top: 10px; border-top: 1px solid #e1e4ea; padding-top: 8px; line-height: 1.7; }
.koor b { color: #0b7a6e; display: inline-block; width: 16px; }
.samar { color: #646a78; }
.angka2 { display: grid; grid-template-columns: 1fr 1fr; gap: 12px; margin-top: 12px; border-top: 1px solid #e1e4ea; padding-top: 10px; }
.angka2 .n { font-weight: 800; font-size: 30px; letter-spacing: -0.03em; line-height: 1; }
.angka2 .k { font-size: 12.5px; color: #4a5160; margin-top: 4px !important; line-height: 1.3; }
.aksen { color: #0b7a6e; }
.atribusi { position: absolute; left: 12px; bottom: 10px; margin: 0; font-size: 11px; color: #646a78; background: rgba(255,255,255,.85); padding: 2px 8px; border-radius: 4px; }
.ganti-enter-active, .ganti-leave-active { transition: opacity .25s ease, transform .3s cubic-bezier(.2,.7,.2,1); }
.ganti-enter-from { opacity: 0; transform: translateY(10px); }
.ganti-leave-to { opacity: 0; transform: translateY(-6px); }
@media (prefers-reduced-motion: reduce) { .denyut, .foto { animation: none; } }
</style>
