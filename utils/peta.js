// Alat bantu peta: proyeksi Web Mercator (sama dengan scripts/siapkan-peta.py), ubin satelit, dan
// animasi "terbang" viewBox. Satuan = piksel dunia zoom 16 dikurangi titik asal lokal (data/wilayah.json → meta.asal).
import data from '../data/wilayah.json'

export const wilayah = data
const Z = data.meta.zoom
const S = 256 * 2 ** Z
const [X0, Y0] = data.meta.asal

export function proyeksi(lon, lat) {
  const x = ((lon + 180) / 360) * S
  const phi = (lat * Math.PI) / 180
  const y = ((1 - Math.log(Math.tan(Math.PI / 4 + phi / 2)) / Math.PI) / 2) * S
  return [x - X0, y - Y0]
}

// Ubin XYZ yang menutupi sebuah viewBox. Satuan per piksel layar → zoom ubin yang tajam.
export function ubinUntuk(vb, lebarLayar, zMin = 11, zMaks = 18) {
  const perPx = vb.w / lebarLayar
  const z = Math.max(zMin, Math.min(zMaks, Math.round(Z - Math.log2(perPx))))
  const ukuran = 256 * 2 ** (Z - z)
  const x0 = Math.floor((vb.x + X0) / ukuran), x1 = Math.floor((vb.x + vb.w + X0) / ukuran)
  const y0 = Math.floor((vb.y + Y0) / ukuran), y1 = Math.floor((vb.y + vb.h + Y0) / ukuran)
  const hasil = []
  if ((x1 - x0 + 1) * (y1 - y0 + 1) > 120) return hasil
  for (let tx = x0; tx <= x1; tx++) {
    for (let ty = y0; ty <= y1; ty++) {
      hasil.push({
        kunci: `${z}/${ty}/${tx}`,
        url: `https://server.arcgisonline.com/ArcGIS/rest/services/World_Imagery/MapServer/tile/${z}/${ty}/${tx}`,
        x: tx * ukuran - X0, y: ty * ukuran - Y0, ukuran,
      })
    }
  }
  return hasil
}

// Animasi kamera ala "fly to": pusat bergeser mulus, skala mundur sebentar lalu mendekat.
export function terbang(dari, ke, durasi, setiapLangkah, selesai) {
  const c0 = [dari.x + dari.w / 2, dari.y + dari.h / 2], c1 = [ke.x + ke.w / 2, ke.y + ke.h / 2]
  const rasio = dari.h / dari.w
  const jarak = Math.hypot(c1[0] - c0[0], c1[1] - c0[1]) / Math.max(dari.w, ke.w)
  const tonjol = Math.min(jarak * 0.9, 0.9)
  const mulai = performance.now()
  let raf
  const ease = (t) => (t < 0.5 ? 4 * t * t * t : 1 - Math.pow(-2 * t + 2, 3) / 2)
  const langkah = (now) => {
    const t = Math.min((now - mulai) / durasi, 1), e = ease(t)
    const w = Math.exp(Math.log(dari.w) + (Math.log(ke.w) - Math.log(dari.w)) * e) * (1 + tonjol * Math.sin(Math.PI * t))
    const cx = c0[0] + (c1[0] - c0[0]) * e, cy = c0[1] + (c1[1] - c0[1]) * e
    setiapLangkah({ x: cx - w / 2, y: cy - (w * rasio) / 2, w, h: w * rasio })
    if (t < 1) raf = requestAnimationFrame(langkah)
    else selesai?.()
  }
  raf = requestAnimationFrame(langkah)
  return () => cancelAnimationFrame(raf)
}

// Kotak pembatas → viewBox (rasio tetap), ditempatkan di area kiri bila panel kanan tampil.
export function bingkai([x0, y0, x1, y1], { W, H, areaKiri = W, pad = 0.12 }) {
  const bw = (x1 - x0) * (1 + pad * 2), bh = (y1 - y0) * (1 + pad * 2)
  const w = Math.max(bw * (W / areaKiri), bh * (W / H))
  const h = (w * H) / W
  const cx = (x0 + x1) / 2, cy = (y0 + y1) / 2
  const pusatLayar = areaKiri / 2 / W
  return { x: cx - w * pusatLayar, y: cy - h / 2, w, h }
}
