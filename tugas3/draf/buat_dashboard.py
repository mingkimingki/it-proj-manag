"""Membuat dashboard monitoring proyek SPDC (Tugas 3) dalam Excel dari data induk.

Sumber angka satu-satunya: data_monitoring.md (folder ini). Skrip ini hanya
memindahkan data masukan ke lembar data, lalu menulis RUMUS Excel untuk semua
hasil hitungan (PV, EV, AC, SV, CV, SPI, CPI, EAC, KPI, status). Setelah dibuat,
berkas dihitung ulang dengan LibreOffice dan hasilnya dicocokkan dengan angka
di data_monitoring.md (lihat periksa_dashboard.py).

Jalankan dari akar repositori:
    .venv/bin/python tugas3/draf/buat_dashboard.py

Hasil: tugas3/hasil/Tugas3_Dashboard_SPDC.xlsx
"""
import datetime as dt
import re
from pathlib import Path

from openpyxl import Workbook
from openpyxl.chart import BarChart, DoughnutChart, LineChart, Reference
from openpyxl.chart.series import DataPoint, SeriesLabel
from openpyxl.chart.shapes import GraphicalProperties
from openpyxl.comments import Comment
from openpyxl.drawing.line import LineProperties
from openpyxl.formatting.rule import CellIsRule, DataBarRule
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
from openpyxl.utils import get_column_letter as huruf
from openpyxl.worksheet.page import PageMargins

DIR = Path(__file__).resolve().parent
SUMBER = DIR / "data_monitoring.md"
HASIL = DIR.parent / "hasil" / "Tugas3_Dashboard_SPDC.xlsx"

# ---------------------------------------------------------------- gaya
FONT = "Arial"
TINTA = "191919"          # tinta utama
TINTA2 = "666666"         # tinta sekunder
BIRU_INPUT = "0000FF"     # konvensi: angka masukan (bukan rumus)
GRID = "E7E7E7"
KEPALA = "F2F2F2"
# warna seri (palet kategorikal, slot 1-3) - entitas yang sama selalu warna yang sama
W_PV, W_EV, W_AC = "257DE0", "F47230", "00B894"
# warna status (palet status tetap)
HIJAU, KUNING, MERAH = "0AAC23", "FBB315", "DC3C3D"
ABU = "BDBDBD"

tipis = Side(style="thin", color=GRID)
garis_bawah = Side(style="medium", color=TINTA)
KOTAK = Border(left=tipis, right=tipis, top=tipis, bottom=tipis)


def f(size=10, bold=False, color=TINTA, italic=False):
    return Font(name=FONT, size=size, bold=bold, color=color, italic=italic)


def isi(warna):
    return PatternFill("solid", start_color=warna, end_color=warna)


RP = '"Rp" #,##0;-"Rp" #,##0;"Rp" 0'
RP_JT = '"Rp" #,##0.0,," jt";-"Rp" #,##0.0,," jt";"Rp" 0'
PERSEN = "0.0%"
INDEKS = "0.000"
TANGGAL = "dd/mm/yyyy"
TANGGAL_PANJANG = "[$-421]dddd, d mmmm yyyy"

# ---------------------------------------------------------------- baca data_monitoring.md
md = SUMBER.read_text(encoding="utf8")


def sel(baris):
    return [c.strip() for c in baris.strip().strip("|").split("|")]


def polos(t):
    return re.sub(r"\*+", "", t).strip()


def tabel(kepala):
    """Baris-baris tabel Markdown yang diawali baris kepala `kepala` (tanpa kepala dan pemisah)."""
    i = md.index(kepala)
    hasil = []
    for b in md[i:].splitlines()[2:]:
        if not b.startswith("|"):
            break
        hasil.append([polos(c) for c in sel(b)])
    return hasil


def angka(t):
    """'1.000.000' -> 1000000; '0,3' -> 0.3; '−12' -> -12; '–'/'berjalan'/'' -> None."""
    t = polos(t).replace("Rp", "").replace("−", "-").replace(" ", "")
    if t in ("", "–", "-", "berjalan"):
        return None
    t = t.replace(".", "").replace(",", ".")
    return float(t) if "." in t else int(t)


BULAN = {b: i + 1 for i, b in enumerate("Januari Februari Maret April Mei Juni Juli Agustus September Oktober November Desember".split())}


def tanggal_id(t):
    m = re.search(r"(\d{1,2}) (\w+) (\d{4})", t)
    return dt.date(int(m.group(3)), BULAN[m.group(2)], int(m.group(1)))


# Bagian 1: identitas
bag1 = md[md.index("## 1. Identitas"):md.index("## 2. Skenario")]
MULAI = tanggal_id(re.search(r"\| Mulai \| (.+?) \|", bag1).group(1))
HARI_STATUS = int(re.search(r"Tanggal status.*?hari kerja ke-(\d+)", bag1).group(1))
HARI_SELESAI = int(re.search(r"Selesai menurut baseline \| .*?hari kerja ke-(\d+)", bag1).group(1))
BATAS_CADANGAN = int(re.search(r"Cadangan waktu \| (\d+) hari kerja.*?hari ke-(\d+)", bag1).group(2))
CADANGAN_WAKTU = int(re.search(r"Cadangan waktu \| (\d+) hari kerja", bag1).group(1))
PROYEK = re.search(r"\| Proyek \| (.+?) \|", bag1).group(1)
SPONSOR = re.search(r"\| Sponsor \| (.+?) \|", bag1).group(1)
CADANGAN_PERSEN = int(re.search(r"Cadangan kontinjensi (\d+)%", md).group(1)) / 100

TARIF = {r[0]: (r[1], angka(r[2])) for r in tabel("| Kode | Peran | Tarif/hari (Rp) |")}
WP = tabel("| Kode | Work package | PJ | Orang |")
FASE = [(r[0].split(" ", 1)[0], r[0].split(" ", 1)[1]) for r in tabel("| Fase | BAC | PV |") if not r[0].startswith("Total")]
MILESTONE = tabel("| Kode | Milestone | Rencana (hari ke-) |")
RISIKO = tabel("| ID | Risiko (ringkas) | WBS |")
ISSUES = tabel("| ID | Masalah | Sumber data |")
KPI = tabel("| ID | Kelompok | KPI | Rumus/sumber |")
DIAG = {r[0]: r[1:] for r in tabel("| Data | P1 | P2 |")}
HARI_UJI = int(re.search(r"\*\*(\d+) hari = (\d+) unit-hari\*\*", md).group(1))

# Komposisi tarif per work package (data_monitoring.md Bagian 3.2). Dicek terhadap kolom Tarif/hari.
TAMBAHAN = {"1.2.1": ["MP"], "1.7.3": ["EI"], "1.7.4": ["PS", "EI"], "1.7.5": ["EI"], "1.7.6": ["AS"]}
FTE = {"1.4.2": 0.3, "1.4.4": 0.3, "1.1.2": 0.2, "1.1.3": 0.1}
LOE = ("1.1.2", "1.1.3")  # level of effort: % selesai dihitung dari waktu berjalan
PECAHAN = {"1.6.5": ("=2/6", "2 dari 6 unit produksi selesai dirakit"),
           "1.7.4": ("=8/28", "8 dari 28 skenario uji integrasi lulus")}

wb = Workbook()
ws_dash = wb.active
ws_dash.title = "Dashboard"
nama_lembar = ["EVM", "WBS_Anggaran", "Kurva_S", "Per_Fase", "Milestone", "Risiko", "KPI", "Issues", "Diagnostik", "Parameter", "Catatan"]
L = {n: wb.create_sheet(n) for n in nama_lembar}


def kepala_tabel(ws, baris, judul, lebar):
    for i, (j, w) in enumerate(zip(judul, lebar), start=1):
        c = ws.cell(baris, i, j)
        c.font = f(bold=True)
        c.fill = isi(KEPALA)
        c.alignment = Alignment(wrap_text=True, vertical="center")
        c.border = KOTAK
        ws.column_dimensions[huruf(i)].width = w
    ws.freeze_panes = ws.cell(baris + 1, 1)


def judul_lembar(ws, judul, ket):
    ws["A1"] = judul
    ws["A1"].font = f(13, bold=True)
    ws["A2"] = ket
    ws["A2"].font = f(9, color=TINTA2, italic=True)


def tulis(ws, baris, kolom, nilai, fmt=None, masukan=False, **kw):
    c = ws.cell(baris, kolom, nilai)
    c.font = f(color=BIRU_INPUT if masukan else TINTA, **kw)
    c.border = KOTAK
    if fmt:
        c.number_format = fmt
    return c


