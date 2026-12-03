"""Memeriksa kesamaan angka Tugas 3 di tiga tempat:
1. hasil rumus Tugas3_Dashboard_SPDC.xlsx dengan data_monitoring.md (data induk);
2. laporan_tugas3.md (tabel Bab 4, Lampiran A, dan angka di dalam kalimat) dengan nilai Excel;
3. slide Tugas3_Dashboard_SPDC_Slide.pptx (termasuk catatan pembicara) dengan nilai Excel: angka kunci
   harus ada, dan setiap angka "Rp … jt", indeks 0,xxx, dan persen xx,x% harus sama dengan nilai Excel yang sah.

Jalankan setelah buat_dashboard.py, penghitungan ulang (recalc) LibreOffice, dan buat_slide.py:
    .venv/bin/python tugas3/draf/periksa_dashboard.py
Keluar dengan kode 1 bila ada yang tidak cocok.
"""
import re
import sys
from pathlib import Path

from openpyxl import load_workbook

DIR = Path(__file__).resolve().parent
md = (DIR / "data_monitoring.md").read_text(encoding="utf8")
wb = load_workbook(DIR.parent / "hasil" / "Tugas3_Dashboard_SPDC.xlsx", data_only=True)
salah = []


def polos(t):
    return re.sub(r"\*+", "", t).strip()


def tabel(kepala):
    i = md.index(kepala)
    hasil = []
    for b in md[i:].splitlines()[2:]:
        if not b.startswith("|"):
            break
        hasil.append([polos(c) for c in b.strip().strip("|").split("|")])
    return hasil


def angka(t):
    t = polos(t).replace("Rp", "").replace("−", "-").replace(" ", "")
    if t in ("", "–"):
        return None
    return float(t.replace(".", "").replace(",", "."))


def cocok(nama, excel, harapan, toleransi):
    if excel is None or harapan is None or abs(excel - harapan) > toleransi:
        salah.append(f"{nama}: Excel {excel} ≠ md {harapan}")


# Bagian 5: ringkasan EVM
E = wb["EVM"]
baris = {"BAC": 5, "PV": 6, "EV": 7, "AC": 8, "SV": 9, "CV": 10, "SPI": 11, "CPI": 12, "EAC (1)": 18, "EAC (2)": 19,
         "EAC (3)": 20, "ETC": 21, "VAC": 22, "TCPI (BAC)": 23}
for r in tabel("| Ukuran | Rumus | Nilai | Arti |"):
    if r[0] in baris:
        indeks = r[0] in ("SPI", "CPI", "TCPI (BAC)")
        cocok(f"EVM {r[0]}", E.cell(baris[r[0]], 2).value, angka(r[2]), 0.0005 if indeks else 1)
cocok("Cadangan kontinjensi", E["B24"].value, 13_047_500, 1)
cocok("Anggaran proyek", E["B25"].value, 273_997_500, 1)

# Bagian 6: kurva S
K = wb["Kurva_S"]
for n, r in enumerate(tabel("| Minggu | Hari kerja ke- | Tanggal | PV | EV | AC |")):
    b = 5 + n
    for k, idx in ((4, 3), (5, 4), (6, 5)):
        if angka(r[idx]) is not None:
            cocok(f"Kurva S minggu {r[0]} kolom {k}", K.cell(b, k).value, angka(r[idx]), 1)
    tgl = K.cell(b, 3).value
    if tgl.strftime("%d-%m-%Y") != r[2]:
        salah.append(f"Tanggal minggu {r[0]}: {tgl:%d-%m-%Y} ≠ {r[2]}")

# Bagian 7: per fase
PF = wb["Per_Fase"]
for n, r in enumerate([x for x in tabel("| Fase | BAC | PV |") if not x[0].startswith("Total")]):
    b = 5 + n
    for k, idx in ((3, 1), (4, 2), (5, 3), (6, 4)):
        cocok(f"Fase {r[0][:3]} kolom {k}", PF.cell(b, k).value, angka(r[idx]), 1)

