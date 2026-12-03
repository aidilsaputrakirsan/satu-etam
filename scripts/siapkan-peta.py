"""
Siapkan data peta untuk slide: GeoJSON batas kecamatan & kelurahan Balikpapan (Portal Satu Data
Balikpapan, diproses di repo sepingganbaru-rt) -> path SVG terproyeksi Web Mercator.

Satuan = piksel dunia pada zoom 16 (1 satuan ~ 2,39 m di Balikpapan), sehingga ubin satelit
(XYZ) bisa ditaruh lurus tanpa distorsi.

RT contoh + titik rumah DIBANGKITKAN (benih tetap) di dalam Kel. Sepinggan Baru. Ini ilustrasi,
BUKAN batas RT atau rumah sebenarnya.

Jalankan: python3 -I scripts/siapkan-peta.py ~/Projects/sepingganbaru-rt/public/geo
Hasil:    data/wilayah.json
"""
import json, math, random, sys, os

Z = 16
S = 256 * 2 ** Z
# titik asal lokal (kelipatan 256 = sudut ubin zoom 16) supaya angka di JSON pendek
X0, Y0 = 13828352, 8435712


def proyeksi(lon, lat):
    x = (lon + 180) / 360 * S
    phi = math.radians(lat)
    y = (1 - math.log(math.tan(math.pi / 4 + phi / 2)) / math.pi) / 2 * S
    return x - X0, y - Y0


def balik(x, y):
    x, y = x + X0, y + Y0
    lon = x / S * 360 - 180
    n = math.pi - 2 * math.pi * y / S
    lat = math.degrees(math.atan(math.sinh(n)))
    return lon, lat


def dp(titik, tol):
    """Douglas-Peucker."""
    if len(titik) < 3:
        return titik
    (x1, y1), (x2, y2) = titik[0], titik[-1]
    dx, dy = x2 - x1, y2 - y1
    L = math.hypot(dx, dy) or 1e-9
    jauh, idx = 0, 0
    for i in range(1, len(titik) - 1):
        x, y = titik[i]
        d = abs(dy * x - dx * y + x2 * y1 - y2 * x1) / L
        if d > jauh:
            jauh, idx = d, i
    if jauh > tol:
        return dp(titik[: idx + 1], tol)[:-1] + dp(titik[idx:], tol)
    return [titik[0], titik[-1]]


def cincin(geom):
    if geom['type'] == 'Polygon':
        polys = [geom['coordinates']]
    else:
        polys = geom['coordinates']
    return [p[0] for p in polys]  # hanya cincin luar


def olah(fitur, tol):
    hasil = []
    for f in fitur:
        p = f['properties']
        rings, semua = [], []
        for r in cincin(f['geometry']):
            pts = [proyeksi(lon, lat) for lon, lat in r]
            # cincin tertutup: pecah dua supaya ujung-ujungnya tidak sama (DP butuh ruas bukan titik)
            h = len(pts) // 2
            pts = dp(pts[: h + 1], tol)[:-1] + dp(pts[h:], tol)
            if len(pts) < 4:
                continue
            rings.append(pts)
            semua += pts
        d = ' '.join('M' + ' L'.join(f'{x:.1f} {y:.1f}' for x, y in r) + 'Z' for r in rings)
        xs, ys = [q[0] for q in semua], [q[1] for q in semua]
        # titik label: pusat massa cincin terbesar
        besar = max(rings, key=luas)
        cx, cy = pusat(besar)
        hasil.append({
            'code': p['code'], 'nama': p['nama'],
            'induk': p.get('district_code'),
            'd': d, 'cx': round(cx, 1), 'cy': round(cy, 1),
            'bbox': [round(min(xs), 1), round(min(ys), 1), round(max(xs), 1), round(max(ys), 1)],
            'rings': rings,
        })
    return hasil


def luas(r):
    return abs(sum(r[i][0] * r[i + 1][1] - r[i + 1][0] * r[i][1] for i in range(len(r) - 1))) / 2


def pusat(r):
    A = cx = cy = 0
    for i in range(len(r) - 1):
        c = r[i][0] * r[i + 1][1] - r[i + 1][0] * r[i][1]
        A += c; cx += (r[i][0] + r[i + 1][0]) * c; cy += (r[i][1] + r[i + 1][1]) * c
    A /= 2
    return cx / (6 * A), cy / (6 * A)


