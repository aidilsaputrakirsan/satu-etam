---
theme: default
title: Satu Etam — dari satu RT ke satu kota
info: Konsep pemerintahan digital berbasis RT untuk Kota Balikpapan — CV Cemerlang Sukses Perkasa (DRAF konsep)
colorSchema: light
favicon: /favicon.svg
aspectRatio: 16/9
canvasWidth: 1280
fonts:
  sans: Plus Jakarta Sans
  mono: JetBrains Mono
  weights: '400,500,600,700,800'
  italic: true
transition: fade
drawings:
  persist: false
layout: cover
class: sampul
---

<div class="sampul-isi">
<div>
<img src="/logo-satuetam.png" alt="Logo Satu Etam" class="logo-sampul">
<p class="mono redup" style="font-size:16px">[Nama acara] · [Mitra] · [Tanggal]</p>

# Satu <span class="aksen">Etam</span>. <span class="biru">Dari satu RT ke satu kota.</span>

<p class="redup" style="font-size:23px;max-width:600px;margin-top:18px">Konsep pemerintahan digital Balikpapan yang dimulai dari pintu terdekat warga: ketua RT.</p>
<p class="mono samar" style="font-size:14px;margin-top:26px">etam (bahasa Kutai/Banjar) = kita</p>
</div>
<SampulEtam />
</div>

<div class="meta">
<div>
<p><b>CV Cemerlang Sukses Perkasa</b></p>
<p class="redup">Pengembang Satu Etam</p>
</div>
<div style="text-align:right">
<p class="redup mono" style="font-size:14px">draf konsep</p>
</div>
</div>

<!--
DRAF KONSEP. Audiens, acara, dan durasi belum ditentukan — sesuaikan placeholder di atas.
Pembuka: gambar di kanan adalah batas resmi enam kecamatan Balikpapan. Titik-titiknya adalah 34 kelurahan,
dan semuanya menarik garis ke satu simpul. Itu inti hari ini: banyak pintu, satu data.
"Etam" artinya "kita". Sistem ini milik kita, bukan milik satu dinas.
-->

---
layout: center
class: malam
---

<p class="label-kolom" style="margin-bottom:18px">tujuan</p>

# Pemerintahan digital artinya <span class="biru">data warga cukup diisi sekali</span>, dipakai bersama, dan jejaknya bisa dilihat warga.

<p class="redup" style="font-size:21px;max-width:900px;margin-top:26px">Teknologi informasi, data, dan kolaborasi antar-instansi, supaya layanan publik <b>cepat</b>, <b>transparan</b>, dan <b>berorientasi pada masyarakat</b>.</p>

<!--
Ini definisi yang kita pegang. Tiga kata di akhir nanti kita ukur satu per satu.
Bedanya dengan "aplikasi pemerintah" biasa: tujuan kita bukan memindahkan formulir ke layar,
tetapi menghapus formulir yang tidak perlu diisi ulang.
-->

---
bagian: Masalah
clicks: 2
---

# Hari ini, data yang sama <span class="biru">diminta berulang kali</span>

<div style="margin-top:30px">
<SekaliIsi />
</div>

<!--
[klik 1] Satu warga, enam loket. Tiap loket meminta fotokopi KK yang sama, dan tiap loket menyimpan salinannya sendiri.
Akibatnya data cepat berbeda-beda dan tidak ada yang tahu mana yang terbaru.
[klik 2] Pola Satu Etam: data diisi sekali di tingkat paling dekat (RT), diperiksa ketua RT yang mengenal warganya,
lalu instansi lain MEMINTA data itu lewat satu jalur, dengan izin dan tercatat. Bukan menyalin database.
-->

---
bagian: Asal-usul
clicks: 4
---

# Satu Etam <span class="biru">tidak dimulai dari nol</span>

<div style="margin-top:56px">
<JejakTumbuh />
</div>

<p class="sumber">Tanggal = riwayat migrasi basis data aplikasi Satu Etam (repo sepingganbaru-rt), 2026.</p>

<!--
[klik 1] Februari: awalnya hanya iuran RT 44 Sepinggan Baru, 142 rumah. Mei: data warga, KTP/KK.
[klik 2] Juni–Juli: kebutuhan ketua RT masuk (surat, posyandu), lalu satu aplikasi bisa dipakai banyak RT.
Sekarang dipakai lima RT di Sepinggan Baru: 44, 46, 47, 56, 64. Setiap RT tercatat lengkap dengan kecamatan & kelurahannya.
[klik 3] Oktober: dasbor wali kota dengan data Satu Data Balikpapan (24 OPD, 91 indikator), tanpa data pribadi warga. Tanya Data.
[klik 4] November: peta rumah (masih data demo). Panah biru: yang kita bahas hari ini.
Pesan: konsep ini tumbuh dari kebutuhan nyata di lapangan, bukan dari brosur.
-->

