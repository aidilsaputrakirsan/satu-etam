# Konsep Satu Etam

> **Draf konsep** — bahan diskusi sebelum pengembangan skala kota. Pendamping slide (`slides.md`).
> Disusun oleh CV Cemerlang Sukses Perkasa. Satu Etam sudah dipakai RT 44, 46, 47, 56, dan 64 Kelurahan Sepinggan Baru.
> Fitur bertanda *sudah jalan* atau *ada, data contoh* sudah ada di aplikasi Satu Etam (repo `sepingganbaru-rt`).

## 1. Tujuan

Pemerintahan digital adalah penyelenggaraan pemerintahan yang mengintegrasikan teknologi informasi, data, dan
kolaborasi antar-instansi, supaya pelayanan publik **cepat**, **transparan**, dan **berorientasi pada masyarakat**.

Satu Etam menerjemahkannya menjadi satu kalimat kerja:

> **Data warga cukup diisi sekali, di tingkat paling dekat (RT), dipakai bersama lewat jalur yang tercatat,
> dan jejak setiap layanan bisa dilihat warganya sendiri.**

"Etam" (bahasa Kutai/Banjar) berarti "kita".

## 2. Masalah yang diselesaikan

1. **Data diminta berulang.** Kelurahan, Disdukcapil, Dinas Sosial, puskesmas, sekolah, dan bank meminta
   fotokopi KK yang sama, lalu tiap instansi menyimpan salinannya sendiri sehingga datanya cepat berbeda-beda.