# ================================================================ Parameter
P = L["Parameter"]
judul_lembar(P, "Parameter proyek", "Teks biru = masukan dari data_monitoring.md; teks hitam = rumus.")
P.column_dimensions["A"].width = 44
P.column_dimensions["B"].width = 26
P.column_dimensions["C"].width = 60
param = [
    ("Tanggal mulai proyek (hari kerja ke-1)", MULAI, TANGGAL, True, "data_monitoring.md Bagian 1"),
    ("Tanggal status: hari kerja ke-", HARI_STATUS, "0", True, "data_monitoring.md Bagian 1 [USULAN]"),
    ("Tanggal status", "=WORKDAY(B4,B5-1)", TANGGAL_PANJANG, False, "Senin-Jumat; libur nasional tidak dilewati (sama dengan ClickUp Tugas 2) [CEK]"),
    ("Minggu ke- (status)", "=B5/5", "0", False, "Minggu ke-n berakhir pada hari kerja ke-5n"),
    ("Hari kerja terakhir menurut baseline (M6)", HARI_SELESAI, "0", True, "Jadwal Tugas 2, Lampiran B"),
    ("Cadangan waktu (hari kerja)", CADANGAN_WAKTU, "0", True, "Respons R-06 Tugas 2 (contingency reserve)"),
    ("Batas paling lambat (hari kerja ke-)", "=B8+B9", "0", False, ""),
    ("Cadangan kontinjensi biaya (% dari BAC)", CADANGAN_PERSEN, "0%", True, "data_monitoring.md Bagian 3.4 [USULAN]; PMBOK 4 §7.1.2.6"),
]
for i, (label, nilai, fmt, masuk, ket) in enumerate(param, start=4):
    P.cell(i, 1, label).font = f()
    tulis(P, i, 2, nilai, fmt, masukan=masuk)
    P.cell(i, 3, ket).font = f(9, color=TINTA2)
REF = {"mulai": "Parameter!$B$4", "T": "Parameter!$B$5", "tgl_status": "Parameter!$B$6", "minggu": "Parameter!$B$7",
       "selesai": "Parameter!$B$8", "cad_waktu": "Parameter!$B$9", "batas": "Parameter!$B$10", "cad_persen": "Parameter!$B$11"}

P["A14"] = "Tarif tenaga (biaya per orang-hari)"
P["A14"].font = f(bold=True)
for j, h in enumerate(["Kode", "Peran", "Tarif/hari (Rp)"], start=1):
    c = P.cell(15, j, h)
    c.font = f(bold=True)
    c.fill = isi(KEPALA)
    c.border = KOTAK
REF_TARIF = {}
for i, (kode, (peran, tarif)) in enumerate(TARIF.items(), start=16):
    tulis(P, i, 1, kode)
    tulis(P, i, 2, peran)
    tulis(P, i, 3, tarif, RP, masukan=True)
    REF_TARIF[kode] = f"Parameter!$C${i}"
P.cell(i + 1, 1, "Sumber: data_monitoring.md Bagian 3.1 [USULAN]").font = f(9, color=TINTA2)

# ================================================================ WBS_Anggaran
W = L["WBS_Anggaran"]
judul_lembar(W, "WBS, anggaran, dan kemajuan per work package",
             "Teks biru = masukan (data_monitoring.md Bagian 4); teks hitam = rumus. ES/EF mengikuti konvensi Tugas 2: ES 0 = mulai awal hari kerja ke-1.")
kol = ["Kode", "Work package", "Fase", "PJ", "Komposisi tenaga", "Orang", "Tarif/hari", "ES rencana", "EF rencana", "Durasi",
       "Biaya tenaga", "Material", "BAC", "PV (s/d status)", "ES aktual", "EF aktual", "% selesai", "EV", "AC", "SV", "CV",
       "Mulai fasering", "Ujung fasering"]
lebar = [7, 40, 6, 5, 16, 7, 13, 8, 8, 7, 14, 14, 14, 14, 8, 8, 9, 14, 14, 13, 13, 9, 9]
kepala_tabel(W, 4, kol, lebar)
B0 = 5
for n, r in enumerate(WP):
    b = B0 + n
    kode, nama, pj, orang, tarif, es, ef, tenaga, mat, bac, esa, efa, pct, ac = r
    fte = FTE.get(kode, 1)
    bagian = [f"{fte}*{REF_TARIF[pj]}" if fte != 1 else REF_TARIF[pj]] + [REF_TARIF[x] for x in TAMBAHAN.get(kode, [])]
    komposisi = (f"{str(fte).replace('.', ',')} × {pj}" if fte != 1 else pj) + "".join(f" + {x}" for x in TAMBAHAN.get(kode, []))
    hitung_tarif = fte * TARIF[pj][1] + sum(TARIF[x][1] for x in TAMBAHAN.get(kode, []))
    assert abs(hitung_tarif - angka(tarif)) < 1, (kode, hitung_tarif, tarif)
    tulis(W, b, 1, kode)
    tulis(W, b, 2, nama)
    tulis(W, b, 3, ".".join(kode.split(".")[:2]))
    tulis(W, b, 4, pj)
    tulis(W, b, 5, komposisi)
    tulis(W, b, 6, angka(orang), "0.0", masukan=True)
    tulis(W, b, 7, "=" + "+".join(bagian), RP)
    tulis(W, b, 8, angka(es), "0", masukan=True)
    tulis(W, b, 9, angka(ef), "0", masukan=True)
    tulis(W, b, 10, f"=I{b}-H{b}", "0")
    tulis(W, b, 11, f"=G{b}*J{b}", RP)
    tulis(W, b, 12, angka(mat), RP, masukan=True)
    tulis(W, b, 13, f"=K{b}+L{b}", RP)
    tulis(W, b, 14, f"=M{b}*MAX(0,MIN(1,({REF['T']}-H{b})/(I{b}-H{b})))", RP)
    if angka(esa) is not None:
        tulis(W, b, 15, angka(esa), "0", masukan=True)
    else:
        tulis(W, b, 15, None)
    if angka(efa) is not None:
        tulis(W, b, 16, angka(efa), "0", masukan=True)
    else:
        tulis(W, b, 16, None)
    # % selesai
    if kode in LOE:
        c = tulis(W, b, 17, f"=MAX(0,MIN(1,({REF['T']}-O{b})/(I{b}-O{b})))", "0%")
        c.comment = Comment("Level of effort: % selesai sebanding dengan waktu berjalan (data_monitoring.md Bagian 4).", "Tugas 3")
    elif kode in PECAHAN:
        c = tulis(W, b, 17, PECAHAN[kode][0], "0%", masukan=True)
        c.comment = Comment(f"Diukur dari hasil fisik: {PECAHAN[kode][1]}.", "Tugas 3")
    else:
        tulis(W, b, 17, angka(pct) / 100, "0%", masukan=True)
    tulis(W, b, 18, f"=M{b}*Q{b}", RP)
    tulis(W, b, 19, angka(ac), RP, masukan=True)
    tulis(W, b, 20, f"=R{b}-N{b}", RP)
    tulis(W, b, 21, f"=R{b}-S{b}", RP)
    # fasering EV/AC untuk kurva S: belum mulai -> 0..1 (nilainya 0); berjalan -> ujung = tanggal status
    tulis(W, b, 22, f'=IF(O{b}="",0,O{b})', "0")
    tulis(W, b, 23, f'=IF(O{b}="",1,IF(P{b}="",{REF["T"]},P{b}))', "0")
B1 = B0 + len(WP) - 1
bt = B1 + 1
W.cell(bt, 2, "Total").font = f(bold=True)
for k in (11, 12, 13, 14, 18, 19, 20, 21):
    c = W.cell(bt, k, f"=SUM({huruf(k)}{B0}:{huruf(k)}{B1})")
    c.font = f(bold=True)
    c.number_format = RP
    c.border = KOTAK
W.cell(bt + 2, 1, "AC adalah biaya aktual yang tercatat (masukan). Penyebab selisih: data_monitoring.md Bagian 4. "
                  "Kolom Mulai/Ujung fasering hanya membantu kurva S (EV dan AC disebar merata dari ES aktual sampai EF aktual atau tanggal status).").font = f(9, color=TINTA2)
rng = lambda k: f"WBS_Anggaran!${k}${B0}:${k}${B1}"

# ================================================================ EVM
E = L["EVM"]
judul_lembar(E, "Ringkasan Earned Value Management pada tanggal status",
             "Rumus: slide 11 hlm. 12-17; PMBOK 4 §7.3.2.1 (hlm. 181-183), §7.3.2.2 (hlm. 184-185), §7.3.2.3 (hlm. 185).")