# Bagian 8: milestone
M = wb["Milestone"]
for n, r in enumerate(tabel("| Kode | Milestone | Rencana (hari ke-) |")):
    b = 5 + n
    if not r[7].startswith(M.cell(b, 9).value):
        salah.append(f"Status {r[0]}: Excel {M.cell(b, 9).value} ≠ md {r[7]}")
    if M.cell(b, 6).value.strftime("%d-%m-%Y") != r[5]:
        salah.append(f"Tanggal {r[0]}: {M.cell(b, 6).value:%d-%m-%Y} ≠ {r[5]}")

# Bagian 9: risiko
R = wb["Risiko"]
for n, r in enumerate(tabel("| ID | Risiko (ringkas) | WBS |")):
    b = 5 + n
    if R.cell(b, 10).value != r[9]:
        salah.append(f"Level {r[0]}: Excel {R.cell(b, 10).value} ≠ md {r[9]}")

# Bagian 11: KPI
KP = wb["KPI"]
for n, r in enumerate(tabel("| ID | Kelompok | KPI | Rumus/sumber |")):
    b = 5 + n
    if KP.cell(b, 10).value != r[9]:
        salah.append(f"Status {r[0]}: Excel {KP.cell(b, 10).value} ≠ md {r[9]}")
    nilai = KP.cell(b, 9).value
    m = re.search(r"= ([\d.,]+)(%?)", r[8]) or re.match(r"([\d.,]+)(%?)", r[8])
    teks = m.group(1)
    desimal = len(teks.split(",")[1]) if "," in teks else 0
    harapan = float(teks.replace(".", "").replace(",", "."))
    if m.group(2):  # persen: bandingkan dalam satuan persen
        nilai *= 100
    cocok(f"KPI {r[0]}", round(nilai, desimal), harapan, 10 ** -desimal / 2)

n_excel = len(salah)

# ======================================================================
# Bagian kedua: laporan_tugas3.md dibandingkan dengan nilai Excel
# ======================================================================
lap = (DIR / "laporan_tugas3.md").read_text(encoding="utf8")
EV_ = {r: E.cell(r, 2).value for r in range(5, 27)}
PF = wb["Per_Fase"]
W = wb["WBS_Anggaran"]
dicek = {"laporan": 0, "slide": 0}


def tabel_lap(kepala):
    i = lap.index(kepala)
    hasil = []
    for b in lap[i:].splitlines()[2:]:
        if not b.startswith("|"):
            break
        hasil.append([polos(c) for c in b.strip().strip("|").split("|")])
    return hasil


def desimal(t):
    t = polos(t).split()[-1] if polos(t) else ""
    m = re.search(r",(\d+)", t)
    return len(m.group(1)) if m else 0


def cocok_teks(nama, teks, nilai_excel, skala=1, sumber="laporan"):
    """Bandingkan angka berformat Indonesia (Rp, %, desimal koma) dengan nilai Excel × skala."""
    dicek[sumber] += 1
    t = polos(teks).replace("Rp", "").replace("%", "").replace("−", "-").replace("jt", "").strip()
    harapan = float(t.replace(" ", "").replace(".", "").replace(",", "."))
    d = desimal(teks.replace("%", "").replace(" jt", ""))
    if abs(nilai_excel * skala - harapan) > 10 ** -d / 2 + 1e-9:
        salah.append(f"[{sumber}] {nama}: tertulis {polos(teks)}, Excel {nilai_excel * skala:.6g}")


def ada(nama, potongan, teks, sumber="laporan"):
    dicek[sumber] += 1
    if potongan not in teks:
        salah.append(f"[{sumber}] {nama}: '{potongan}' tidak ditemukan")


def rp(n, d=0):
    """Format rupiah Indonesia dengan pembulatan setengah ke atas."""
    from decimal import ROUND_HALF_UP, Decimal
    q = Decimal(str(abs(n))).quantize(Decimal(1).scaleb(-d), ROUND_HALF_UP)
    return ("−" if n < 0 else "") + f"{q:,.{d}f}".replace(",", "X").replace(".", ",").replace("X", ".")


# Tabel 4.3 EVM
baris_evm = {"BAC": 5, "PV": 6, "EV": 7, "AC": 8, "SV": 9, "CV": 10, "SPI": 11, "CPI": 12}
for r in tabel_lap("| Ukuran | Rumus | Nilai | Interpretasi |"):
    kunci = r[0].split()[0]
    cocok_teks(f"Tabel 4.3 {kunci}", r[2], EV_[baris_evm[kunci]])
