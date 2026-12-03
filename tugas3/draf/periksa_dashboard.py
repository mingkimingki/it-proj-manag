"""Mencocokkan hasil rumus di Tugas3_Dashboard_SPDC.xlsx dengan angka di data_monitoring.md.

Jalankan setelah buat_dashboard.py dan penghitungan ulang (recalc) LibreOffice:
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

if salah:
    print("TIDAK COCOK:")
    print("\n".join(salah))
    sys.exit(1)
print("Semua angka Excel cocok dengan data_monitoring.md.")