kepala_tabel(E, 4, ["Ukuran", "Nilai", "Rumus", "Interpretasi"], [30, 20, 34, 70])
# baris: 5 BAC, 6 PV, 7 EV, 8 AC, 9 SV, 10 CV, 11 SPI, 12 CPI, 13-17 persen, 18-20 EAC, 21 ETC, 22 VAC, 23 TCPI,
#        24 cadangan, 25 anggaran proyek, 26 selisih EAC(2) dengan anggaran proyek, 27 kondisi
evm = [
    ("BAC (Budget at Completion)", f"=SUM({rng('M')})", RP, "Σ BAC work package", "Total anggaran baseline"),
    ("PV (Planned Value)", f"=SUM({rng('N')})", RP, "anggaran yang dijadwalkan s/d status", "Nilai pekerjaan yang seharusnya selesai"),
    ("EV (Earned Value)", f"=SUM({rng('R')})", RP, "Σ BAC × % selesai", "Nilai pekerjaan yang benar-benar selesai"),
    ("AC (Actual Cost)", f"=SUM({rng('S')})", RP, "biaya aktual", "Biaya yang benar-benar dikeluarkan"),
    ("SV (Schedule Variance)", "=B7-B6", RP, "EV − PV", '=IF(B9<0,"Terlambat: nilai pekerjaan di bawah rencana",IF(B9=0,"Tepat jadwal","Lebih cepat dari jadwal"))'),
    ("CV (Cost Variance)", "=B7-B8", RP, "EV − AC", '=IF(B10<0,"Melebihi anggaran (over budget)",IF(B10=0,"Sesuai anggaran","Hemat biaya"))'),
    ("SPI (Schedule Performance Index)", "=B7/B6", INDEKS, "EV / PV", '=IF(B11<1,"Behind schedule: kemajuan di bawah rencana",IF(B11=1,"On schedule","Ahead of schedule"))'),
    ("CPI (Cost Performance Index)", "=B7/B8", INDEKS, "EV / AC", '=IF(B12<1,"Over budget: Rp 1 menghasilkan pekerjaan < Rp 1",IF(B12=1,"On budget","Cost efficient"))'),
    ("% rencana (PV/BAC)", "=B6/B5", PERSEN, "PV / BAC", ""),
    ("% selesai (EV/BAC)", "=B7/B5", PERSEN, "EV / BAC", "Progres proyek"),
    ("% biaya terpakai (AC/BAC)", "=B8/B5", PERSEN, "AC / BAC", ""),
    ("SV % (SV/PV)", "=B9/B6", PERSEN, "SV / PV", ""),
    ("CV % (CV/EV)", "=B10/B7", PERSEN, "CV / EV", ""),
    ("EAC (1): sisa sesuai anggaran", "=B8+(B5-B7)", RP, "AC + (BAC − EV)", "Penyimpangan dianggap sekali terjadi (optimis)"),
    ("EAC (2): efisiensi sekarang berlanjut", "=B5/B12", RP, "BAC / CPI", "EAC utama [USULAN]: sisa pekerjaan masih dibayangi R-06 dan I-04"),
    ("EAC (3): biaya dan jadwal", "=B8+(B5-B7)/(B12*B11)", RP, "AC + (BAC − EV) / (CPI × SPI)", "Jadwal ketat ikut memengaruhi biaya (pesimis)"),
    ("ETC (Estimate to Complete)", "=B19-B8", RP, "EAC (2) − AC", "Biaya untuk menyelesaikan sisa pekerjaan"),
    ("VAC (Variance at Completion)", "=B5-B19", RP, "BAC − EAC (2)", '=IF(B22<0,"Diperkirakan melebihi BAC","Diperkirakan dalam BAC")'),
    ("TCPI (BAC)", "=(B5-B7)/(B5-B8)", INDEKS, "(BAC − EV) / (BAC − AC)", '=IF(B23>B12+0.1,"Efisiensi yang dibutuhkan jauh di atas CPI sekarang: BAC tidak realistis","BAC masih dapat dicapai")'),
    ("Cadangan kontinjensi", f"=B5*{REF['cad_persen']}", RP, "BAC × % cadangan", "Dipegang manajer proyek, di luar BAC"),
    ("Anggaran proyek (BAC + cadangan)", "=B5+B24", RP, "BAC + cadangan", ""),
    ("EAC (2) − anggaran proyek", "=B19-B25", RP, "EAC (2) − (BAC + cadangan)", '=IF(B26>0,"EAC (2) melampaui BAC + cadangan: perlu persetujuan sponsor","EAC (2) masih dalam BAC + cadangan")'),
    ("Kondisi proyek", None, None, "", '=IF(AND(B11<1,B12<1),"Terlambat dan melebihi anggaran",IF(B11<1,"Terlambat, biaya terkendali",IF(B12<1,"Tepat jadwal, melebihi anggaran","Sesuai rencana")))'),
]
for i, (label, rumus, fmt, teks, interp) in enumerate(evm, start=5):
    E.cell(i, 1, label).font = f(bold=label.startswith(("SPI", "CPI", "EAC (2)", "Kondisi")))
    E.cell(i, 1).border = KOTAK
    tulis(E, i, 2, rumus, fmt)
    tulis(E, i, 3, teks).font = f(9, color=TINTA2)
    tulis(E, i, 4, interp or None)
E["D27"].font = f(bold=True)
EV_ = {k: f"EVM!$B${r}" for k, r in [("BAC", 5), ("PV", 6), ("EV", 7), ("AC", 8), ("SV", 9), ("CV", 10), ("SPI", 11), ("CPI", 12),
                                   ("pct_rencana", 13), ("pct", 14), ("pct_ac", 15), ("EAC1", 18), ("EAC2", 19), ("EAC3", 20),
                                   ("ETC", 21), ("VAC", 22), ("TCPI", 23), ("cadangan", 24), ("anggaran", 25), ("lebih", 26)]}

# ================================================================ Kurva_S
K = L["Kurva_S"]
judul_lembar(K, "Kurva S mingguan (kumulatif)",
             "PV dari jadwal baseline; EV dan AC dari jadwal aktual, hanya sampai tanggal status. Setiap work package disebar merata sepanjang durasinya.")