---
bagian: Skala
clicks: 2
---

# 5 RT sudah jalan, <span class="biru">1.784 RT menunggu</span>

<div style="margin-top:34px">
<SeribuRt />
</div>

<p class="sumber">Jumlah RT per kelurahan: Bappeda Kota Balikpapan via Portal Satu Data Balikpapan (tahun data tidak dicantumkan di dataset).</p>

<!--
[klik 1] Lima titik hijau: RT 44, 46, 47, 56, dan 64 di Kelurahan Sepinggan Baru yang sudah memakai Satu Etam.
[klik 2] 1.784 titik = semua RT di Balikpapan. Kerja kita bukan membangun 1.784 sistem, tetapi membuat
satu pola yang cukup sederhana sehingga ketua RT mana pun bisa memakainya.
-->

---
bagian: Ukuran keberhasilan
---

# Tiga kata di tujuan tadi harus <span class="biru">bisa diukur</span>

<div style="margin-top:36px">
<div class="baris" v-click>
<span class="no">01</span>
<span class="nama">Cepat</span>
<span class="ket">Setiap layanan punya batas waktu yang tertulis. Sistem mencatat jam masuk dan jam selesai, bukan perkiraan.</span>
</div>
<div class="baris" v-click>
<span class="no">02</span>
<span class="nama">Transparan</span>
<span class="ket">Setiap permohonan dan aduan punya jejak yang bisa dibuka pemohonnya sendiri: sedang di meja siapa, sejak kapan.</span>
</div>
<div class="baris" v-click>
<span class="no">03</span>
<span class="nama">Berorientasi pada masyarakat</span>
<span class="ket">Pintu pertama selalu yang terdekat: ketua RT, WhatsApp, atau kios kelurahan. Warga tidak perlu tahu dinas mana yang berwenang.</span>
</div>
</div>

<!--
Ini cara kita nanti menilai berhasil atau tidak. Kalau sebuah fitur tidak membuat salah satu dari tiga angka ini membaik,
fitur itu tidak diprioritaskan.
-->

---
bagian: Arsitektur
clicks: 5
---

# Satu permintaan surat, <span class="biru">melewati empat lapis</span>

<div style="margin-top:22px">
<PerjalananSurat />
</div>

<!--
Empat lapis dijelaskan lewat satu cerita, bukan daftar istilah.
Baris paling atas = pintu yang dipakai warga; paling bawah = fondasi keamanan.
[klik 1] Warga minta surat domisili lewat WhatsApp.
[klik 2] Modul surat menerima. Modul tidak menyimpan data sendiri.
[klik 3] Data KK diambil dari data warga RT yang sudah ada. Setiap pengambilan tercatat dan bisa dilihat warganya.
  Pola ini meniru Estonia (X-Road, sejak 2001): instansi saling meminta data lewat satu jalur, tidak menyalin database.
[klik 4] Identitas dicek, ketua RT menandatangani secara elektronik.
[klik 5] Surat ber-QR kembali ke WhatsApp. Warga tidak mengisi formulir, tidak membawa fotokopi.
Catatan: Balikpapan tidak memakai RW, jadi alurnya langsung RT → kelurahan.
-->

---
layout: center
class: malam
---

<p class="label-kolom" style="margin-bottom:18px">peta</p>

# Setiap RT punya <span class="biru">batas</span>. Setiap rumah punya <span class="biru">titik</span>.

<p class="redup" style="font-size:21px;max-width:860px;margin-top:26px">Selama batas RT hanya ada di ingatan ketua RT, data wilayah tidak bisa dijumlahkan dengan jujur.</p>

<!--
Transisi ke bagian peta. Pertanyaan pancingan: "RT Bapak/Ibu batasnya dari mana sampai mana?"
Biasanya jawabannya "dari pos ronda sampai pohon mangga". Itu yang mau kita ubah jadi koordinat.
-->

---
bagian: Peta
clicks: 3
---

# Batas RT ditelusuri ponsel, <span class="biru">disahkan lurah</span>

<div style="margin-top:30px">
<TelusurBatas />
</div>