def di_dalam(x, y, r):
    ada = False
    for i in range(len(r) - 1):
        (x1, y1), (x2, y2) = r[i], r[i + 1]
        if (y1 > y) != (y2 > y) and x < (x2 - x1) * (y - y1) / (y2 - y1) + x1:
            ada = not ada
    return ada


def main(folder):
    kec = json.load(open(os.path.join(folder, 'balikpapan-kecamatan.geojson')))['features']
    kel = json.load(open(os.path.join(folder, 'balikpapan-kelurahan.geojson')))['features']
    K = olah(kec, 2.0)
    L = olah(kel, 1.2)

    # ---- RT contoh di Sepinggan Baru ----
    spb = next(k for k in L if k['code'] == '6471051008')
    ring = max(spb['rings'], key=luas)
    rnd = random.Random(44)
    # cari titik dalam poligon dekat pusat
    cx, cy = spb['cx'], spb['cy']
    while not di_dalam(cx, cy, ring):
        cx += rnd.uniform(-20, 20); cy += rnd.uniform(-20, 20)
    m_per = 156543.03392 * math.cos(math.radians(balik(cx, cy)[1])) / 2 ** Z
    sudut = math.radians(-14)

    def putar(u, v):  # koordinat lokal (satuan) -> dunia
        return (cx + u * math.cos(sudut) - v * math.sin(sudut),
                cy + u * math.sin(sudut) + v * math.cos(sudut))

    # batas RT: segi tak beraturan ~ 260 x 190 m
    lokal = [(-58, -44), (-8, -50), (40, -46), (60, -18), (55, 22), (30, 44), (-20, 42), (-52, 30), (-62, -6)]
    batas = [putar(u, v) for u, v in lokal]
    batas.append(batas[0])

    # RT tetangga (garis saja) — berbagi sisi dengan RT contoh
    tetangga = []
    geser = [((-8, -50), (40, -46), (44, -100), (-6, -104)),
             ((60, -18), (55, 22), (112, 26), (116, -16)),
             ((-20, 42), (30, 44), (34, 96), (-24, 94)),
             ((-52, 30), (-62, -6), (-118, -10), (-110, 34))]
    for nomor, g in zip(['43', '45', '46', '47'], geser):
        pts = [putar(u, v) for u, v in g]
        pts.append(pts[0])
        tetangga.append({'nomor': nomor, 'd': 'M' + ' L'.join(f'{x:.1f} {y:.1f}' for x, y in pts) + 'Z',
                         'cx': round(sum(p[0] for p in pts[:-1]) / 4, 1), 'cy': round(sum(p[1] for p in pts[:-1]) / 4, 1)})

    # gang (jalan lingkungan) & rumah
    gang_v = [-34, -12, 10, 32]
    gang = []
    for i, v in enumerate(gang_v):
        a, b = putar(-70, v), putar(70, v)
        gang.append({'nama': ['Gg. Mawar', 'Gg. Melati', 'Gg. Kenanga', 'Gg. Anggrek'][i],
                     'd': f'M{a[0]:.1f} {a[1]:.1f} L{b[0]:.1f} {b[1]:.1f}'})
    a, b = putar(-2, -60), putar(-2, 60)
    gang.append({'nama': 'Jl. Utama', 'd': f'M{a[0]:.1f} {a[1]:.1f} L{b[0]:.1f} {b[1]:.1f}', 'utama': True})

    lokal_ring = [(u, v) for u, v in lokal] + [lokal[0]]
    rumah = []
    blok = 'ABCD'
    kategori_foto = {
        'gubuk': ['gubuk-bambu-1.jpg', 'gubuk-bambu-2.jpg'],
        'kayu': ['kayu-1.jpg', 'kayu-2.jpg', 'kayu-3.jpg'],
        'sederhana': ['sederhana-1.jpg', 'sederhana-2.jpg', 'sederhana-3.jpg'],
        'menengah': ['menengah-1.jpg', 'menengah-2.jpg', 'menengah-3.jpg', 'menengah-4.jpg'],
        'mampu': ['mampu-1.jpg', 'mampu-2.jpg', 'mampu-3.jpg'],
        'kosong': ['kosong-1.jpg'],
    }
    for bi, v in enumerate(gang_v):
        nomor = 0
        for sisi in (-1, 1):
            for u in range(-60, 61, 5):
                if abs(u + 2) < 5:  # jalan utama
                    continue
                vv = v + sisi * 4.2
                if not di_dalam(u, vv, lokal_ring) or not di_dalam(u + 2, vv + sisi * 3, lokal_ring):
                    continue
                if rnd.random() < 0.1:  # kavling kosong / kebun
                    continue
                nomor += 1
                x, y = putar(u, vv)
                kosong = rnd.random() < 0.07
                desil = min(10, max(1, int(rnd.triangular(1, 10, 6))))
                if kosong:
                    kat = 'kosong'
                elif desil <= 2 and rnd.random() < 0.35:
                    kat = rnd.choice(['gubuk', 'kayu'])
                elif desil <= 4:
                    kat = 'sederhana'
                elif desil >= 8:
                    kat = 'mampu'
                else:
                    kat = 'menengah'
                lon, lat = balik(x, y)
                rumah.append({
                    'no': f'{blok[bi]}/{nomor}', 'x': round(x, 2), 'y': round(y, 2),
                    'lat': round(lat, 5), 'lon': round(lon, 5),
                    'gang': gang[bi]['nama'],
                    'kosong': kosong, 'desil': None if kosong else desil,
                    'jiwa': 0 if kosong else rnd.choice([1, 2, 3, 3, 4, 4, 5, 6]),
                    'balita': (not kosong) and rnd.random() < 0.16,
                    'lansia': (not kosong) and rnd.random() < 0.2,
                    'bansos': (not kosong) and ((desil <= 4 and rnd.random() < 0.7) or (desil > 6 and rnd.random() < 0.06)),
                    'foto': rnd.choice(kategori_foto[kat]), 'kategori': kat,
                    'w': round(3.4 + rnd.random() * 0.8, 2), 'h': round(2.8 + rnd.random() * 0.8, 2),
                })

    # luas & keliling batas RT dalam meter
    luas_m2 = luas(batas) * m_per ** 2
    keliling = sum(math.hypot(batas[i + 1][0] - batas[i][0], batas[i + 1][1] - batas[i][1]) for i in range(len(batas) - 1)) * m_per
    titik_batas = []
    for x, y in batas[:-1]:
        lon, lat = balik(x, y)
        titik_batas.append({'x': round(x, 1), 'y': round(y, 1), 'lat': round(lat, 5), 'lon': round(lon, 5)})

    for k in K + L:
        del k['rings']
    xs = [k['bbox'][0] for k in K] + [k['bbox'][2] for k in K]
    ys = [k['bbox'][1] for k in K] + [k['bbox'][3] for k in K]
    out = {
        'meta': {
            'sumber': 'Batas kecamatan & kelurahan: Portal Satu Data Balikpapan (Sekretariat Daerah), diproses 2026-10-22',
            'proyeksi': f'Web Mercator, piksel dunia zoom {Z}', 'zoom': Z, 'asal': [X0, Y0],
            'meter_per_satuan': round(m_per, 4),
            'catatan': 'RT contoh, RT tetangga, gang, dan rumah DIBANGKITKAN — ilustrasi, bukan data sebenarnya.',
        },
        'kota': {'nama': 'Kota Balikpapan', 'code': '6471', 'bbox': [round(min(xs), 1), round(min(ys), 1), round(max(xs), 1), round(max(ys), 1)]},
        'kecamatan': K,
        'kelurahan': L,
        'rt': {
            'kelurahan': '6471051008', 'nomor': 'contoh', 'kode': 'SPB-CTH',
            'd': 'M' + ' L'.join(f'{x:.1f} {y:.1f}' for x, y in batas) + 'Z',
            'titik': titik_batas, 'cx': round(cx, 1), 'cy': round(cy, 1),
            'luas_m2': round(luas_m2), 'keliling_m': round(keliling),
            'tetangga': tetangga, 'gang': gang, 'rumah': rumah,
        },
    }
    os.makedirs('data', exist_ok=True)
    with open('data/wilayah.json', 'w') as f:
        json.dump(out, f, separators=(',', ':'), ensure_ascii=False)
    print('kecamatan', len(K), 'kelurahan', len(L), 'rumah', len(rumah),
          'luas', round(luas_m2), 'keliling', round(keliling), 'byte', os.path.getsize('data/wilayah.json'))


if __name__ == '__main__':
    main(os.path.expanduser(sys.argv[1]))
