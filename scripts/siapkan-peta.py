"""
Siapkan data peta untuk slide: GeoJSON batas kecamatan & kelurahan Balikpapan (Portal Satu Data
Balikpapan, diproses di repo sepingganbaru-rt) -> path SVG terproyeksi Web Mercator.

Satuan = piksel dunia pada zoom 16 (1 satuan ~ 2,39 m di Balikpapan), sehingga ubin satelit
(XYZ) bisa ditaruh lurus tanpa distorsi.

RT 44 Sepinggan Baru (Sepinggan Pratama Blok G & H): batas & pemisah blok dari data/sumber/rt44-batas.json
(ditelusuri dari tangkapan Google Maps yang ditandai pengurus), bangunan & jalan dari data/sumber/osm-rt44.json
(OpenStreetMap, ODbL), nomor rumah dari data/sumber/rt44-nomor.json (hanya nomor). Pencocokan nomor → bangunan
masih PERKIRAAN sampai ada rumah patokan dari lapangan.

Jalankan: python3 -I scripts/siapkan-peta.py ~/Projects/sepingganbaru-rt/public/geo
Hasil:    data/wilayah.json
"""
import json, math, sys, os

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

    # ---- RT 44 Sepinggan Baru (Sepinggan Pratama Blok G & H) ----
    sb = json.load(open('data/sumber/rt44-batas.json'))
    osm = json.load(open('data/sumber/osm-rt44.json'))
    nomor = json.load(open('data/sumber/rt44-nomor.json'))['nomor']
    batas = [proyeksi(*p) for p in sb['batas']]
    batas.append(batas[0])
    pemisah = [proyeksi(*p) for p in sb['pemisah_gh']]
    cx, cy = pusat(batas)
    m_per = 156543.03392 * math.cos(math.radians(balik(cx, cy)[1])) / 2 ** Z
    jalur = lambda pts: 'M' + ' L'.join(f'{x:.2f} {y:.2f}' for x, y in pts)

    def sisi_h(x, y):
        """True bila titik di timur garis pemisah (Blok H)."""
        for i in range(len(pemisah) - 1):
            (x1, y1), (x2, y2) = pemisah[i], pemisah[i + 1]
            if min(y1, y2) <= y <= max(y1, y2) and y1 != y2:
                return x > x1 + (x2 - x1) * (y - y1) / (y2 - y1)
        return x > pemisah[0][0]

    # Bangunan OSM: di dalam RT (dibagi G/H) dan di sekitarnya (konteks)
    dalam_g, dalam_h, sekitar = [], [], []
    for bg in osm['bangunan']:
        pts = [proyeksi(*q) for q in bg['pts']]
        bx = sum(q[0] for q in pts[:-1]) / (len(pts) - 1)
        by = sum(q[1] for q in pts[:-1]) / (len(pts) - 1)
        item = {'x': bx, 'y': by, 'd': jalur(pts) + 'Z', 'pts': pts}
        if di_dalam(bx, by, batas):
            (dalam_h if sisi_h(bx, by) else dalam_g).append(item)
        else:
            sekitar.append(item['d'])

    # Urutan nomor = PERKIRAAN: bangunan Blok G diurutkan per baris (utara→selatan, barat→timur, mengikuti
    # kemiringan jalan ±14°), lalu diisi berurutan dengan nomor dari data RT. Disesuaikan setelah ada rumah patokan.
    a = math.radians(-14)
    for it in dalam_g:
        it['u'] = it['x'] * math.cos(a) + it['y'] * math.sin(a)
        it['v'] = -it['x'] * math.sin(a) + it['y'] * math.cos(a)
    dalam_g.sort(key=lambda it: it['v'])
    baris, kini = [], [dalam_g[0]]
    for it in dalam_g[1:]:
        if it['v'] - kini[-1]['v'] > 6 / m_per:
            baris.append(kini); kini = [it]
        else:
            kini.append(it)
    baris.append(kini)
    urut_g = [it for b in baris for it in sorted(b, key=lambda it: it['u'])]

    no_g = [n for n in nomor if n.startswith('G')]
    no_h = [n for n in nomor if n.startswith('H')]
    hx = [q for q in batas[:-1] if sisi_h(*q)]
    pusat_h = (sum(q[0] for q in hx) / len(hx), sum(q[1] for q in hx) / len(hx))
    gx = [q for q in batas[:-1] if not sisi_h(*q)]
    pusat_g = (sum(q[0] for q in gx) / len(gx), sum(q[1] for q in gx) / len(gx))

    rumah = []
    for i, n in enumerate(no_g):
        it = urut_g[i] if i < len(urut_g) else None
        r = {'no': n, 'blok': 'G', 'titik': bool(it)}
        if it:
            lon, lat = balik(it['x'], it['y'])
            xs_, ys_ = [q[0] for q in it['pts']], [q[1] for q in it['pts']]
            r.update({'x': round(it['x'], 2), 'y': round(it['y'], 2), 'lat': round(lat, 6), 'lon': round(lon, 6), 'd': it['d'],
                      'bbox': [round(min(xs_), 2), round(min(ys_), 2), round(max(xs_), 2), round(max(ys_), 2)]})
        else:
            r.update({'x': round(pusat_g[0], 2), 'y': round(pusat_g[1], 2)})
        rumah.append(r)
    for n in no_h:
        rumah.append({'no': n, 'blok': 'H', 'titik': False, 'x': round(pusat_h[0], 2), 'y': round(pusat_h[1], 2)})
    # bangunan di sisi H yang terekam OSM (belum dicocokkan ke nomor)
    bangunan_h = [it['d'] for it in dalam_h]
    bangunan_g_sisa = [it['d'] for it in urut_g[len(no_g):]]

    # Jalan OSM di sekitar RT
    jalan = [{'d': jalur([proyeksi(*q) for q in j['pts']]), 'utama': j['jenis'] in ('tertiary', 'secondary', 'trunk', 'primary'), 'nama': j['nama']} for j in osm['jalan']]

    luas_m2 = luas(batas) * m_per ** 2
    keliling = sum(math.hypot(batas[i + 1][0] - batas[i][0], batas[i + 1][1] - batas[i][1]) for i in range(len(batas) - 1)) * m_per
    titik_batas = []
    for x, y in batas[:-1]:
        lon, lat = balik(x, y)
        titik_batas.append({'x': round(x, 2), 'y': round(y, 2), 'lat': round(lat, 6), 'lon': round(lon, 6)})

    for k in K + L:
        del k['rings']
    xs = [k['bbox'][0] for k in K] + [k['bbox'][2] for k in K]
    ys = [k['bbox'][1] for k in K] + [k['bbox'][3] for k in K]
    out = {
        'meta': {
            'sumber': 'Batas kecamatan & kelurahan: Portal Satu Data Balikpapan (Sekretariat Daerah), diproses 2026-10-22',
            'proyeksi': f'Web Mercator, piksel dunia zoom {Z}', 'zoom': Z, 'asal': [X0, Y0],
            'meter_per_satuan': round(m_per, 4),
            'catatan': 'RT 44: batas & pemisah blok dari ' + sb['sumber'] + ' Bangunan & jalan: ' + osm['sumber'] + '. Urutan nomor rumah ke bangunan = perkiraan.',
        },
        'kota': {'nama': 'Kota Balikpapan', 'code': '6471', 'bbox': [round(min(xs), 1), round(min(ys), 1), round(max(xs), 1), round(max(ys), 1)]},
        'kecamatan': K,
        'kelurahan': L,
        'rt': {
            'kelurahan': '6471051008', 'nomor': '44', 'kode': 'SPB44', 'lokasi': 'Sepinggan Pratama Blok G & H',
            'd': jalur(batas) + 'Z', 'pemisah': jalur(pemisah),
            'titik': titik_batas, 'cx': round(cx, 1), 'cy': round(cy, 1),
            'pusat_g': [round(pusat_g[0], 2), round(pusat_g[1], 2)], 'pusat_h': [round(pusat_h[0], 2), round(pusat_h[1], 2)],
            'luas_m2': round(luas_m2), 'keliling_m': round(keliling),
            'jumlah_g': len(no_g), 'jumlah_h': len(no_h), 'bertitik': sum(1 for r in rumah if r['titik']),
            'jalan': jalan, 'sekitar': sekitar, 'bangunan_h': bangunan_h, 'bangunan_g_sisa': bangunan_g_sisa,
            'rumah': rumah,
        },
    }
    os.makedirs('data', exist_ok=True)
    with open('data/wilayah.json', 'w') as f:
        json.dump(out, f, separators=(',', ':'), ensure_ascii=False)
    print('kecamatan', len(K), 'kelurahan', len(L), 'rumah', len(rumah), 'bertitik', out['rt']['bertitik'], 'bangunan H', len(bangunan_h),
          'luas', round(luas_m2), 'keliling', round(keliling), 'byte', os.path.getsize('data/wilayah.json'))


if __name__ == '__main__':
    main(os.path.expanduser(sys.argv[1]))