# Tabel 4.8 EAC
baris_eac = {"EAC (1)": 18, "EAC (2)": 19, "EAC (3)": 20, "ETC": 21, "VAC": 22, "TCPI": 23}
for r in tabel_lap("| Ukuran | Rumus | Nilai | Anggapan |"):
    kunci = next(k for k in baris_eac if r[0].startswith(k))
    cocok_teks(f"Tabel 4.8 {kunci}", r[2], EV_[baris_eac[kunci]])
# Tabel 4.1 progres per fase dan Tabel 4.7 anggaran per fase
for n, r in enumerate(tabel_lap("| Fase | Rencana | Aktual | Selisih (poin) |")):
    b = 5 + n
    cocok_teks(f"Tabel 4.1 {r[0][:3]} rencana", r[1], PF.cell(b, 10).value, 100)
    cocok_teks(f"Tabel 4.1 {r[0][:3]} aktual", r[2], PF.cell(b, 11).value, 100)
    cocok_teks(f"Tabel 4.1 {r[0][:3]} selisih", r[3], PF.cell(b, 11).value - PF.cell(b, 10).value, 100)
for n, r in enumerate(tabel_lap("| Fase | BAC | PV | EV | AC | CV | CPI |")):
    if r[0].startswith("Total"):
        for k, idx in (("BAC", 1), ("PV", 2), ("EV", 3), ("AC", 4), ("CV", 5), ("CPI", 6)):
            cocok_teks(f"Tabel 4.7 total {k}", r[idx], EV_[baris_evm[k]], 1 if k == "CPI" else 1e-6)
        continue
    b = 5 + n
    for kol, idx in ((3, 1), (4, 2), (5, 3), (6, 4), (8, 5)):
        cocok_teks(f"Tabel 4.7 {r[0][:3]} kolom {kol}", r[idx], PF.cell(b, kol).value, 1e-6)
    cocok_teks(f"Tabel 4.7 {r[0][:3]} CPI", r[6], PF.cell(b, 9).value)
# Tabel 4.4 kurva S (minggu terpilih)
for r in tabel_lap("| Minggu | Tanggal | PV | EV | AC |"):
    b = 4 + int(r[0])
    dicek["laporan"] += 1
    if K.cell(b, 3).value.strftime("%d-%m-%Y") != r[1]:
        salah.append(f"[laporan] Tabel 4.4 minggu {r[0]}: tanggal {r[1]}")
    for kol, idx in ((4, 2), (5, 3), (6, 4)):
        if r[idx] not in ("–", ""):
            cocok_teks(f"Tabel 4.4 minggu {r[0]} kolom {kol}", r[idx], K.cell(b, kol).value, 1e-6)
# Tabel 4.6 milestone
for n, r in enumerate(tabel_lap("| Kode | Milestone | Rencana | Aktual/perkiraan | Selisih | Status |")):
    b = 5 + n
    dicek["laporan"] += 3
    if M.cell(b, 4).value.strftime("%d-%m-%Y") != r[2] or M.cell(b, 6).value.strftime("%d-%m-%Y") != r[3]:
        salah.append(f"[laporan] Tabel 4.6 {r[0]}: tanggal {r[2]} / {r[3]}")
    if r[5] != M.cell(b, 9).value:
        salah.append(f"[laporan] Tabel 4.6 {r[0]}: status {r[5]} ≠ {M.cell(b, 9).value}")
    if int(r[4].split()[0].replace("+", "")) != M.cell(b, 7).value:
        salah.append(f"[laporan] Tabel 4.6 {r[0]}: selisih {r[4]}")
# Tabel 4.5 risiko aktif
ris = {R.cell(b, 1).value: b for b in range(5, 15) if R.cell(b, 1).value}
for r in tabel_lap("| ID | Risiko | Skor awal | Skor kini | Level | Tren | Status mitigasi |"):
    b = ris[r[0]]
    dicek["laporan"] += 4
    for nama, tulis, excel in (("skor awal", r[2], R.cell(b, 6).value), ("skor kini", r[3], R.cell(b, 9).value),
                               ("level", r[4], R.cell(b, 10).value), ("tren", r[5], R.cell(b, 13).value)):
        if str(tulis) != str(excel):
            salah.append(f"[laporan] Tabel 4.5 {r[0]} {nama}: {tulis} ≠ {excel}")