kepala_tabel(K, 4, ["Minggu", "Hari kerja ke-", "Tanggal", "PV", "EV", "AC"], [8, 12, 13, 16, 16, 16])
MINGGU = -(-HARI_SELESAI // 5)
fase_pv = lambda t: f"SUMPRODUCT({rng('M')},({t}>={rng('I')})+({t}>{rng('H')})*({t}<{rng('I')})*({t}-{rng('H')})/({rng('I')}-{rng('H')}))"
fase_x = lambda nilai, t: f"SUMPRODUCT({rng(nilai)},({t}>={rng('W')})+({t}>{rng('V')})*({t}<{rng('W')})*({t}-{rng('V')})/({rng('W')}-{rng('V')}))"
baris_status = None
for w in range(1, MINGGU + 1):
    b = 4 + w
    tulis(K, b, 1, w, "0")
    tulis(K, b, 2, f"=MIN(5*A{b},{REF['selesai']})", "0")
    tulis(K, b, 3, f"=WORKDAY({REF['mulai']},B{b}-1)", TANGGAL)
    tulis(K, b, 4, "=" + fase_pv(f"B{b}"), RP)
    if min(5 * w, HARI_SELESAI) <= HARI_STATUS:
        tulis(K, b, 5, "=" + fase_x("R", f"B{b}"), RP)
        tulis(K, b, 6, "=" + fase_x("S", f"B{b}"), RP)
        baris_status = b
    else:
        tulis(K, b, 5, None)
        tulis(K, b, 6, None)
K_AKHIR = 4 + MINGGU
K.cell(K_AKHIR + 2, 1, f"Baris EV dan AC ditulis sampai minggu tanggal status (minggu ke-{HARI_STATUS // 5}). Bila tanggal status diubah di data_monitoring.md, jalankan ulang buat_dashboard.py.").font = f(9, color=TINTA2)

# ================================================================ Per_Fase
PF = L["Per_Fase"]
judul_lembar(PF, "Anggaran dan kemajuan per fase pada tanggal status", "Semua kolom angka adalah rumus SUMIFS dari lembar WBS_Anggaran.")
kepala_tabel(PF, 4, ["Fase", "Nama fase", "BAC", "PV", "EV", "AC", "SV", "CV", "CPI", "% rencana", "% selesai"],
             [6, 34, 15, 15, 15, 15, 14, 14, 7, 10, 10])
for n, (kode, nama) in enumerate(FASE):
    b = 5 + n
    tulis(PF, b, 1, kode)
    tulis(PF, b, 2, nama)
    for k, sumber in zip((3, 4, 5, 6), ("M", "N", "R", "S")):
        tulis(PF, b, k, f'=SUMIFS({rng(sumber)},{rng("C")},A{b})', RP)
    tulis(PF, b, 7, f"=E{b}-D{b}", RP)
    tulis(PF, b, 8, f"=E{b}-F{b}", RP)
    tulis(PF, b, 9, f'=IF(F{b}=0,"–",E{b}/F{b})', "0.00")
    tulis(PF, b, 10, f"=D{b}/C{b}", "0%")
    tulis(PF, b, 11, f"=E{b}/C{b}", "0%")
PF_AKHIR = 5 + len(FASE) - 1
PF.cell(PF_AKHIR + 1, 2, "Total").font = f(bold=True)
for k in range(3, 9):
    c = PF.cell(PF_AKHIR + 1, k, f"=SUM({huruf(k)}5:{huruf(k)}{PF_AKHIR})")
    c.font = f(bold=True)
    c.number_format = RP
    c.border = KOTAK

# ================================================================ Milestone
M = L["Milestone"]
judul_lembar(M, "Status milestone",
             "Perkiraan = geser sisa jalur kritis sesuai keterlambatan, tanpa tindakan korektif. Status: Selesai tepat waktu / Selesai terlambat / On-track / Delayed / Kritis (melewati cadangan waktu).")
kepala_tabel(M, 4, ["Kode", "Milestone", "Rencana (hari ke-)", "Tanggal rencana", "Aktual/perkiraan (hari ke-)", "Tanggal aktual/perkiraan",
                    "Selisih (hari kerja)", "Sudah tercapai?", "Status"], [7, 32, 10, 13, 12, 13, 10, 10, 22])
for n, r in enumerate(MILESTONE):
    b = 5 + n
    kode, nama, ren, _, akt, _, _, status = r
    tercapai = "Ya" if status.startswith("Selesai") else "Tidak"
    tulis(M, b, 1, kode)
    tulis(M, b, 2, nama)
    tulis(M, b, 3, angka(ren), "0", masukan=True)
    tulis(M, b, 4, f"=WORKDAY({REF['mulai']},C{b}-1)", TANGGAL)
    tulis(M, b, 5, angka(akt), "0", masukan=True)
    tulis(M, b, 6, f"=WORKDAY({REF['mulai']},E{b}-1)", TANGGAL)
    tulis(M, b, 7, f"=E{b}-C{b}", '+0;-0;0')
    tulis(M, b, 8, tercapai, masukan=True)
    tulis(M, b, 9, f'=IF(H{b}="Ya",IF(G{b}<=0,"Selesai tepat waktu","Selesai terlambat"),IF(E{b}>{REF["batas"]},"Kritis",IF(G{b}>0,"Delayed","On-track")))')
M_AKHIR = 5 + len(MILESTONE) - 1
M.cell(M_AKHIR + 2, 1, "=\"Batas cadangan waktu: hari kerja ke-\"&" + REF["batas"]).font = f(9, color=TINTA2)

# ================================================================ Risiko
R = L["Risiko"]
judul_lembar(R, "Status risiko (Risk Register diperbarui)",
             "Skor = K × D (skala 1-5 Tugas 2). Level soal: High = 13-25, Medium = 6-12, Low = 1-5. Heatmap memuat risiko berstatus Aktif.")
kepala_tabel(R, 4, ["ID", "Risiko", "WBS", "K awal", "D awal", "Skor awal", "K kini", "D kini", "Skor kini", "Level kini",
                    "Status", "Status mitigasi", "Tren", "Catatan"], [6, 34, 10, 6, 6, 7, 6, 6, 7, 9, 16, 26, 7, 70])
for n, r in enumerate(RISIKO):
    b = 5 + n
    rid, nama, wbs, ka, da, _, kk, dk, _, _, status, mitig, tren, cat = r
    tulis(R, b, 1, rid)
    tulis(R, b, 2, nama)
    tulis(R, b, 3, wbs)
    tulis(R, b, 4, angka(ka), "0", masukan=True)
    tulis(R, b, 5, angka(da), "0", masukan=True)
    tulis(R, b, 6, f"=D{b}*E{b}", "0")
    tulis(R, b, 7, angka(kk), "0", masukan=True)
    tulis(R, b, 8, angka(dk), "0", masukan=True)
    tulis(R, b, 9, f'=IF(G{b}="","",G{b}*H{b})', "0")
    tulis(R, b, 10, f'=IF(I{b}="","–",IF(I{b}>=13,"High",IF(I{b}>=6,"Medium","Low")))')
    tulis(R, b, 11, "Aktif" if status == "Aktif" else status, masukan=True)
    tulis(R, b, 12, mitig, masukan=True)
    tulis(R, b, 13, tren, masukan=True)
    tulis(R, b, 14, cat).alignment = Alignment(wrap_text=True, vertical="top")
R_AWAL, R_AKHIR = 5, 5 + len(RISIKO) - 1

# ================================================================ Issues
I = L["Issues"]
judul_lembar(I, "Issues (masalah terbuka)", "Issue = masalah yang sudah terjadi; risiko = yang belum terjadi.")
kepala_tabel(I, 4, ["ID", "Masalah", "Sumber data", "Terkait", "PJ", "Prioritas", "Status", "Target selesai", "Bug kritis?"],
             [6, 70, 14, 16, 8, 18, 11, 26, 9])
for n, r in enumerate(ISSUES):
    b = 5 + n
    for k, v in enumerate(r, start=1):
        c = tulis(I, b, k, v, masukan=k in (6, 7))
        c.alignment = Alignment(wrap_text=True, vertical="top")
    tulis(I, b, 9, f'=IF(ISNUMBER(SEARCH("bug kritis",F{b})),"Ya","Tidak")')
I_AWAL, I_AKHIR = 5, 5 + len(ISSUES) - 1

# ================================================================ Diagnostik
D = L["Diagnostik"]
judul_lembar(D, "Data diagnostik perangkat uji (prototipe P1, P2)",
             f"Uji ketahanan {HARI_UJI} hari; data sensor daya dan keluaran 8 hari. Penghitung dijumlahkan server lintas boot. Format mengikuti contoh data firmware dari pengguna.")
kepala_tabel(D, 4, ["Data", "P1", "P2", "Total / catatan"], [44, 40, 40, 30])
diag_teks = list(DIAG.items())
b = 5
for label, (p1, p2) in diag_teks:
    tulis(D, b, 1, label)
    tulis(D, b, 2, p1)
    tulis(D, b, 3, p2)
    b += 1
b += 1
D.cell(b, 1, "Angka untuk KPI (diambil dari tabel di atas)").font = f(bold=True)
b += 1
for j, h in enumerate(["Ukuran", "P1", "P2", "Total"], start=1):
    c = D.cell(b, j, h)
    c.font = f(bold=True)
    c.fill = isi(KEPALA)
    c.border = KOTAK
b += 1


def ambil(label, pola, idx=0):
    return [float(re.findall(pola, polos(v).replace(".", "").replace(",", ".").replace("−", "-"))[idx]) for v in DIAG[label]]


ukuran = [
    ("Hari uji", [HARI_UJI, HARI_UJI], "sum"),
    ("Pesan MQTT dikirim", ambil("Pesan MQTT dikirim · gagal (14 hari)", r"(\d+)", 0), "sum"),
    ("Pesan MQTT gagal", ambil("Pesan MQTT dikirim · gagal (14 hari)", r"(\d+)", 1), "sum"),
    ("MQTT putus", ambil("MQTT putus (14 hari)", r"(\d+)"), "sum"),
    ("RSSI Wi-Fi (dBm)", ambil("RSSI Wi-Fi", r"(-?\d+)"), "min"),
    ("Tegangan aki minimum (V)", ambil("Tegangan aki minimum (8 hari)", r"(\d+\.?\d*)"), "min"),
    ("Uji keluaran terdeteksi", ambil("Uji keluaran (8 hari)", r"(\d+)/", 0), "sum"),
    ("Uji keluaran (jumlah perintah)", ambil("Uji keluaran (8 hari)", r"/(\d+)", 0), "sum"),
]
DREF = {}
for label, (v1, v2), agr in ukuran:
    tulis(D, b, 1, label)
    tulis(D, b, 2, v1, "0.0" if "Tegangan" in label else "#,##0", masukan=True)
    tulis(D, b, 3, v2, "0.0" if "Tegangan" in label else "#,##0", masukan=True)
    tulis(D, b, 4, f"=SUM(B{b}:C{b})" if agr == "sum" else f"=MIN(B{b}:C{b})", "0.0" if "Tegangan" in label else "#,##0")
    DREF[label] = (f"Diagnostik!$B${b}:$C${b}", f"Diagnostik!$D${b}")
    b += 1
tulis(D, b, 1, "Ambang tegangan aki (V)")
tulis(D, b, 2, 12.2, "0.0", masukan=True)
D.cell(b, 3, "data_monitoring.md Bagian 11, K-08").font = f(9, color=TINTA2)
DREF["ambang_v"] = f"Diagnostik!$B${b}"

# ================================================================ KPI
KP = L["KPI"]
judul_lembar(KP, "KPI dan status warna (RAG)",
             "Arah 'naik' = makin besar makin baik; 'turun' = makin kecil makin baik. Status dihitung dari ambang hijau dan batas kuning. Slide 11 hlm. 6-10; PMBOK 7 §2.7.1.1 dan §2.7.3.1.")
kepala_tabel(KP, 4, ["ID", "Kelompok", "KPI", "Rumus/sumber", "Target", "Arah", "Ambang hijau", "Batas kuning", "Aktual", "Status", "Jenis", "Catatan"],
             [6, 20, 26, 40, 16, 7, 10, 10, 10, 9, 9, 56])
KPI_RUMUS = {
    "K-01": (f"={EV_['SPI']}", INDEKS),
    "K-02": (f"={EV_['CPI']}", INDEKS),
    "K-03": (f'=COUNTIFS(Milestone!$I$5:$I${M_AKHIR},"Selesai tepat waktu")/COUNTIFS(Milestone!$C$5:$C${M_AKHIR},"<="&{REF["T"]})', "0%"),
    "K-04": (f'=COUNTIFS(Risiko!$J${R_AWAL}:$J${R_AKHIR},"High",Risiko!$K${R_AWAL}:$K${R_AKHIR},"Aktif")', "0"),
    "K-05": (f'=COUNTIFS(Issues!$I${I_AWAL}:$I${I_AKHIR},"Ya",Issues!$G${I_AWAL}:$G${I_AKHIR},"<>Selesai")', "0"),
    "K-06": (f"={DREF['Pesan MQTT dikirim'][1]}/({DREF['Pesan MQTT dikirim'][1]}+{DREF['Pesan MQTT gagal'][1]})", "0.0%"),
    "K-07": (f"={DREF['MQTT putus'][1]}/{DREF['Hari uji'][1]}", "0.00"),
    "K-08": (f'=COUNTIF({DREF["Tegangan aki minimum (V)"][0]},">="&{DREF["ambang_v"]})/COUNT({DREF["Tegangan aki minimum (V)"][0]})', "0%"),
    "K-09": (f"={DREF['Uji keluaran terdeteksi'][1]}/{DREF['Uji keluaran (jumlah perintah)'][1]}", "0.0%"),
}


def ambang(teks, ambil_terakhir=False):
    t = teks.replace("−", "-")
    nilai = [float(x.replace(",", ".")) for x in re.findall(r"\d+(?:,\d+)?", t)]
    v = nilai[-1] if ambil_terakhir else nilai[0]
    return v / 100 if "%" in t else v


KPI_BARIS = {}
for n, r in enumerate(KPI):
    b = 5 + n
    kid, kel, nama, rumus, target, hijau, kuning, merah, aktual, status, jenis, catatan = r
    naik = "≥" in hijau or (hijau.strip() == "100%")
    tulis(KP, b, 1, kid)
    tulis(KP, b, 2, kel)
    tulis(KP, b, 3, nama)
    tulis(KP, b, 4, rumus).font = f(9, color=TINTA2)
    tulis(KP, b, 5, target)
    tulis(KP, b, 6, "naik" if naik else "turun", masukan=True)
    tulis(KP, b, 7, ambang(hijau), KPI_RUMUS[kid][1], masukan=True)
    tulis(KP, b, 8, ambang(kuning, ambil_terakhir=not naik), KPI_RUMUS[kid][1], masukan=True)
    tulis(KP, b, 9, KPI_RUMUS[kid][0], KPI_RUMUS[kid][1])
    tulis(KP, b, 10, f'=IF(F{b}="naik",IF(I{b}>=G{b},"Hijau",IF(I{b}>=H{b},"Kuning","Merah")),IF(I{b}<=G{b},"Hijau",IF(I{b}<=H{b},"Kuning","Merah")))')
    tulis(KP, b, 11, jenis)
    tulis(KP, b, 12, catatan).alignment = Alignment(wrap_text=True)
    KPI_BARIS[kid] = b
KP_AKHIR = 5 + len(KPI) - 1

# ================================================================ pewarnaan status (dipakai di semua lembar)
TEKS_PUTIH = Font(name=FONT, color="FFFFFF", bold=True)
TEKS_HITAM = Font(name=FONT, color="0B0B0B", bold=True)
STATUS_WARNA = [  # teks -> (isi, font)
    ("Hijau", HIJAU, TEKS_PUTIH), ("Kuning", KUNING, TEKS_HITAM), ("Merah", MERAH, TEKS_PUTIH),
    ("Selesai tepat waktu", HIJAU, TEKS_PUTIH), ("On-track", HIJAU, TEKS_PUTIH), ("Selesai terlambat", KUNING, TEKS_HITAM),
    ("Delayed", KUNING, TEKS_HITAM), ("Kritis", MERAH, TEKS_PUTIH),
    ("High", MERAH, TEKS_PUTIH), ("Medium", KUNING, TEKS_HITAM), ("Low", HIJAU, TEKS_PUTIH),
]


def warnai(ws, rentang):
    for teks, warna, font in STATUS_WARNA:
        ws.conditional_formatting.add(rentang, CellIsRule(operator="equal", formula=[f'"{teks}"'], fill=isi(warna), font=font))


warnai(KP, f"J5:J{KP_AKHIR}")
warnai(M, f"I5:I{M_AKHIR}")
warnai(R, f"J{R_AWAL}:J{R_AKHIR}")

# ================================================================ Catatan
C = L["Catatan"]
judul_lembar(C, "Catatan, legenda, dan rujukan", "")
C.column_dimensions["A"].width = 130
catatan = [
    ("Isi", True),
    ("Dashboard monitoring proyek SPDC (Sistem Peringatan Dini Cuaca Publik Berbasis IoT), Tugas 3 IT Project Management, topik IoT Monitoring.", False),
    ("Semua angka adalah SIMULASI kondisi proyek pada tanggal status, disusun dari baseline Tugas 2 (WBS, jadwal, Risk Register).", False),
    ("Kelompok: Eka Putra Kurnia (25.55.2927), Erlisnawati (25.55.2882), Sri Rejeki (25.55.2906). Dosen pengampu: Melwin Syafrizal, S.Kom., M.Eng., Ph.D.", False),
    ("Baseline Tugas 2 disusun oleh Eka Putra Kurnia, Erlisnawati, Sri Rejeki, dan Cucu Tri Eka Yuliana.", False),
    ("", False),
    ("Legenda", True),
    ("Teks biru = angka/isian masukan (diambil dari data_monitoring.md). Teks hitam = rumus Excel; jangan diketik manual.", False),
    ("Warna status: Hijau = sesuai target; Kuning = waspada; Merah = perlu tindakan. Setiap warna selalu disertai teks statusnya.", False),
    ("Warna seri grafik: biru = PV (rencana), oranye = EV (nilai hasil), hijau tosca = AC (biaya aktual), sama di semua grafik.", False),
    ("", False),
    ("Asumsi utama (rincian: tugas3/draf/data_monitoring.md)", True),
    ("Kalender: Senin-Jumat, libur nasional tidak dilewati (sama dengan Gantt ClickUp Tugas 2) [CEK].", False),
    ("Biaya tiap work package disebar merata sepanjang durasinya (PV, EV, dan AC).", False),
    ("% selesai diukur dari hasil fisik (unit dirakit, skenario uji lulus); 1.1.2 dan 1.1.3 sebagai level of effort.", False),
    ("Cadangan kontinjensi 5% dari BAC dipegang manajer proyek, di luar BAC. Cadangan manajemen tidak dimodelkan.", False),
    ("", False),
    ("Rujukan", True),
    ("Syafrizal, M. (2026). Monitoring and Controlling: KPI - EVM - Risk Monitoring - Dashboard [slide Pertemuan 11]. Universitas Amikom Yogyakarta.", False),
    ("PMI (2008). PMBOK Guide 4th ed.: §4.5 (hlm. 93), §6.5.2.7 (hlm. 156-157), §6.6 (hlm. 160), §7.1.2.6 (hlm. 173), §7.2.3.1 (hlm. 178), §7.3 (hlm. 179-187), §11.6 (hlm. 308).", False),
    ("PMI (2021). PMBOK Guide 7th ed.: §2.7.1.1 KPI (Guide hlm. 95), §2.7.3.1 Dashboards (Guide hlm. 106).", False),
]
for i, (t, tebal) in enumerate(catatan, start=4):
    C.cell(i, 1, t).font = f(bold=tebal)
    C.cell(i, 1).alignment = Alignment(wrap_text=True)

# ================================================================ DASHBOARD
S = ws_dash
S.sheet_view.showGridLines = False
S.sheet_view.zoomScale = 80
NKOL = 24
for k in range(1, NKOL + 1):
    S.column_dimensions[huruf(k)].width = 7.6
for r_ in range(1, 90):
    S.row_dimensions[r_].height = 16


def gabung(baris, k1, k2, nilai=None, fmt=None, font=None, rata="left", bungkus=False, isi_=None, bingkai=False, baris2=None):
    baris2 = baris2 or baris
    if k2 > k1 or baris2 > baris:
        S.merge_cells(start_row=baris, start_column=k1, end_row=baris2, end_column=k2)
    c = S.cell(baris, k1, nilai)
    c.font = font or f()
    c.alignment = Alignment(horizontal=rata, vertical="center", wrap_text=bungkus)
    if fmt:
        c.number_format = fmt
    if isi_:
        for rr in range(baris, baris2 + 1):
            for kk in range(k1, k2 + 1):
                S.cell(rr, kk).fill = isi(isi_)
    if bingkai:
        for rr in range(baris, baris2 + 1):
            for kk in range(k1, k2 + 1):
                S.cell(rr, kk).border = Border(bottom=tipis)
    return c


def judul_bagian(baris, k1, k2, teks):
    gabung(baris, k1, k2, teks, font=f(11, bold=True))
    for kk in range(k1, k2 + 1):
        S.cell(baris, kk).border = Border(bottom=garis_bawah)


def kepala(baris, potongan):
    """potongan: list (k1, k2, teks, rata)."""
    for k1, k2, teks, rata in potongan:
        gabung(baris, k1, k2, teks, font=f(9, bold=True, color=TINTA2), rata=rata, isi_=KEPALA)


# ---- judul
gabung(1, 1, NKOL, "Dashboard Monitoring Proyek SPDC: Sistem Peringatan Dini Cuaca Publik Berbasis IoT", font=f(16, bold=True))
S.row_dimensions[1].height = 26
gabung(2, 1, 3, "Tanggal status:", font=f(10, color=TINTA2))
gabung(2, 4, 8, f"={REF['tgl_status']}", fmt=TANGGAL_PANJANG, font=f(10, bold=True))
gabung(2, 9, 13, f'="Minggu ke-"&{REF["minggu"]}&" dari "&ROUNDUP({REF["selesai"]}/5,0)&" · hari kerja ke-"&{REF["T"]}', font=f(10))
gabung(2, 14, 18, f"Sponsor: {SPONSOR.split(' (')[0]} · Topik: IoT Monitoring", font=f(10, color=TINTA2))
gabung(2, 19, NKOL, "Data simulasi (Tugas 3 ITPM)", font=f(9, italic=True, color=TINTA2), rata="right")
gabung(3, 1, 3, "Kondisi:", font=f(10, color=TINTA2))
gabung(3, 4, 13, "=EVM!$D$27", font=f(10, bold=True, color=MERAH))
gabung(3, 14, 15, "Warna:", font=f(9, color=TINTA2), rata="right")
for k, (t, w, fo) in zip((16, 18, 20), (("Hijau", HIJAU, TEKS_PUTIH), ("Kuning", KUNING, TEKS_HITAM), ("Merah", MERAH, TEKS_PUTIH))):
    c = gabung(3, k, k + 1, t, rata="center", isi_=w)
    c.font = Font(name=FONT, size=9, bold=True, color=fo.color)
gabung(3, 22, NKOL, "sesuai / waspada / tindakan", font=f(8, color=TINTA2))

# nama fase ringkas untuk dashboard (nama lengkap ada di lembar Per_Fase)
FASE_PENDEK = {"1.1": "Manajemen", "1.2": "Analisis", "1.3": "Desain", "1.4": "Pengadaan", "1.5": "Perangkat lunak",
               "1.6": "Perangkat IoT", "1.7": "Pengujian", "1.8": "Pemasangan"}
assert set(FASE_PENDEK) == {k for k, _ in FASE}

# ---- 1. Progress (kiri atas)
judul_bagian(5, 1, 8, "1. Progress Proyek")
# data gauge di kolom tersembunyi (Z..AB)
S["Z5"] = "Gauge"
S["Z6"] = f"={EV_['pct']}"
S["Z7"] = "=1-Z6"
S["Z8"] = 1
for c_ in ("Z6", "Z7"):
    S[c_].number_format = PERSEN
gauge = DoughnutChart(holeSize=62, firstSliceAng=270)
gauge.add_data(Reference(S, min_col=26, min_row=6, max_row=8), titles_from_data=False)
s = gauge.series[0]
for idx, warna in ((0, W_EV), (1, GRID)):
    pt = DataPoint(idx=idx)
    pt.graphicalProperties.solidFill = warna
    pt.graphicalProperties.line.solidFill = "FFFFFF"
    s.dPt.append(pt)
pt = DataPoint(idx=2)
pt.graphicalProperties.noFill = True
pt.graphicalProperties.line.noFill = True
s.dPt.append(pt)
gauge.legend = None
gauge.visible_cells_only = False  # data gauge ada di kolom tersembunyi
gauge.title = None
gauge.roundedCorners = False
gauge.width, gauge.height = 6.0, 5.8
# latar transparan: separuh bawah donat (tak terlihat) jatuh di atas sel angka progres
gauge.graphical_properties = GraphicalProperties(noFill=True, ln=LineProperties(noFill=True))
gauge.plot_area.graphicalProperties = GraphicalProperties(noFill=True)
S.add_chart(gauge, "A6")
gabung(12, 1, 4, f"={EV_['pct']}", fmt=PERSEN, font=f(20, bold=True), rata="center", baris2=13)
gabung(14, 1, 4, "selesai (EV / BAC)", font=f(9, color=TINTA2), rata="center")
gabung(15, 1, 4, f'="Rencana: "&ROUND({EV_["pct_rencana"]}*100,1)&"%"', font=f(10, bold=True, color=W_PV), rata="center")
gabung(16, 1, 4, f'="Selisih: "&ROUND(({EV_["pct"]}-{EV_["pct_rencana"]})*100,1)&" poin"', font=f(9, color=TINTA2), rata="center")
# progres per fase
kepala(6, [(5, 6, "Fase", "left"), (7, 7, "Renc.", "right"), (8, 8, "Aktual", "right")])
for n, (kode, nama) in enumerate(FASE):
    b = 7 + n
    pb = 5 + n
    gabung(b, 5, 6, f"{kode} {FASE_PENDEK[kode]}", font=f(8))
    c = S.cell(b, 7, f"=Per_Fase!$J${pb}")
    c.number_format = "0%"
    c.font = f(8, color=TINTA2)
    c = S.cell(b, 8, f"=Per_Fase!$K${pb}")
    c.number_format = "0%"
    c.font = f(8, bold=True)
S.conditional_formatting.add("H7:H14", DataBarRule(start_type="num", start_value=0, end_type="num", end_value=1, color=W_EV, showValue=True))
gabung(15, 5, 8, "Batang = % selesai fase (EV/BAC fase)", font=f(7, italic=True, color=TINTA2))

# ---- 3. EVM (tengah atas)
judul_bagian(5, 10, 17, "3. Earned Value Management (EVM)")
kepala(6, [(10, 11, "Ukuran", "left"), (12, 13, "Nilai", "right"), (14, 17, "Interpretasi", "left")])
baris_evm = [("BAC", "BAC", RP, None), ("PV", "PV", RP, None), ("EV", "EV", RP, None), ("AC", "AC", RP, None),
             ("SV = EV − PV", "SV", RP, "EVM!$D$9"), ("CV = EV − AC", "CV", RP, "EVM!$D$10"),
             ("SPI = EV / PV", "SPI", INDEKS, "EVM!$D$11"), ("CPI = EV / AC", "CPI", INDEKS, "EVM!$D$12")]
ket_dasar = {"BAC": "Total anggaran baseline", "PV": "Nilai yang seharusnya selesai", "EV": "Nilai pekerjaan yang selesai", "AC": "Biaya yang sudah keluar"}
for n, (lab, kunci, fmt, interp) in enumerate(baris_evm):
    b = 7 + n
    gabung(b, 10, 11, lab, font=f(9, bold=kunci in ("SPI", "CPI")))
    c = gabung(b, 12, 13, f"={EV_[kunci]}", fmt=fmt, font=f(9, bold=kunci in ("SPI", "CPI")), rata="right")
    gabung(b, 14, 17, f"={interp}" if interp else ket_dasar[kunci], font=f(8, color=TINTA2), bungkus=True)
    for kk in range(10, 18):
        S.cell(b, kk).border = Border(bottom=tipis)
for kunci, b in (("SV", 11), ("CV", 12)):
    S.conditional_formatting.add(f"L{b}", CellIsRule(operator="lessThan", formula=["0"], font=Font(name=FONT, size=9, color=MERAH, bold=True)))
for b in (13, 14):
    S.conditional_formatting.add(f"L{b}", CellIsRule(operator="lessThan", formula=["1"], font=Font(name=FONT, size=9, color=MERAH, bold=True)))
gabung(15, 10, 17, "Interpretasi: slide 11 hlm. 14-17", font=f(7, italic=True, color=TINTA2))

# ---- Kurva S (kanan atas)
judul_bagian(5, 19, NKOL, "Kurva S per minggu (kumulatif, Rp juta)")
kurva = LineChart()
kurva.height, kurva.width = 6.2, 9.4
for kolom, warna, nama_seri, akhir in ((4, W_PV, "PV (rencana)", K_AKHIR), (5, W_EV, "EV (nilai hasil)", baris_status), (6, W_AC, "AC (biaya aktual)", baris_status)):
    ref = Reference(K, min_col=kolom, min_row=5, max_row=akhir)
    kurva.add_data(ref, titles_from_data=False)
    seri = kurva.series[-1]
    seri.tx = SeriesLabel(v=nama_seri)
    seri.graphicalProperties.line.solidFill = warna
    seri.graphicalProperties.line.width = 25400
    seri.smooth = False
    seri.marker.symbol = "none"
kurva.set_categories(Reference(K, min_col=1, min_row=5, max_row=K_AKHIR))
kurva.y_axis.numFmt = '#,##0,,'
kurva.y_axis.majorGridlines.spPr = GraphicalProperties(ln=LineProperties(solidFill=GRID))
kurva.x_axis.title = None
kurva.y_axis.title = None
kurva.x_axis.delete = False
kurva.y_axis.delete = False
kurva.legend.position = "b"
kurva.legend.overlay = False
kurva.roundedCorners = False
kurva.graphical_properties = GraphicalProperties(ln=LineProperties(noFill=True))
S.add_chart(kurva, "S6")

# ---- 2. KPI (kiri tengah)
judul_bagian(18, 1, 12, "2. KPI (target vs aktual)")
kepala(19, [(1, 1, "ID", "left"), (2, 4, "KPI", "left"), (5, 5, "Jenis", "left"), (6, 7, "Target", "left"), (8, 8, "Aktual", "right"),
            (9, 9, "Status", "center"), (10, 12, "Catatan", "left")])
for n, r in enumerate(KPI):
    b = 20 + n
    kid = r[0]
    kb = KPI_BARIS[kid]
    gabung(b, 1, 1, kid, font=f(8, color=TINTA2))
    gabung(b, 2, 4, f"=KPI!$C${kb}", font=f(9))
    gabung(b, 5, 5, f"=KPI!$K${kb}", font=f(7, color=TINTA2))
    gabung(b, 6, 7, f"=KPI!$E${kb}", font=f(8, color=TINTA2))
    gabung(b, 8, 8, f"=KPI!$I${kb}", fmt=KPI_RUMUS[kid][1], font=f(9, bold=True), rata="right")
    gabung(b, 9, 9, f"=KPI!$J${kb}", font=f(8, bold=True), rata="center")
    gabung(b, 10, 12, f"=KPI!$L${kb}", font=f(7, color=TINTA2), bungkus=True)
    S.row_dimensions[b].height = 22
    for kk in range(1, 13):
        if kk != 9:
            S.cell(b, kk).border = Border(bottom=tipis)
KPI_D_AKHIR = 20 + len(KPI) - 1
warnai(S, f"I20:I{KPI_D_AKHIR}")
gabung(KPI_D_AKHIR + 1, 1, 12, "K-01–K-05: KPI proyek. K-06–K-09: KPI produk dari data diagnostik dua prototipe (uji ketahanan 14 hari). "
       "Leading = tanda dini; Lagging = hasil yang sudah terjadi.", font=f(7, italic=True, color=TINTA2), bungkus=True)
S.row_dimensions[KPI_D_AKHIR + 1].height = 22

# ---- 5. Schedule Status (kanan tengah)
judul_bagian(18, 14, NKOL, "5. Schedule Status (milestone)")
kepala(19, [(14, 14, "Kode", "left"), (15, 18, "Milestone", "left"), (19, 19, "Rencana", "center"), (20, 21, "Aktual / perkiraan", "center"),
            (22, 22, "Selisih", "center"), (23, NKOL, "Status", "center")])
for n in range(len(MILESTONE)):
    b = 20 + n
    mb = 5 + n
    gabung(b, 14, 14, f"=Milestone!$A${mb}", font=f(9, bold=True))
    gabung(b, 15, 18, f"=Milestone!$B${mb}", font=f(9))
    gabung(b, 19, 19, f"=Milestone!$D${mb}", fmt="dd/mm", font=f(9), rata="center")
    gabung(b, 20, 21, f"=Milestone!$F${mb}", fmt="dd/mm/yyyy", font=f(9, bold=True), rata="center")
    gabung(b, 22, 22, f"=Milestone!$G${mb}", fmt='+0" hk";-0" hk";0', font=f(9), rata="center")
    gabung(b, 23, NKOL, f"=Milestone!$I${mb}", font=f(8, bold=True), rata="center")
    S.row_dimensions[b].height = 22
    for kk in range(14, 23):
        S.cell(b, kk).border = Border(bottom=tipis)
MS_D_AKHIR = 20 + len(MILESTONE) - 1
warnai(S, f"W20:W{MS_D_AKHIR}")
gabung(MS_D_AKHIR + 1, 14, NKOL, f'="hk = hari kerja. Perkiraan tanpa tindakan korektif. Cadangan waktu "&{REF["cad_waktu"]}&" hari: batas hari kerja ke-"&{REF["batas"]}&" ("&DAY(WORKDAY({REF["mulai"]},{REF["batas"]}-1))&"/"&MONTH(WORKDAY({REF["mulai"]},{REF["batas"]}-1))&"/"&YEAR(WORKDAY({REF["mulai"]},{REF["batas"]}-1))&")."',
       font=f(7, italic=True, color=TINTA2), bungkus=True)
S.row_dimensions[MS_D_AKHIR + 1].height = 22

# ---- 4. Risk Status (kiri bawah) + heatmap
y = 32
judul_bagian(y, 1, 12, "4. Risk Status")
kepala(y + 1, [(1, 1, "ID", "left"), (2, 6, "Risiko", "left"), (7, 7, "Skor", "center"), (8, 8, "Level", "center"), (9, 9, "Tren", "center"),
               (10, 12, "Mitigasi", "left")])
# urutan tampilan: aktif menurut skor kini (tinggi dulu), lalu yang ditutup
urut = sorted(range(len(RISIKO)), key=lambda i: (RISIKO[i][10] != "Aktif", -(angka(RISIKO[i][8]) or 0)))
for n, i in enumerate(urut):
    b = y + 2 + n
    rb = R_AWAL + i
    aktif = RISIKO[i][10] == "Aktif"
    warna_teks = TINTA if aktif else ABU
    gabung(b, 1, 1, f"=Risiko!$A${rb}", font=f(8, bold=True, color=warna_teks))
    gabung(b, 2, 6, f"=Risiko!$B${rb}", font=f(8, color=warna_teks))
    gabung(b, 7, 7, f"=Risiko!$I${rb}", fmt="0", font=f(8, color=warna_teks), rata="center")
    gabung(b, 8, 8, f'=IF(Risiko!$K${rb}="Aktif",Risiko!$J${rb},"Ditutup")', font=f(8, bold=True, color=warna_teks), rata="center")
    gabung(b, 9, 9, f"=Risiko!$M${rb}", font=f(8, color=warna_teks), rata="center")
    gabung(b, 10, 12, f"=Risiko!$L${rb}", font=f(7, color=warna_teks), bungkus=True)
    S.row_dimensions[b].height = 20
    for kk in range(1, 13):
        if kk != 8:
            S.cell(b, kk).border = Border(bottom=tipis)
RK_AKHIR = y + 2 + len(RISIKO) - 1
warnai(S, f"H{y + 2}:H{RK_AKHIR}")
for b in range(y + 2, RK_AKHIR + 1):
    S.conditional_formatting.add(f"I{b}", CellIsRule(operator="equal", formula=['"Naik"'], font=Font(name=FONT, size=8, bold=True, color=MERAH)))
gabung(RK_AKHIR + 1, 1, 12, '="Aktif: "&COUNTIFS(Risiko!$K$5:$K$' + str(R_AKHIR) + ',"Aktif")&" risiko ("&COUNTIFS(Risiko!$J$5:$J$' + str(R_AKHIR) + ',"High",Risiko!$K$5:$K$' + str(R_AKHIR) + ',"Aktif")&" High, "&COUNTIFS(Risiko!$J$5:$J$' + str(R_AKHIR) + ',"Medium",Risiko!$K$5:$K$' + str(R_AKHIR) + ',"Aktif")&" Medium, "&COUNTIFS(Risiko!$J$5:$J$' + str(R_AKHIR) + ',"Low",Risiko!$K$5:$K$' + str(R_AKHIR) + ',"Aktif")&" Low). Skor = Kemungkinan × Dampak (1–25)."',
       font=f(7, italic=True, color=TINTA2))

# heatmap 5x5 (tengah bawah): baris = kemungkinan 5..1, kolom = dampak 1..5
judul_bagian(y, 14, 19, "Risk heatmap (risiko aktif)")
gabung(y + 1, 14, 14, "K \\ D", font=f(8, bold=True, color=TINTA2), rata="center")
for d in range(1, 6):
    gabung(y + 1, 14 + d, 14 + d, d, font=f(8, bold=True, color=TINTA2), rata="center")
for n, k in enumerate(range(5, 0, -1)):
    b = y + 2 + n
    S.row_dimensions[b].height = 20
    gabung(b, 14, 14, k, font=f(8, bold=True, color=TINTA2), rata="center")
    for d in range(1, 6):
        skor = k * d
        zona, fo = ((MERAH, "FFFFFF") if skor >= 13 else (KUNING, "0B0B0B") if skor >= 6 else (HIJAU, "FFFFFF"))
        bagian = "&".join(f'IF(AND(Risiko!$K${rb}="Aktif",Risiko!$G${rb}={k},Risiko!$H${rb}={d}),Risiko!$A${rb}&" ","")' for rb in range(R_AWAL, R_AKHIR + 1))
        c = S.cell(b, 14 + d, f"=TRIM({bagian})")
        c.fill = isi(zona)
        c.font = Font(name=FONT, size=7, bold=True, color=fo)
        c.alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)
        c.border = Border(left=Side(style="thin", color="FFFFFF"), right=Side(style="thin", color="FFFFFF"),
                          top=Side(style="thin", color="FFFFFF"), bottom=Side(style="thin", color="FFFFFF"))
