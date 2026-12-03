# Satu Etam — slide konsep pemerintahan digital berbasis RT (Slidev)

Presentasi atas nama **CV Cemerlang Sukses Perkasa** (pengembang Satu Etam). JANGAN menampilkan nama, foto, atau
jabatan pribadi Aidil di slide. Logo: `public/logosatuetam.jpeg` (asli) → `public/logo-satuetam.png` (dipotong, dipakai
di sampul, header, penutup; latar putih dibuat transparan). Jawab dalam Bahasa Indonesia, santai tapi jelas.
**Audiens: Bappeda Kota Balikpapan, tujuan PENDANAAN.** Nama acara & tanggal belum ada → placeholder di sampul.
**Aplikasi asli RAHASIA**: jangan tampilkan tangkapan layar/nama repo aplikasi asli di slide. Demo untuk publik = sistem duplikat
terpisah (data dummy) yang akan dibuat user. Slide anggaran, target KPI, angka pemakaian 5 RT, kaitan RPJMD/SPBE: MENYUSUL (dari user).
Konsep lengkap (fitur, arsitektur, privasi, peta jalan, pertanyaan terbuka) di `KONSEP.md`.
Pengguna saat ini: RT 44, 46, 47, 56, 64 Kelurahan Sepinggan Baru. Balikpapan TIDAK memakai RW.
Sistem aslinya = repo `~/Projects/sepingganbaru-rt` (nama aplikasi sudah "Satu Etam"). Slide ini TIDAK berisi kode aplikasi.

## Benang merah
> Data warga cukup diisi sekali di RT, dipakai bersama lewat jalur yang tercatat, dan jejaknya bisa dilihat warga.
Alur: tujuan → masalah (data diminta berulang) → jejak tumbuh RT 44 (2026) → 1 RT vs 1.784 RT → tiga ukuran
(cepat/transparan/berorientasi masyarakat) → 4 lapis lewat satu permintaan surat → peta (telusur batas RT, peta interaktif) → rasi 51 fitur
→ alur aduan → Tanya Data → kota lain → akses bertingkat (tangga) → peta jalan → risiko → yang dibutuhkan → penutup
→ LAMPIRAN (tidak dipresentasikan berurutan): arus kota (arus, bukan nama) + daftar lengkap 51 fitur.

## Jalankan
```bash
npm run dev      # http://localhost:3030
npm run build
npm run export   # PDF (keadaan akhir tiap slide)
python3 -I scripts/siapkan-peta.py ~/Projects/sepingganbaru-rt/public/geo   # bangkitkan ulang data/wilayah.json
```
Node 22 lewat mise (`.nvmrc`). Slidev v53. Deploy GitHub Pages lewat `.github/workflows/deploy.yml` (sama dengan asli-atau-hoaks).
`node_modules` disalin dari asli-atau-hoaks. User commit & push sendiri.

## Desain: sama dengan asli-atau-hoaks (konsep SIMFONI, versi terang)
User menolak tampilan "AI template". Setiap ide inti = diagram yang bercerita per klik, BUKAN tabel, badge/pil, grid kartu,
atau bullet panjang. Label = mono huruf kecil (`.label-kolom`). Statement = `layout: center` + `class: malam`.
Judul = kalimat dua warna, usahakan SATU baris (h1 memakai `text-wrap: balance`, kecuali sampul).
Font LOKAL (`styles/fonts/`, OFL; `fonts.provider: none`) supaya aman tanpa internet. Teks abu minimal `#646a78`.
Frontmatter `header: false` = sembunyikan header (dipakai di penutup).
Keadaan ekspor (PDF) harus tetap bercerita: masalah + solusi terlihat bersamaan, bukan hanya klik terakhir. Token di `styles/index.css`: teal `#0b7a6e` (sudah jalan/baik),
biru `#1f62d6` (usulan / bagian kunci judul), merah `#c0392b` (masalah), kuning `#a86b00` (perlu perhatian).
Komponen klik: `useSlideContext().$clicks` + frontmatter `clicks: N`; mode ekspor (`isPrintMode`) = keadaan akhir.
Garis SVG ber-`vector-effect="non-scaling-stroke"` → tebal dalam piksel layar, JANGAN dikali skala.