<!--
[klik 1] Ketua RT berjalan menyusuri batas. Ponsel mencatat titik sudut setiap belokan (lintang, bujur).
Tidak perlu alat ukur mahal; akurasi GPS ponsel cukup untuk batas administratif RT.
[klik 2] Bagian arsir merah: beririsan dengan RT tetangga. Sistem tidak memutuskan; dua ketua RT yang sepakat di peta.
[klik 3] Lurah mengesahkan. Luas dan keliling dihitung otomatis. Setiap perubahan batas punya riwayat.
-->

---
bagian: Peta
clicks: 4
---

# Pilih wilayahnya, <span class="biru">peta terbang ke rumahnya</span>

<div style="margin-top:18px">
<PetaWilayah />
</div>

<!--
PETA INTERAKTIF. Bisa dijalankan dengan klik (→) atau dipilih langsung di atas peta / klik wilayahnya.
[klik 1] Balikpapan Selatan. [klik 2] Kelurahan Sepinggan Baru. Batas kecamatan & kelurahan ini data resmi Satu Data Balikpapan.
[klik 3] RT 44 Sepinggan Pratama: batas asli 30 titik (ditelusuri dari peta pengurus RT), ±4,96 ha, keliling ±880 m.
  Garis putus-putus = pemisah Blok G (kiri) dan Blok H (kanan). Atap Blok G bisa diklik.
[klik 4] Rumah G12/6: kamera terbang ke atapnya, kartu rumah = nomor + koordinat + citra atap. Tanpa nama/kontak/status.
Tombol "satelit" memuat citra Esri (butuh internet). Coba pilih rumah Blok H: titiknya belum ditandai (citra masih lahan kosong).
JUJUR KE AUDIENS: pencocokan nomor ke atap masih perkiraan; dikunci setelah ketua RT menandai rumah patokan.
Untuk data asli: foto diambil ketua RT dengan izin pemilik, dan akses kartu rumah dibatasi sesuai UU PDP.
-->

---
bagian: Fitur
clicks: 10
---

# Semua fitur <span class="biru">tumbuh dari data rumah dan warga</span>

<div style="margin-top:18px">
<RasiFitur />
</div>

<!--
Bisa diklik satu per satu (→) atau arahkan kursor ke klaster.
Warna titik: hijau = sudah jalan di aplikasi sekarang, kuning = sudah ada dengan data contoh, biru = usulan.
Tekankan: inti di tengah sudah jalan. Semua klaster lain memakai data yang sama, tidak membuat pendataan baru.
[klik 1] inti RT · [2] peta · [3] kependudukan · [4] sosial & kesehatan · [5] layanan kelurahan · [6] aduan
[7] keamanan & bencana · [8] arus kota · [9] ekonomi warga · [10] data & AI
-->

---
bagian: Contoh alur
clicks: 6
---

# Satu aduan, <span class="biru">satu jejak yang bisa dilihat semua orang</span>

<div style="margin-top:34px">
<AlurAduan />
</div>

<!--
Contoh paling mudah dirasakan warga: jalan berlubang.
[klik 1] Warga memotret, titik terisi otomatis. [2] Ketua RT memastikan (dia yang tahu lokasi itu).
[3] Kelurahan meneruskan ke dinas yang tepat. [4] Dinas menjadwalkan, batas waktu terlihat.
[5] Tidak bisa ditutup tanpa foto sesudah. [6] Warga menilai, dan nilainya masuk rapor dinas.
Batas waktu di garis adalah USULAN untuk dibahas, bukan aturan yang sudah ada.
Kelak terhubung ke SP4N-LAPOR! supaya tidak ada dua kanal aduan nasional.
-->

---
bagian: Data & AI
clicks: 3
---

# Bertanya dengan bahasa biasa, <span class="biru">jawabannya bersumber</span>

<div style="margin-top:30px">
<TanyaData />
</div>

<!--
[klik 1] Pertanyaan diketik apa adanya.
[klik 2] Sistem menampilkan langkah yang BENAR-BENAR dijalankan: analisis mana yang dipilih, cakupan akun, rumusnya.
Versi sekarang (Tanya Data tahap A) berbasis kata kunci, tanpa AI; data tidak keluar server.
[klik 3] Jawaban + sumber + jam hitung. ANGKA DI SLIDE INI CONTOH.
Tahap berikutnya: model bahasa hanya untuk MEMAHAMI pertanyaan; hitungannya tetap kode yang bisa diperiksa.
-->

---
layout: center
class: malam
---

<p class="label-kolom" style="margin-bottom:18px">arus kota</p>

# Kota perlu tahu <span class="biru">arus orang</span>, bukan menguntit orang.

<p class="redup" style="font-size:21px;max-width:880px;margin-top:26px">Berapa yang datang dan pergi, dari mana, kapan paling padat: cukup untuk merencanakan transportasi, keamanan, dan ekonomi.</p>