gabung(y + 7, 14, 19, "K = kemungkinan (baris), D = dampak (kolom)", font=f(7, italic=True, color=TINTA2))
for (t, w, fo), b in zip((("High (13–25)", MERAH, "FFFFFF"), ("Medium (6–12)", KUNING, "0B0B0B"), ("Low (1–5)", HIJAU, "FFFFFF")), (y + 8, y + 9, y + 10)):
    c = gabung(b, 15, 17, t, rata="center", isi_=w)
    c.font = Font(name=FONT, size=8, bold=True, color=fo)

# ---- Issues (kanan bawah)
judul_bagian(y, 21, NKOL, "Issues terbuka")
for n in range(len(ISSUES)):
    b = y + 1 + 2 * n
    ib = I_AWAL + n
    gabung(b, 21, 21, f"=Issues!$A${ib}", font=f(8, bold=True))
    gabung(b, 22, NKOL, f'=Issues!$G${ib}&" · "&Issues!$E${ib}', font=f(7, color=TINTA2), rata="right")
    gabung(b + 1, 21, NKOL, f"=LEFT(Issues!$B${ib},95)&IF(LEN(Issues!$B${ib})>95,\"…\",\"\")", font=f(7), bungkus=True)
    S.row_dimensions[b + 1].height = 30