# Tabel 4.2 KPI: status dan jenis
for n, r in enumerate(tabel_lap("| ID | KPI | Jenis | Target | Aktual | Status | Catatan |")):
    b = 5 + n
    dicek["laporan"] += 2
    if r[5] != KP.cell(b, 10).value or r[2] != KP.cell(b, 11).value:
        salah.append(f"[laporan] Tabel 4.2 {r[0]}: {r[5]}/{r[2]} ≠ {KP.cell(b, 10).value}/{KP.cell(b, 11).value}")
# Lampiran A: BAC, EV, AC per work package dan total
wbs = {W.cell(b, 1).value: b for b in range(5, 48)}
for r in tabel_lap("| Kode | Work package | PJ | ES renc. |"):
    if r[0] in wbs:
        b = wbs[r[0]]
        for kol, idx in ((13, 5), (18, 9), (19, 10)):
            cocok_teks(f"Lampiran A {r[0]} kolom {kol}", r[idx], W.cell(b, kol).value)
    elif r[1].startswith("Total"):
        for k, idx in (("BAC", 5), ("EV", 9), ("AC", 10)):
            cocok_teks(f"Lampiran A total {k}", r[idx], EV_[baris_evm[k]])
# Angka di dalam kalimat
pct, renc = EV_[14] * 100, EV_[13] * 100
ev_demo = EV_[7] + W.cell(wbs["1.7.4"], 13).value * (1 - 8 / 28)
for nama, potongan in [
    ("progres", f"progres proyek **{rp(pct, 1)}%**"),
    ("rencana", f"rencananya **{rp(renc, 1)}%**"),
    ("selisih poin", f"**{rp(renc - pct, 1)} poin persen**"),
    ("demo EV naik", f"EV naik Rp {rp((ev_demo - EV_[7]) / 1e6, 1)} juta"),
    ("demo progres", f"dari {rp(pct, 1)}% menjadi {rp(ev_demo / EV_[5] * 100, 1)}%"),
    ("jarak minggu ke-8", f"(Rp {rp((K.cell(12, 4).value - K.cell(12, 5).value) / 1e6, 1)} juta)"),
    ("porsi CV Pengadaan", f"{rp(PF.cell(8, 8).value / EV_[10] * 100)}% dari seluruh CV"),
    ("EAC melebihi anggaran proyek", f"**melebihi sekitar Rp {rp(EV_[26] / 1e6, 1)} juta**"),
    ("TCPI", f"TCPI {rp(EV_[23], 3)} berarti"),
    ("ringkasan KPI", "**{} hijau, {} kuning, {} merah**".format(
        *[sum(1 for b in range(5, 14) if KP.cell(b, 10).value == s) for s in ("Hijau", "Kuning", "Merah")])),
    ("ringkasan risiko", "**{} High, {} Medium, dan {} Low**".format(
        *[sum(1 for b in ris.values() if R.cell(b, 10).value == lv and R.cell(b, 11).value == "Aktif")
          for lv in ("High", "Medium", "Low")])),
]:
    ada(nama, potongan, lap)

# ======================================================================
# Bagian ketiga: slide (.pptx, termasuk catatan pembicara) dibandingkan dengan nilai Excel
# ======================================================================
from pptx import Presentation  # noqa: E402

prs = Presentation(DIR.parent / "hasil" / "Tugas3_Dashboard_SPDC_Slide.pptx")
potong = []
for s in prs.slides:
    for sh in s.shapes:
        if sh.has_text_frame:
            potong.append(sh.text_frame.text)
        if sh.has_table:
            potong += [c.text for row in sh.table.rows for c in row.cells]
    if s.has_notes_slide:
        potong.append(s.notes_slide.notes_text_frame.text)