## Komponen
| File | Slide | Isi |
|---|---|---|
| `SampulEtam.vue` | 1 | batas kecamatan asli tergambar, 34 titik kelurahan → satu simpul |
| `SekaliIsi.vue` | 3 | 6 loket minta KK berulang → diisi sekali di RT (`clicks: 2`); keterangan "hari ini vs Satu Etam" di keadaan akhir |
| `JejakTumbuh.vue` | 4 | garis waktu fitur 2026 (`clicks: 4`), panah "usulan: satu kota" |
| `SeribuRt.vue` | 5 | PETA: 1.784 titik RT di dalam batas kelurahannya (`data/jumlah-rt.json`), 5 RT pengguna menyala, gelombang (`clicks: 2`). Letak titik dalam kelurahan = ilustrasi |
| `TigaUkuran.vue` | 6 | cepat (jam masuk/selesai) · transparan (jejak) · pintu terdekat (`clicks: 3`). Jam = contoh |
| `PerjalananSurat.vue` | 7 | 4 lapis lewat satu cerita surat domisili via WhatsApp (`clicks: 5`); jalur lengkung, jalan pulang memutar lewat tepi. Tanpa RW |
| `TelusurBatas.vue` | 9 | bentuk batas RT 44 asli: telusur → irisan RT tetangga (ilustrasi) → disahkan 4,96 ha (`clicks: 3`) |
| `PetaWilayah.vue` | 10 | PETA INTERAKTIF kecamatan→kelurahan→RT→rumah, animasi terbang, kartu rumah (nomor + koordinat + citra atap), satelit Esri (`clicks: 4`, rumah sorot `G12/6`) |
| `RasiFitur.vue` | 11, 23 | rasi 10 klaster / 51 fitur dari `data/fitur.js` (`clicks: 10`); prop `daftar` = daftar lengkap (lampiran) |
| `AlurAduan.vue` | 12 | 6 gerbang aduan (`clicks: 6`), batas waktu = usulan |
| `TanyaData.vue` | 13 | pertanyaan terketik → langkah → batang (DATA CONTOH) (`clicks: 3`) |
| `TanggaAkses.vue` | 15 | tangga akses bertingkat: bentuk data makin agregat per jabatan (`clicks: 5`) |
| `PetaJalan.vue` | 16 | lingkar fase 0–4 (`clicks: 4`) |
| `LangkahMulai.vue` | 18 | tiga gerbang → fase 1 percontohan (`clicks: 4`) |
| `ArusKota.vue` | 22 (lampiran) | 5 pintu kota (posisi perkiraan), 3 cara hitung, garis privasi, RT (`clicks: 4`) |

## Data
- `data/wilayah.json` — dibangkitkan `scripts/siapkan-peta.py`. Batas kecamatan/kelurahan = ASLI (Satu Data Balikpapan,
  diproses di sepingganbaru-rt). Proyeksi Web Mercator, satuan piksel dunia zoom 16 dikurangi `meta.asal` (pas dengan ubin XYZ).
  RT 44 (`wilayah.rt`) = ASLI dari `data/sumber/`: `rt44-batas.json` (batas 30 titik + pemisah G/H, ditelusuri dari
  screenshot Google Maps yang ditandai user, digeoreferensi ke jalan OSM), `osm-rt44.json` (bangunan & jalan OSM, ODbL),
  `rt44-nomor.json` (142 nomor rumah G1/1…H7/5, HANYA kolom nomor). Nomor → atap G = PERKIRAAN (urut per baris).
  Blok H (24) + G14/2–G14/10 belum bertitik (citra Esri masih lahan kosong). Esri di sini maks zoom 18.
- `utils/peta.js` — proyeksi, ubin satelit, animasi terbang, bingkai.
- `data/fitur.js` — satu sumber katalog fitur (status `ada`/`demo`/`usul`) untuk slide & KONSEP.md §8.
- `public/rumah/*.jpg` — 16 foto Wikimedia Commons CC BY-SA dari sepingganbaru-rt (`app/Support/FotoRumahDemo.php` = daftar
  pembuat & lisensi). Bukan rumah di Balikpapan.

## Angka & sumber (jangan mengarang angka baru)
| Angka | Sumber |
|---|---|
| 6 kecamatan, 34 kelurahan, 1.784 RT (per kelurahan: `data/jumlah-rt.json`) | Satu Data Balikpapan (Bappeda), tahun tidak dicantumkan |
| RT 44: 142 rumah; 24 OPD, 91 indikator; Tanya Data 8 analisis | repo sepingganbaru-rt (CLAUDE.md) |
| X-Road sejak 2001, once-only | e-estonia.com, x-road.global |
| Amsterdam crowd monitoring (agregat, kamera tinggi, sensor radar, stiker ID) | algoritmes.overheid.nl, ITU, Euronews 2021 |
| BPS Mobile Positioning Data sejak 2016 | bps.go.id |
Angka Tanya Data, luas RT contoh, arus pintu = ilustrasi/contoh.

## Privasi
Jangan menampilkan data warga asli (nama, NIK, kontak, foto rumah). Koordinat & atap RT 44 boleh (keputusan user). Arus kota dibingkai sebagai
hitungan agregat, BUKAN pelacakan individu. Kartu rumah RT 44 hanya nomor + koordinat + citra atap: JANGAN tempelkan nama, kontak, status, atau desil (karangan) ke rumah asli.

## TODO
- Isi nama acara & tanggal di sampul.
- Slide anggaran per fase, target KPI (slide 6), angka pemakaian 5 RT, kaitan RPJMD/SPBE, profil CV, QR demo duplikat (dari user).
- Verifikasi posisi pintu kota (`ArusKota.vue`) dan nomor Perpres sebelum tampil di depan pemkot.