# ---- 6. Budget Status (bawah)
z = RK_AKHIR + 3
judul_bagian(z, 1, 9, "6. Budget Status")
kepala(z + 1, [(1, 4, "Ukuran", "left"), (5, 7, "Nilai", "right"), (8, 9, "vs BAC", "right")])
anggaran = [("BAC (anggaran baseline)", "BAC", True), ("AC s/d status (biaya aktual)", "AC", False), ("EAC (1) = AC + (BAC − EV)", "EAC1", False),
            ("EAC (2) = BAC / CPI  ← utama", "EAC2", True), ("EAC (3) = AC + (BAC − EV)/(CPI×SPI)", "EAC3", False),
            ("ETC = EAC (2) − AC", "ETC", False), ("VAC = BAC − EAC (2)", "VAC", True), ("Cadangan kontinjensi", "cadangan", False),
            ("Anggaran proyek (BAC + cadangan)", "anggaran", False), ("TCPI (untuk tetap dalam BAC)", "TCPI", False)]
for n, (lab, kunci, tebal) in enumerate(anggaran):
    b = z + 2 + n
    gabung(b, 1, 4, lab, font=f(8, bold=tebal))
    gabung(b, 5, 7, f"={EV_[kunci]}", fmt=INDEKS if kunci == "TCPI" else RP, font=f(9, bold=tebal), rata="right")
    if kunci not in ("TCPI", "BAC"):
        gabung(b, 8, 9, f"={EV_[kunci]}/{EV_['BAC']}", fmt="0.0%", font=f(8, color=TINTA2), rata="right")
    for kk in range(1, 10):
        S.cell(b, kk).border = Border(bottom=tipis)