<!--
Ini menjawab ide "sensor orang keluar-masuk kota". Idenya bagus, tapi harus dibingkai dengan benar:
pemkot tidak berwenang (dan tidak perlu) tahu NAMA siapa yang keluar kota. Yang dibutuhkan adalah angka arus.
-->

---
bagian: Arus kota
clicks: 4
---

# Lima pintu kota, <span class="biru">dihitung tanpa mengenali wajah</span>

<div style="margin-top:26px">
<ArusKota />
</div>

<p class="sumber">BPS: Mobile Positioning Data untuk statistik wisatawan sejak 2016 (bps.go.id). Amsterdam: Crowd Monitoring System, register algoritma pemerintah Belanda (algoritmes.overheid.nl). UU No. 27/2022 tentang Pelindungan Data Pribadi.</p>

<!--
[klik 1] Lima pintu: bandara, pelabuhan Semayang, penyeberangan Kariangau, terminal, tol. Posisi di peta perkiraan.
Hijau masuk, biru keluar. Arusnya ilustrasi.
[klik 2] Tiga cara menghitung yang sudah dipakai di tempat lain: sensor di gerbang (Amsterdam), data ponsel agregat (BPS bersama operator), rekap manifes.
[klik 3] Garis merah: nama tidak pernah menyeberang ke pemkot. Pemkot menerima angka.
[klik 4] Satu-satunya jalur yang memuat nama: lapor tamu dan pindah-datang lewat RT, karena warga sendiri yang melapor.
-->

---
bagian: Belajar dari kota lain
---

# Yang kita tiru <span class="biru">sudah teruji di tempat lain</span>

<div style="margin-top:34px">
<div class="baris" v-click>
<span class="no">EE</span>
<span class="nama">Estonia · X-Road</span>
<span class="ket">Sejak 2001, instansi bertukar data lewat satu lapisan yang aman dan tercatat. Warga cukup memberi data sekali (once-only).</span>
</div>
<div class="baris" v-click>
<span class="no">NL</span>
<span class="nama">Amsterdam · pemantauan keramaian</span>
<span class="ket">Kamera dipasang tinggi dan sensor radar diuji supaya orang tidak dikenali. Kota menerima angka agregat, dan setiap sensor diberi tanda di lokasi.</span>
</div>
<div class="baris" v-click>
<span class="no">ID</span>
<span class="nama">BPS · data posisi ponsel</span>
<span class="ket">Sejak 2016 BPS bekerja sama dengan operator seluler untuk statistik wisatawan. Contoh dalam negeri: arus orang bisa dihitung tanpa daftar nama.</span>
</div>
</div>

<p class="sumber">e-estonia.com (X-Road); x-road.global (once-only principle); algoritmes.overheid.nl & ITU (Amsterdam); bps.go.id (Mobile Positioning Data, Statistik Wisatawan Nusantara 2025).</p>

<!--
Tiga contoh, tiga pelajaran: (1) data dipertukarkan, bukan disalin; (2) sensor kota dirancang supaya tidak mengenali orang,
dan warga diberi tahu di mana sensornya; (3) di Indonesia sendiri sudah ada preseden resmi.
-->

---
bagian: Tata kelola
---

# Makin tinggi jabatan, <span class="biru">makin agregat datanya</span>

<div style="margin-top:28px">
<div class="baris" style="grid-template-columns:64px 260px 1fr" v-click>
<span class="no">01</span>
<span class="nama">Warga</span>
<span class="ket">Data dirinya sendiri, plus siapa saja yang pernah membukanya.</span>
</div>
<div class="baris" style="grid-template-columns:64px 260px 1fr" v-click>
<span class="no">02</span>
<span class="nama">Ketua RT</span>
<span class="ket">Warga di RT-nya. Bendahara tidak melihat KTP/KK (sudah berlaku di aplikasi sekarang).</span>
</div>
<div class="baris" style="grid-template-columns:64px 260px 1fr" v-click>
<span class="no">03</span>
<span class="nama">Lurah · Camat</span>
<span class="ket">Angka per RT, dan kasus yang memang diteruskan kepadanya (aduan, surat).</span>
</div>
<div class="baris" style="grid-template-columns:64px 260px 1fr" v-click>
<span class="no">04</span>
<span class="nama">Dinas</span>
<span class="ket">Sesuai urusannya saja, misalnya Dinas Sosial melihat desil, bukan riwayat iuran.</span>
</div>
<div class="baris" style="grid-template-columns:64px 260px 1fr" v-click>
<span class="no">05</span>
<span class="nama">Wali Kota</span>
<span class="ket">Agregat lintas wilayah, tanpa data pribadi dan tanpa keuangan internal RT (sudah berlaku).</span>
</div>
</div>