2. **Batas wilayah terkecil tidak terpetakan.** Batas RT hanya ada di ingatan ketua RT ("dari pos ronda sampai pohon
   mangga"). Akibatnya data per RT tidak bisa dijumlahkan dengan jujur ke kelurahan atau kota.
3. **Layanan tanpa jejak.** Warga tidak tahu surat atau aduannya sedang di meja siapa dan sejak kapan.
4. **Pimpinan memutuskan tanpa angka terbaru.** Data dinas tersebar dan terlambat, dan tidak ada sumber yang
   menghubungkannya ke wilayah.

## 3. Prinsip

- **Mulai dari RT.** Ketua RT adalah pintu pemerintahan yang paling dekat dan paling dikenal warga.
- **Diisi sekali (once-only).** Instansi meminta data lewat lapisan pertukaran yang mencatat siapa, kapan, dan untuk
  apa, tidak menyalin database (pola Estonia X-Road).
- **Makin tinggi jabatan, makin agregat datanya.** Kebutuhan menentukan akses, bukan jabatan.
- **Data dirawat karena dipakai.** Fitur harian (iuran, surat, posyandu) membuat data tetap segar.
- **Jujur tentang sumber.** Setiap angka membawa sumber dan waktu hitungnya. Data contoh selalu diberi tanda.

## 4. Ukuran keberhasilan

| Kata kunci | Diukur dengan |
|---|---|
| Cepat | Waktu dari permohonan masuk sampai selesai, per jenis layanan (tercatat sistem, bukan perkiraan) |
| Transparan | Persentase permohonan/aduan yang jejaknya bisa dibuka pemohon |
| Berorientasi masyarakat | Kanal yang dipakai warga (RT, WhatsApp, kios), nilai kepuasan per layanan |
| Diisi sekali | Jumlah formulir yang tidak perlu diisi ulang karena datanya diambil dari sumber |

## 5. Arsitektur (empat lapis, dibangun dari bawah)

1. **Identitas & keamanan:** NIK/IKD, satu akun (SSO), tanda tangan elektronik, peran + wilayah, enkripsi.
2. **Pertukaran data:** katalog Satu Data, API antar-instansi, log baca, izin per keperluan.
3. **Modul layanan:** RT, kelurahan, kesehatan, sosial, aduan, kebencanaan, dan seterusnya. Modulnya kecil
   dan bisa dipasang bertahap.
4. **Kanal:** aplikasi warga (PWA), bot WhatsApp, kios kelurahan, dasbor pemkot, ruang kendali.

Fondasi yang sudah ada di `sepingganbaru-rt`: Laravel 12 + Inertia + Vue 3, multi-RT (setiap RT terhubung ke
kecamatan & kelurahannya), peran warga/bendahara/ketua/pemkot/superadmin, dasbor pemkot tanpa data pribadi, sinkron Satu Data
Balikpapan (24 OPD, 91 indikator), Tanya Data (8 analisis deterministik), peta choropleth, dan peta rumah (demo).

## 6. Peta: batas RT dan titik rumah

**Batas RT.** (1) Ketua RT menyusuri batas sambil ponsel mencatat titik sudut (lintang, bujur). (2) Sistem menandai
irisan dengan RT tetangga, lalu kedua ketua RT menyepakatinya di peta. (3) Lurah mengesahkan. Luas, keliling, dan
riwayat perubahan tersimpan. Batas RT menjadi poligon resmi di bawah poligon kelurahan (Satu Data Balikpapan).

**Titik rumah.** Setiap rumah punya koordinat dan foto tampak depan (diambil ketua RT dengan izin pemilik).
Penelusurannya bertingkat: Kecamatan → Kelurahan → RT → nomor rumah. Peta "terbang" ke titik, lalu kartu rumah
tampil. Lapisannya: status huni, desil kesejahteraan, dan sasaran program (balita, lansia, bansos).

**Contoh nyata di slide: RT 44, Sepinggan Pratama Blok G & H.** Batas (30 titik) dan garis pemisah Blok G/H
ditelusuri dari peta yang ditandai pengurus RT: luas ±4,96 ha, keliling ±880 m. Atap Blok G berasal dari
OpenStreetMap (ODbL). Nomor rumah dicocokkan ke atap secara berurutan, jadi masih PERKIRAAN sampai ketua RT
menandai beberapa rumah patokan. Blok H (24 rumah) dan G14/2–G14/10 belum bertitik karena citra satelit
di area itu masih lahan kosong. Kartu rumah di slide hanya berisi nomor, koordinat, dan citra atap: tanpa
nama, kontak, maupun status kesejahteraan.

**Batasan.** Kartu rumah adalah data pribadi. Aksesnya hanya untuk ketua RT setempat dan petugas dengan keperluan
tercatat (mis. verifikasi bansos), bukan untuk semua akun pemkot.

## 7. Arus keluar-masuk kota

Ide awalnya: sensor di bandara dan pintu kota lain untuk tahu siapa yang keluar-masuk. Konsep yang diusulkan
**menghitung arus, bukan mengidentifikasi orang**:

- **Lima pintu:** Bandara Sepinggan, Pelabuhan Semayang, penyeberangan Kariangau, Terminal Batu Ampar, Tol
  Balikpapan–Samarinda.
- **Tiga cara menghitung:**
  1. Sensor penghitung di gerbang yang tidak menyimpan wajah (pola Amsterdam Crowd Monitoring: kamera tinggi, uji
     sensor radar, kota hanya menerima angka agregat, setiap sensor diberi tanda di lokasi).
  2. Data posisi ponsel agregat lewat operator/BPS (BPS memakai Mobile Positioning Data sejak 2016).
  3. Rekap manifes/tiket harian dari pengelola bandara, pelabuhan, dan operator bus.
- **Garis privasi:** identitas penumpang tetap di pemiliknya (Imigrasi, maskapai, operator). Pemkot hanya
  menerima angka per jam, per pintu, per asal-tujuan. Nama hanya dibuka lewat proses hukum (UU 27/2022 PDP).
- **Jalur bernama satu-satunya:** lapor tamu 1×24 jam dan pindah-datang lewat RT → Disdukcapil, karena warganya
  sendiri yang melapor.

Kegunaannya: perencanaan transportasi, keamanan saat arus puncak (mudik, acara besar), dan ekonomi (kunjungan).

## 8. Katalog fitur (51 fitur, 10 klaster)

### 1. Rumah tangga RT

- Data rumah & warga (pemilik, pengontrak, KTP/KK) — *sudah jalan*
- Iuran, bukti bayar, kwitansi, laporan kas — *sudah jalan*
- Surat pengantar bernomor + agenda surat — *sudah jalan*
- Pendataan kendaraan & fasum — *sudah jalan*
- Laporan bulanan ketua RT ke kelurahan — *sudah jalan*
- Lapor tamu 1×24 jam dari ponsel — *usulan*
- Jadwal ronda & kerja bakti — *usulan*

### 2. Peta & wilayah

- Batas kecamatan/kelurahan resmi di peta — *sudah jalan*
- Titik koordinat setiap rumah (geotag) — *ada, data contoh*
- Batas RT ditelusuri GPS + disahkan lurah — *usulan*
- Peta tematik: desil, stunting, RTLH, bansos — *ada, data contoh*
- Citra satelit / drone per kelurahan — *usulan*
- Lapisan rawan banjir & longsor — *usulan*
- Kembaran digital kota (3D) — *usulan*

### 3. Kependudukan

- Demografi per RT (umur, pendidikan, disabilitas) — *sudah jalan*
- Pembanding data resmi DKB Disdukcapil — *sudah jalan*
- Lapor lahir, wafat, pindah-datang lewat RT — *usulan*
- Verifikasi NIK / Identitas Kependudukan Digital — *usulan*
- Deteksi data ganda antar-RT — *usulan*

### 4. Sosial & kesehatan

- Posyandu: ukur balita, status stunting — *sudah jalan*
- Ketepatan bansos: desil vs penerima — *ada, data contoh*
- Sasaran program: balita, lansia, disabilitas — *ada, data contoh*
- Jumantik: laporan jentik & fogging DBD — *usulan*
- Kunjungan rumah kader + catatan tindak lanjut — *usulan*

### 5. Layanan kelurahan

- Surat keterangan dengan tanda tangan elektronik — *usulan*
- QR cek keaslian surat — *usulan*
- Antrean & janji temu kelurahan — *usulan*
- Izin keramaian & domisili usaha — *usulan*

### 6. Aduan & partisipasi

- Aduan berfoto + titik peta, jejak sampai selesai — *usulan*
- Terhubung ke SP4N-LAPOR! — *usulan*
- Usulan musrenbang dari RT — *usulan*
- Jajak pendapat warga — *usulan*
- Papan info RT — *sudah jalan*

### 7. Keamanan & bencana

- Tombol darurat ke ketua RT & posko — *usulan*
- Sensor tinggi air → peringatan banjir per RT — *usulan*
- Peta titik kumpul & jalur evakuasi — *usulan*
- Pendataan cepat warga terdampak — *usulan*

### 8. Arus kota

- Arus keluar-masuk di bandara, pelabuhan, terminal, tol — *usulan*
- Penghitung orang tanpa mengenali wajah — *usulan*
- Data posisi ponsel (agregat, lewat operator/BPS) — *usulan*
- Kepadatan acara & ruang publik — *usulan*

### 9. Ekonomi warga

- Katalog UMKM per RT — *usulan*
- Bank sampah & jadwal angkut — *usulan*
- Pengingat PBB & retribusi — *usulan*
- Harga bahan pokok pasar — *usulan*

### 10. Data & AI

- Ruang Dinas: 24 OPD, 91 indikator — *sudah jalan*
- Tanya Data: 8 analisis, jawaban + sumber — *sudah jalan*
- Tanya dalam bahasa sehari-hari (LLM, data tetap di server) — *usulan*
- Baca foto KTP/KK otomatis — *usulan*
- Peringatan dini: anomali & tren memburuk — *usulan*
- Ringkasan laporan otomatis untuk pimpinan — *usulan*

## 9. Hak akses bertingkat

| Peran | Melihat |
|---|---|
| Warga | Data dirinya sendiri + log siapa yang membukanya |
| Ketua RT | Warga di RT-nya (bendahara tanpa KTP/KK — sudah berlaku) |
| Lurah / Camat | Angka per RT + kasus yang diteruskan kepadanya |
| Dinas | Sesuai urusan (mis. Dinas Sosial: desil, bukan iuran) |
| Wali Kota | Agregat lintas wilayah, tanpa data pribadi & keuangan internal RT (sudah berlaku) |

Acuan: UU 27/2022 Pelindungan Data Pribadi; Perpres 95/2018 SPBE; Perpres 39/2019 Satu Data Indonesia;
Perpres 82/2023 Percepatan Transformasi Digital dan Keterpaduan Layanan Digital Nasional.

## 10. Peta jalan

| Fase | Cakupan | Isi |
|---|---|---|
| 0 | 5 RT Sepinggan Baru (sudah) | RT 44, 46, 47, 56, 64: iuran, data warga, surat, posyandu, multi-RT, dasbor pemkot, Tanya Data (2026) |
| 1 | 1 kelurahan | Percontohan Sepinggan Baru: semua RT, batas RT disahkan, lapor tamu, aduan |
| 2 | 1 kecamatan | Layanan kelurahan (TTE + QR), aduan sampai dinas, pelatihan berjenjang |
| 3 | 1 kota (1.784 RT) | Pertukaran data antar-OPD, peta tematik, arus kota, peringatan dini banjir |
| 4 | Kaltim | Replikasi ke kota/kabupaten tetangga, termasuk penyangga IKN |

Durasi tiap fase ditentukan bersama mitra setelah percontohan memberi angka nyata.

## 11. Risiko dan jawabannya

| Risiko | Jawaban |
|---|---|
| Ketua RT tidak semua akrab dengan aplikasi | Kanal WhatsApp, pendamping per kelurahan, tugas inti ≤ 3 ketukan |
| Data cepat basi | Data dipakai bulanan (iuran, surat, posyandu) sehingga terus dirawat |
| Kebocoran data pribadi | Akses bertingkat, log baca yang bisa dilihat warga, enkripsi, uji keamanan berkala |
| Bergantung satu orang/vendor | Kode & data milik pemda, dokumentasi terbuka, standar interoperabilitas SPBE |

## 12. Pertanyaan terbuka (untuk mitra)

- Siapa pemilik sistem: Diskominfo, Bappeda, atau unit lain? Di server siapa?
- Status ketua RT: apakah mengisi data jadi bagian tugas resmi (SK/insentif)?
- Jalur resmi akses DKB/DTSEN dan daftar penerima bansos untuk verifikasi desil.
- Kesediaan pengelola bandara/pelabuhan/operator berbagi rekap arus agregat.
- Integrasi dengan SP4N-LAPOR! dan aplikasi pemkot yang sudah ada (hindari kanal ganda).

## 13. Sumber

- Batas kecamatan/kelurahan & jumlah RT (1.784, 34 kelurahan): Portal Satu Data Balikpapan (Sekretariat Daerah; Bappeda).
- Estonia X-Road (2001), prinsip once-only: e-estonia.com/service/interoperability-services; x-road.global/once-only-principle.
- Amsterdam Crowd Monitoring: algoritmes.overheid.nl (register algoritma pemerintah Belanda); ITU; Euronews (2021).
- BPS Mobile Positioning Data: bps.go.id (sejak 2016; Statistik Wisatawan Nusantara 2025, terbit 30 Apr 2026).
- Riwayat fitur: migrasi basis data repo `sepingganbaru-rt` (Feb–Nov 2026).