BG_AKHIR = z + 2 + len(anggaran) - 1
S.conditional_formatting.add(f"E{z + 8}", CellIsRule(operator="lessThan", formula=["0"], font=Font(name=FONT, size=9, color=MERAH, bold=True)))
gabung(BG_AKHIR + 1, 1, 9, "=EVM!$D$26", font=f(8, bold=True, color=MERAH), bungkus=True)
S.row_dimensions[BG_AKHIR + 1].height = 22

judul_bagian(z, 11, NKOL, "Anggaran per fase s/d tanggal status (Rp juta): rencana (PV), nilai hasil (EV), aktual (AC)")
batang = BarChart()
batang.type = "col"
batang.grouping = "clustered"
batang.overlap = -10
batang.gapWidth = 60
batang.height, batang.width = 5.9, 21.6
for kolom, warna, nama_seri in ((4, W_PV, "PV (rencana)"), (5, W_EV, "EV (nilai hasil)"), (6, W_AC, "AC (biaya aktual)")):
    batang.add_data(Reference(PF, min_col=kolom, min_row=5, max_row=PF_AKHIR), titles_from_data=False)
    seri = batang.series[-1]
    seri.tx = SeriesLabel(v=nama_seri)
    seri.graphicalProperties.solidFill = warna
    seri.graphicalProperties.line.solidFill = "FFFFFF"