<p class="sumber">Acuan: UU 27/2022 Pelindungan Data Pribadi · Perpres 95/2018 SPBE · Perpres 39/2019 Satu Data Indonesia · Perpres 82/2023 Percepatan Transformasi Digital dan Keterpaduan Layanan Digital Nasional.</p>

<!--
Prinsip: kebutuhan menentukan akses, bukan jabatan. Dua baris (ketua RT dan wali kota) sudah dijalankan di aplikasi sekarang,
jadi ini bukan janji di atas kertas.
-->

---
bagian: Peta jalan
clicks: 4
---

# Tumbuh <span class="biru">satu lingkar wilayah</span> setiap fase

<div style="margin-top:26px">
<PetaJalan />
</div>

<!--
Fase 0 sudah selesai: lima RT Sepinggan Baru. [klik 1] Percontohan satu kelurahan penuh (Sepinggan Baru), karena lima RT di sana sudah memakai.
[klik 2] Satu kecamatan, layanan kelurahan. [klik 3] Satu kota. [klik 4] Replikasi.
Durasi tiap fase sengaja tidak ditulis: ditentukan bersama mitra, setelah percontohan memberi angka nyata.
-->

---
bagian: Risiko
---

# Empat risiko terbesar, <span class="biru">dan jawabannya</span>

<div style="margin-top:30px">
<div class="baris" style="grid-template-columns:1fr 1fr" v-click>
<span class="nama">Ketua RT tidak semuanya akrab dengan aplikasi</span>
<span class="ket">Kanal WhatsApp, pendamping per kelurahan, dan tugas inti cukup tiga ketukan.</span>
</div>
<div class="baris" style="grid-template-columns:1fr 1fr" v-click>
<span class="nama">Data cepat basi</span>
<span class="ket">Data dipakai setiap bulan (iuran, surat, posyandu). Data yang dipakai akan dirawat.</span>
</div>
<div class="baris" style="grid-template-columns:1fr 1fr" v-click>
<span class="nama">Kebocoran data pribadi</span>
<span class="ket">Akses bertingkat, log pembacaan yang bisa dilihat warga, enkripsi, uji keamanan berkala.</span>
</div>
<div class="baris" style="grid-template-columns:1fr 1fr" v-click>
<span class="nama">Bergantung pada satu orang atau vendor</span>
<span class="ket">Kode dan data milik pemda, dokumentasi terbuka, standar interoperabilitas SPBE.</span>
</div>
</div>

<!--
Sebut risiko sebelum audiens menyebutnya. Risiko paling besar biasanya bukan teknologi, tetapi adopsi di RT.
-->

---
bagian: Langkah berikutnya
---

# Untuk mulai, <span class="biru">yang dibutuhkan tiga hal</span>

<div style="margin-top:36px">
<div class="baris" v-click>
<span class="no">01</span>
<span class="nama">Keputusan percontohan</span>
<span class="ket">Satu kelurahan, dengan SK atau surat dukungan dari pemkot.</span>
</div>
<div class="baris" v-click>
<span class="no">02</span>
<span class="nama">Akses data rujukan</span>
<span class="ket">Batas wilayah, data kependudukan agregat (DKB), dan daftar penerima program, lewat jalur resmi.</span>
</div>
<div class="baris" v-click>
<span class="no">03</span>
<span class="nama">Tim kecil yang tetap</span>
<span class="ket">Perwakilan Diskominfo, kelurahan, dan pengembang, ditambah server di lingkungan pemda.</span>
</div>
</div>

<!--
Sesuaikan dengan audiens. Jika audiensnya pemkot: minta keputusan percontohan. Jika kampus/mitra: tawarkan kolaborasi riset.
-->

---
layout: center
class: malam
---

<div style="text-align:center">
<img src="/logo-satuetam.png" alt="Logo Satu Etam" class="logo-penutup">

# Satu Etam: <span class="biru">dimulai dari RT, untuk kita semua.</span>

<p class="redup" style="font-size:21px;margin-top:22px"><b style="color:#10131a">CV Cemerlang Sukses Perkasa</b> · pengembang Satu Etam</p>
<p class="mono samar" style="font-size:14px;margin-top:8px">diskusi & pertanyaan</p>
</div>

<!--
Tutup dengan pertanyaan balik: "RT mana yang mau jadi percontohan berikutnya?"
-->
