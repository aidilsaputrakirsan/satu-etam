// Katalog fitur Satu Etam. Satu sumber untuk slide (RasiFitur.vue) dan KONSEP.md.
// status: 'ada' = sudah jalan di repo sepingganbaru-rt · 'demo' = sudah ada dengan data contoh · 'usul' = usulan
export const KLASTER = [
  {
    kode: 'rt', nama: 'Rumah tangga RT', inti: true,
    fitur: [
      ['Data rumah & warga (pemilik, pengontrak, KTP/KK)', 'ada'],
      ['Iuran, bukti bayar, kwitansi, laporan kas', 'ada'],
      ['Surat pengantar bernomor + agenda surat', 'ada'],
      ['Pendataan kendaraan & fasum', 'ada'],
      ['Laporan bulanan ketua RT ke kelurahan', 'ada'],
      ['Lapor tamu 1×24 jam dari ponsel', 'usul'],
      ['Jadwal ronda & kerja bakti', 'usul'],
    ],
  },
  {
    kode: 'peta', nama: 'Peta & wilayah',
    fitur: [
      ['Batas kecamatan/kelurahan resmi di peta', 'ada'],
      ['Titik koordinat setiap rumah (geotag)', 'demo'],
      ['Batas RT ditelusuri GPS + disahkan lurah', 'usul'],
      ['Peta tematik: desil, stunting, RTLH, bansos', 'demo'],
      ['Citra satelit / drone per kelurahan', 'usul'],
      ['Lapisan rawan banjir & longsor', 'usul'],
      ['Kembaran digital kota (3D)', 'usul'],
    ],
  },
  {
    kode: 'duduk', nama: 'Kependudukan',
    fitur: [
      ['Demografi per RT (umur, pendidikan, disabilitas)', 'ada'],
      ['Pembanding data resmi DKB Disdukcapil', 'ada'],
      ['Lapor lahir, wafat, pindah-datang lewat RT', 'usul'],
      ['Verifikasi NIK / Identitas Kependudukan Digital', 'usul'],
      ['Deteksi data ganda antar-RT', 'usul'],
    ],
  },
  {
    kode: 'sosial', nama: 'Sosial & kesehatan',
    fitur: [
      ['Posyandu: ukur balita, status stunting', 'ada'],
      ['Ketepatan bansos: desil vs penerima', 'demo'],
      ['Sasaran program: balita, lansia, disabilitas', 'demo'],
      ['Jumantik: laporan jentik & fogging DBD', 'usul'],
      ['Kunjungan rumah kader + catatan tindak lanjut', 'usul'],
    ],
  },
  {
    kode: 'layan', nama: 'Layanan kelurahan',
    fitur: [
      ['Surat keterangan dengan tanda tangan elektronik', 'usul'],
      ['QR cek keaslian surat', 'usul'],
      ['Antrean & janji temu kelurahan', 'usul'],
      ['Izin keramaian & domisili usaha', 'usul'],
    ],
  },
  {
    kode: 'aduan', nama: 'Aduan & partisipasi',
    fitur: [
      ['Aduan berfoto + titik peta, jejak sampai selesai', 'usul'],
      ['Terhubung ke SP4N-LAPOR!', 'usul'],
      ['Usulan musrenbang dari RT', 'usul'],
      ['Jajak pendapat warga', 'usul'],
      ['Papan info RT', 'ada'],
    ],
  },
  {
    kode: 'aman', nama: 'Keamanan & bencana',
    fitur: [
      ['Tombol darurat ke ketua RT & posko', 'usul'],
      ['Sensor tinggi air → peringatan banjir per RT', 'usul'],
      ['Peta titik kumpul & jalur evakuasi', 'usul'],
      ['Pendataan cepat warga terdampak', 'usul'],
    ],
  },
  {
    kode: 'arus', nama: 'Arus kota',
    fitur: [
      ['Arus keluar-masuk di bandara, pelabuhan, terminal, tol', 'usul'],
      ['Penghitung orang tanpa mengenali wajah', 'usul'],
      ['Data posisi ponsel (agregat, lewat operator/BPS)', 'usul'],
      ['Kepadatan acara & ruang publik', 'usul'],
    ],
  },
  {
    kode: 'ekonomi', nama: 'Ekonomi warga',
    fitur: [
      ['Katalog UMKM per RT', 'usul'],
      ['Bank sampah & jadwal angkut', 'usul'],
      ['Pengingat PBB & retribusi', 'usul'],
      ['Harga bahan pokok pasar', 'usul'],
    ],
  },
  {
    kode: 'data', nama: 'Data & AI',
    fitur: [
      ['Ruang Dinas: 24 OPD, 91 indikator', 'ada'],
      ['Tanya Data: 8 analisis, jawaban + sumber', 'ada'],
      ['Tanya dalam bahasa sehari-hari (LLM, data tetap di server)', 'usul'],
      ['Baca foto KTP/KK otomatis', 'usul'],
      ['Peringatan dini: anomali & tren memburuk', 'usul'],
      ['Ringkasan laporan otomatis untuk pimpinan', 'usul'],
    ],
  },
]

export const STATUS = {
  ada: { label: 'sudah jalan', warna: '#0b7a6e' },
  demo: { label: 'ada, data contoh', warna: '#a86b00' },
  usul: { label: 'usulan', warna: '#1f62d6' },
}