batang.set_categories(Reference(PF, min_col=1, min_row=5, max_row=PF_AKHIR))
batang.y_axis.numFmt = '#,##0,,'
batang.y_axis.majorGridlines.spPr = GraphicalProperties(ln=LineProperties(solidFill=GRID))
batang.x_axis.delete = False
batang.y_axis.delete = False
batang.legend.position = "b"
batang.legend.overlay = False
batang.roundedCorners = False
batang.graphical_properties = GraphicalProperties(ln=LineProperties(noFill=True))
S.add_chart(batang, f"K{z + 1}")
gabung(BG_AKHIR + 1, 11, NKOL, "Fase: 1.1 Manajemen · 1.2 Analisis · 1.3 Desain · 1.4 Pengadaan · 1.5 Perangkat lunak server · 1.6 Perangkat IoT · 1.7 Pengujian · 1.8 Pemasangan",
       font=f(7, italic=True, color=TINTA2))

# ---- Analisis PM (paling bawah)
a = BG_AKHIR + 3
judul_bagian(a, 1, NKOL, "Analisis Manajer Proyek dan tindakan korektif [USULAN]")
bag13 = md[md.index("## 13. Analisis"):md.index("## 14.")]
kesimpulan = [polos(x[2:]) for x in bag13.split("**Tindakan korektif**")[0].splitlines() if x.startswith("- ")]
tindakan = [sel(x) for x in bag13.split("**Tindakan korektif**")[1].splitlines() if re.match(r"\| \d \|", x)]
for n, t in enumerate(kesimpulan):
    gabung(a + 1 + n, 1, 11, "• " + t, font=f(8), bungkus=True, baris2=None)
    S.row_dimensions[a + 1 + n].height = 32
for n, t in enumerate(tindakan):
    teks = f"{t[0]}. {polos(t[1])} ({polos(t[2]).split(' (')[0]})"
    gabung(a + 1 + n, 13, NKOL, teks, font=f(8), bungkus=True)
    S.row_dimensions[a + 1 + n].height = max(S.row_dimensions[a + 1 + n].height or 16, 32)
A_AKHIR = a + max(len(kesimpulan), len(tindakan))
gabung(A_AKHIR + 1, 1, NKOL, "Sumber angka: lembar EVM, KPI, Milestone, Risiko, Issues, Diagnostik (rumus). Data simulasi berbasis baseline Tugas 2. "
       "Proses PMBOK 4: Control Schedule §6.6, Control Costs §7.3, Monitor and Control Risks §11.6, Perform Integrated Change Control §4.5.",
       font=f(7, italic=True, color=TINTA2), bungkus=True)
S.row_dimensions[A_AKHIR + 1].height = 22

# kolom bantu gauge disembunyikan
for k in ("Z", "AA"):
    S.column_dimensions[k].hidden = True

# ---- pengaturan cetak: Dashboard satu halaman A3 tegak; lembar lain A4 lanskap
for ws in wb.worksheets:
    ws.page_setup.orientation = "portrait" if ws is S else "landscape"
    ws.page_setup.paperSize = ws.PAPERSIZE_A3 if ws is S else ws.PAPERSIZE_A4
    ws.page_setup.fitToWidth = 1
    ws.page_setup.fitToHeight = 1 if ws is S else 0
    ws.sheet_properties.pageSetUpPr.fitToPage = True
    ws.page_margins = PageMargins(left=0.3, right=0.3, top=0.4, bottom=0.4)
S.print_area = f"A1:{huruf(NKOL)}{A_AKHIR + 1}"

HASIL.parent.mkdir(exist_ok=True)
wb.save(HASIL)
print("Tersimpan:", HASIL)