slide = "\n".join(potong)
jt = lambda n, d=1: f"Rp {rp(n / 1e6, d)} jt".replace("Rp −", "−Rp ")  # noqa: E731
b165 = wbs["1.6.5"]
for nama, potongan in [
    ("PV", jt(EV_[6])), ("EV", jt(EV_[7])), ("AC", jt(EV_[8])), ("SV", jt(EV_[9])), ("CV", jt(EV_[10])),
    ("SPI", rp(EV_[11], 3)), ("CPI", rp(EV_[12], 3)), ("TCPI", f"TCPI {rp(EV_[23], 3)}"),
    ("progres", f"{rp(pct, 1)}%"), ("rencana", f"rencana {rp(renc, 1)}%"),
    ("BAC", jt(EV_[5], 2)), ("anggaran proyek", jt(EV_[25])),
    ("EAC (1)", jt(EV_[18])), ("EAC (2)", jt(EV_[19])), ("EAC (3)", jt(EV_[20])),
    ("EAC melebihi anggaran", f"±Rp {rp(EV_[26] / 1e6, 1)} jt"),
    ("CV Pengadaan", jt(PF.cell(8, 8).value)),
    ("KPI", "{} hijau · {} kuning · {} merah".format(
        *[sum(1 for b in range(5, 14) if KP.cell(b, 10).value == s) for s in ("Hijau", "Kuning", "Merah")])),
    ("risiko", "{} High, {} Medium, {} Low".format(
        *[sum(1 for b in ris.values() if R.cell(b, 10).value == lv and R.cell(b, 11).value == "Aktif")
          for lv in ("High", "Medium", "Low")])),
    ("K-07", f"MQTT putus {rp(KP.cell(11, 9).value, 2)}/hari"),
    ("contoh 1.6.5 PV", f"PV {jt(W.cell(b165, 14).value)}"),
    ("contoh 1.6.5 EV", f"EV {jt(W.cell(b165, 18).value)}"),
    ("contoh 1.6.5 SPI", f"SPI {rp(W.cell(b165, 18).value / W.cell(b165, 14).value, 2)}"),
    ("contoh 1.6.5 CPI", f"CPI {rp(W.cell(b165, 18).value / W.cell(b165, 19).value, 2)}"),
    ("milestone M6", M.cell(10, 6).value.strftime("%-d Mei")),
]:
    ada(nama, potongan, slide, sumber="slide")

# Setiap angka uang, indeks, dan persen di slide harus sama dengan salah satu nilai sah dari Excel
# (cek "ada" di atas saja tidak cukup: angka salah bisa lolos bila angka benar muncul di tempat lain).
sah_uang = [EV_[r] for r in range(5, 27)] + [PF.cell(b, k).value for b in range(5, 13) for k in (3, 4, 5, 6, 8)] \
    + [W.cell(b165, k).value for k in (13, 14, 18, 19)] \
    + [K.cell(12, 4).value - K.cell(12, 5).value, 2_400_000]   # jarak EV–PV minggu ke-8; biaya tindakan 1
sah_indeks = [EV_[11], EV_[12], EV_[23]]
sah_persen = [pct, renc, EV_[11] * 100]


def sesuai(v, d, daftar, skala=1):
    return any(abs(float(rp(a * skala, d).replace("−", "-").replace(".", "").replace(",", ".")) - v) < 1e-9
               for a in daftar)


for m in re.finditer(r"(−?)Rp (\d+(?:,\d+)?) jt", slide):
    d = desimal(m.group(2))
    v = float(m.group(2).replace(",", ".")) * (-1 if m.group(1) else 1)
    dicek["slide"] += 1
    if not sesuai(v, d, sah_uang, 1e-6):
        salah.append(f"[slide] angka uang tidak dikenal: {m.group(0)}")
for m in re.finditer(r"(?<![\d,])([01],\d{3})(?![\d%])", slide):
    dicek["slide"] += 1
    if not sesuai(float(m.group(1).replace(",", ".")), 3, sah_indeks):
        salah.append(f"[slide] indeks tidak dikenal: {m.group(1)}")
for m in re.finditer(r"(?<![\d,])(\d{2},\d)%", slide):
    dicek["slide"] += 1
    if not sesuai(float(m.group(1).replace(",", ".")), 1, sah_persen):
        salah.append(f"[slide] persen tidak dikenal: {m.group(1)}%")

if salah:
    print("TIDAK COCOK:")
    print("\n".join(salah))
    sys.exit(1)
print(f"Semua angka cocok: Excel vs data_monitoring.md, "
      f"laporan vs Excel ({dicek['laporan']} pemeriksaan), slide vs Excel ({dicek['slide']} pemeriksaan).")
