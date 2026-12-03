"""Membuat slide presentasi Tugas 3 (Dashboard Monitoring Proyek SPDC), ±10 menit, 3 penyaji.

11 slide dipresentasikan + 2 slide lampiran (daftar istilah, daftar pustaka); tanpa sesi tanya jawab.
Penyaji: Eka (slide 1–3 pembuka, 10–11 analisis dan penutup), Erlisnawati (4–6: progres, KPI, jadwal, risiko),
Sri Rejeki (7–9: EVM, kurva S, anggaran).
Naskah tiap slide ada di catatan pembicara (speaker notes).

Disalin dari tugas2/draf/buat_slide.py (pembantu gambar dan gaya) lalu isinya diganti.

Jalankan dengan venv mata kuliah (berisi python-pptx dan Pillow), setelah potong_gambar.py:
    .venv/bin/python tugas3/draf/buat_slide.py

Hasil: tugas3/hasil/Tugas3_Dashboard_SPDC_Slide.pptx dan .pdf (PDF dibuat dengan LibreOffice).
Angka diambil dari data_monitoring.md (data induk), jadi selalu sama dengan Excel dan laporan.
"""
import re
import subprocess
from decimal import ROUND_HALF_UP, Decimal
from pathlib import Path

from PIL import Image
from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
from pptx.util import Inches, Pt

DRAF = Path(__file__).resolve().parent
TUGAS = DRAF.parent
HASIL = TUGAS / "hasil"
GAMBAR = DRAF / "gambar"
LOGO = TUGAS.parent / "tugas1" / "sumber" / "logo_amikom.png"
OUT = HASIL / "Tugas3_Dashboard_SPDC_Slide.pptx"

PUTIH = RGBColor(0xFF, 0xFF, 0xFF)
NAVY = RGBColor(0x1B, 0x2A, 0x4A)
TINTA = RGBColor(0x1F, 0x1F, 0x1F)
ABU = RGBColor(0x52, 0x51, 0x4E)
REDUP = RGBColor(0x89, 0x87, 0x81)
BIRU = RGBColor(0x2A, 0x78, 0xD6)
BIRU_MUDA = RGBColor(0xEA, 0xF2, 0xFC)
MERAH = RGBColor(0xD0, 0x3B, 0x3B)
MERAH_MUDA = RGBColor(0xFB, 0xEA, 0xEA)
KUNING_MUDA = RGBColor(0xFF, 0xF4, 0xD6)
HIJAU_MUDA = RGBColor(0xE3, 0xF5, 0xE6)
ABU_MUDA = RGBColor(0xF3, 0xF3, 0xF1)
# warna seri dashboard: PV biru, EV oranye, AC hijau tosca
W_PV, W_EV, W_AC = RGBColor(0x25, 0x7D, 0xE0), RGBColor(0xF4, 0x72, 0x30), RGBColor(0x00, 0xB8, 0x94)
JUDUL_FONT, ISI_FONT = "Cambria", "Calibri"

# ---------- Data dari data induk ----------
md = (DRAF / "data_monitoring.md").read_text(encoding="utf8")


def sel(baris):
    return [c.strip() for c in baris.strip().strip("|").split("|")]


def bersih(c):
    return c.replace("*", "").strip()


def ambil_tabel(kepala):
    blok = []
    for b in md[md.index(kepala):].splitlines():
        if not b.startswith("|"):
            break
        blok.append([bersih(x) for x in sel(b)])
    return blok[2:]


EVM = {r[0]: r[2] for r in ambil_tabel("| Ukuran | Rumus | Nilai | Arti |")}
PERSEN = {r[0]: r[3] for r in ambil_tabel("| Ukuran | Rumus | Nilai | Arti |")}
MILESTONE = ambil_tabel("| Kode | Milestone | Rencana (hari ke-) |")
RISIKO = ambil_tabel("| ID | Risiko (ringkas) | WBS |")
KPI = ambil_tabel("| ID | Kelompok | KPI | Rumus/sumber |")
FASE = ambil_tabel("| Fase | BAC | PV |")


def angka(t):
    return float(t.replace("Rp", "").replace("−", "-").replace(" ", "").replace(".", "").replace(",", "."))


def juta(t, desimal=1):
    """'Rp 207.400.000' → 'Rp 207,4 jt'"""
    n = (Decimal(str(abs(angka(t)))) / Decimal(1_000_000)).quantize(Decimal(1).scaleb(-desimal), ROUND_HALF_UP)
    tanda = "−" if angka(t) < 0 else ""
    return f"{tanda}Rp {n:,.{desimal}f} jt".replace(",", "X").replace(".", ",").replace("X", ".")


def persen_dari(t):
    m = re.search(r"([\d,]+)% dari BAC", t)
    return m.group(1) + "%"


BAC, PV, EV, AC = EVM["BAC"], EVM["PV"], EVM["EV"], EVM["AC"]
SPI, CPI, TCPI = EVM["SPI"], EVM["CPI"], EVM["TCPI (BAC)"]
PROG, RENC = persen_dari(PERSEN["EV"]), persen_dari(PERSEN["PV"])
ANGGARAN_PROYEK = 273_997_500
LEBIH = f"{(angka(EVM['EAC (2)']) - ANGGARAN_PROYEK) / 1e6:.1f}".replace(".", ",")  # juta rupiah
aktif = [r for r in RISIKO if r[10] == "Aktif"]
JML = {lv: sum(1 for r in aktif if r[9] == lv) for lv in ("High", "Medium", "Low")}
WARNA_KPI = {s: sum(1 for k in KPI if k[9] == s) for s in ("Hijau", "Kuning", "Merah")}

# ---------- Pembantu gambar slide (pola sama dengan Tugas 2) ----------
prs = Presentation()
prs.slide_width, prs.slide_height = Inches(13.333), Inches(7.5)
KOSONG = prs.slide_layouts[6]
nomor = {"n": 0}


def teks(slide, x, y, w, h, isi, size=16, color=TINTA, bold=False, italic=False,
         font=ISI_FONT, align=PP_ALIGN.LEFT, anchor=MSO_ANCHOR.TOP, space_after=6):
    """isi: str, atau list paragraf; tiap paragraf str atau list run (teks, {opsi})."""
    tb = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    tf = tb.text_frame
    tf.word_wrap = True
    tf.vertical_anchor = anchor
    for side in ("margin_left", "margin_right", "margin_top", "margin_bottom"):
        setattr(tf, side, Inches(0.05))
    paragraf = isi if isinstance(isi, list) else [isi]
    for i, par in enumerate(paragraf):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.alignment = align
        p.space_after = Pt(space_after)
        runs = par if isinstance(par, list) else [(par, {})]
        for t, opt in runs:
            r = p.add_run()
            r.text = t
            f = r.font
            f.name = opt.get("font", font)
            f.size = Pt(opt.get("size", size))
            f.bold = opt.get("bold", bold)
            f.italic = opt.get("italic", italic)
            f.color.rgb = opt.get("color", color)
    return tb


def kotak(slide, x, y, w, h, fill=BIRU_MUDA, bentuk=MSO_SHAPE.ROUNDED_RECTANGLE, line=None, radius=0.08):
    s = slide.shapes.add_shape(bentuk, Inches(x), Inches(y), Inches(w), Inches(h))
    s.fill.solid()
    s.fill.fore_color.rgb = fill
    if line is None:
        s.line.fill.background()
    else:
        s.line.color.rgb = line
        s.line.width = Pt(1.25)
    s.shadow.inherit = False
    if bentuk == MSO_SHAPE.ROUNDED_RECTANGLE:
        s.adjustments[0] = radius
    return s


def label(shape, isi, size=14, color=TINTA, bold=False, align=PP_ALIGN.CENTER):
    """Teks di dalam bentuk (kotak, panah); isi: str atau list baris."""
    tf = shape.text_frame
    tf.word_wrap = True
    tf.vertical_anchor = MSO_ANCHOR.MIDDLE
    for side in ("margin_left", "margin_right"):
        setattr(tf, side, Inches(0.08))
    for i, baris_ in enumerate(isi if isinstance(isi, list) else [isi]):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.alignment = align
        r = p.add_run()
        r.text = baris_
        r.font.name, r.font.size, r.font.bold, r.font.color.rgb = ISI_FONT, Pt(size), bold, color


def panah(slide, x, y, w=0.3, h=0.3, arah=MSO_SHAPE.RIGHT_ARROW, fill=REDUP):
    return kotak(slide, x, y, w, h, fill=fill, bentuk=arah)


def tabel_sel(cell, isi, size=12, bold=False, color=TINTA, fill=None, align=PP_ALIGN.LEFT):
    if fill is not None:
        cell.fill.solid()
        cell.fill.fore_color.rgb = fill
    cell.text = ""
    cell.margin_left = cell.margin_right = Inches(0.06)
    cell.margin_top = cell.margin_bottom = Inches(0.03)
    cell.vertical_anchor = MSO_ANCHOR.MIDDLE
    for i, baris_ in enumerate(isi if isinstance(isi, list) else [isi]):
        p = cell.text_frame.paragraphs[0] if i == 0 else cell.text_frame.add_paragraph()
        p.alignment = align
        runs = baris_ if isinstance(baris_, list) else [(baris_, {})]
        for t, opt in runs:
            r = p.add_run()
            r.text = t
            r.font.name = ISI_FONT
            r.font.size = Pt(opt.get("size", size))
            r.font.bold = opt.get("bold", bold)
            r.font.color.rgb = opt.get("color", color)


def gambar(slide, nama, x, y, w=None, h=None, bingkai=True):
    """Sisipkan gambar dari folder gambar/ dengan rasio asli; beri w atau h (inci)."""
    with Image.open(GAMBAR / nama) as im:
        rasio = im.width / im.height
    if w is None:
        w = h * rasio
    if h is None:
        h = w / rasio
    pic = slide.shapes.add_picture(str(GAMBAR / nama), Inches(x), Inches(y), Inches(w), Inches(h))
    if bingkai:
        pic.line.color.rgb = RGBColor(0xD9, 0xD9, 0xD9)
    return w, h


def slide_baru(judul=None, catatan="", penyaji=None, judul_slide=False):
    s = prs.slides.add_slide(KOSONG)
    s.background.fill.solid()
    s.background.fill.fore_color.rgb = PUTIH
    nomor["n"] += 1
    if judul:
        teks(s, 0.6, 0.35, 12.1, 0.9, judul, size=30, bold=True, color=NAVY, font=JUDUL_FONT,
             anchor=MSO_ANCHOR.MIDDLE)
    if judul_slide:
        s.shapes.add_picture(str(LOGO), Inches(11.55), Inches(0.45), height=Inches(1.1))
    else:
        s.shapes.add_picture(str(LOGO), Inches(0.35), Inches(6.98), height=Inches(0.4))
        teks(s, 12.2, 7.0, 0.8, 0.35, str(nomor["n"]), size=11, color=REDUP, align=PP_ALIGN.RIGHT)
        if penyaji:
            teks(s, 8.0, 7.0, 4.2, 0.35, f"Penyaji: {penyaji}", size=11, color=REDUP, align=PP_ALIGN.RIGHT)
    if catatan:
        s.notes_slide.notes_text_frame.text = catatan
    return s


def kartu_angka(s, x, y, w, h, besar, kecil, warna=NAVY, latar=ABU_MUDA, ukuran=26):
    kotak(s, x, y, w, h, fill=latar)
    teks(s, x + 0.15, y + 0.1, w - 0.3, h * 0.55, besar, size=ukuran, bold=True, color=warna, font=JUDUL_FONT,
         anchor=MSO_ANCHOR.MIDDLE)
    teks(s, x + 0.15, y + h * 0.58, w - 0.3, h * 0.4, kecil, size=13, color=ABU)


EKA, ERLIS, SRI = "Eka Putra Kurnia", "Erlisnawati", "Sri Rejeki"

# Contoh kecil EVM dari proyek sendiri: 1.6.5 Perakitan unit produksi (6 unit), dihitung dari data induk
_wp = next(r for r in ambil_tabel("| Kode | Work package | PJ | Orang |") if r[0] == "1.6.5")
_bac, _es, _ef, _ac = angka(_wp[9]), int(_wp[5]), int(_wp[6]), angka(_wp[13])
_hari = int(re.search(r"akhir hari kerja ke-(\d+)", md).group(1))
C_PV = _bac * max(0, min(1, (_hari - _es) / (_ef - _es)))
C_EV, C_AC = _bac * 2 / 6, _ac          # 2 dari 6 unit selesai dirakit
C_SPI, C_CPI = C_EV / C_PV, C_EV / C_AC


def rb(n):
    return f"Rp {n / 1e6:.1f} jt".replace(".", ",")


def koma(n):
    return f"{n:.2f}".replace(".", ",")

# =============== 1. Judul ===============
s = slide_baru(judul_slide=True, catatan=(
    "[Eka · ±0:20] Assalamualaikum, selamat pagi/siang. Kami kelompok Eka Putra Kurnia, Erlisnawati, dan Sri Rejeki. "
    "Kami membuat dashboard monitoring proyek dengan topik IoT Monitoring. Proyeknya SPDC, Sistem Peringatan Dini Cuaca "
    "Publik, yang rencananya sudah kami susun di Tugas 2. Sekarang kami bayangkan proyek itu sudah berjalan 14 minggu, "
    "dan dashboard ini menjawab pertanyaan manajer proyek: kondisinya bagaimana, dan apa yang harus dilakukan."))
teks(s, 0.9, 1.3, 10.4, 0.5, "TUGAS KELOMPOK — IT PROJECT MANAGEMENT · TOPIK IoT MONITORING", size=16, bold=True,
     color=BIRU)
teks(s, 0.9, 1.85, 10.6, 1.6, ["Dashboard Monitoring Proyek SPDC", "Sistem Peringatan Dini Cuaca Publik"],
     size=32, bold=True, color=NAVY, font=JUDUL_FONT, space_after=0)
teks(s, 0.9, 3.5, 11.5, 0.8,
     "Kondisi proyek pada tanggal status Jumat, 9 April 2027 (minggu ke-14 dari 19), dibandingkan dengan baseline Tugas 2",
     size=18, italic=True, color=ABU)
for i, (nama, arti) in enumerate([("Progress & KPI", "sejauh mana, sehat atau tidak"),
                                  ("EVM & Budget", "terlambat? boros?"),
                                  ("Risk & Schedule", "apa yang mengancam")]):
    x = 0.9 + i * 2.55
    kotak(s, x, 4.65, 2.35, 1.05, fill=BIRU_MUDA)
    teks(s, x + 0.1, 4.72, 2.15, 0.95, [[(nama, {"bold": True, "color": NAVY, "size": 17})],
                                        [(arti, {"italic": True, "color": BIRU})]],
         size=13, align=PP_ALIGN.CENTER, space_after=0, anchor=MSO_ANCHOR.MIDDLE)
teks(s, 9.0, 4.45, 3.9, 2.6, [
    [("Disusun oleh:", {"bold": True})],
    "EKA PUTRA KURNIA — 25.55.2927",
    "ERLISNAWATI — 25.55.2882",
    "SRI REJEKI — 25.55.2906",
    [("S2 PJJ Informatika — Universitas Amikom Yogyakarta", {"color": ABU})],
    [("Dosen: Melwin Syafrizal, S.Kom., M.Eng., Ph.D.", {"color": ABU})],
], size=13, color=TINTA, space_after=2)

# =============== 2. Proyek dan tanggal status ===============
s = slide_baru("SPDC pada minggu ke-14: terlambat dan sedikit boros", penyaji=EKA, catatan=(
    "[Eka · ±1:00] Singkatnya, SPDC membaca halaman peringatan dini BMKG setiap 5 menit dan menyalakan panel LED, lampu "
    "rotari, dan sirene di wilayah yang disebut. Sponsornya BPBD, 6 perangkat di 3 wilayah DIY. "
    "Kenapa topiknya IoT Monitoring? Karena proyek ini membangun pemantauan perangkat IoT: setiap perangkat mengirim "
    "heartbeat, dan fitur diagnosa melaporkan data sensor kondisi perangkat, yaitu tegangan aki dan sensor arus untuk "
    "memastikan sirene dan lampu benar-benar menyala. Ini kondisi perangkat, bukan sensor cuaca. "
    f"Angka di dashboard adalah simulasi pada tanggal status 9 April 2027, hari kerja ke-70 dari 92. Ringkasnya: proyek "
    f"sudah selesai {PROG}, padahal rencananya {RENC}. Jadwal sedikit terlambat dengan SPI {SPI}, dan biaya sedikit boros "
    f"dengan CPI {CPI}. Penyebab utamanya risiko R-01, komponen datang terlambat."))
kotak(s, 0.6, 1.45, 6.0, 2.6, fill=BIRU_MUDA)
teks(s, 0.85, 1.55, 5.5, 2.45, [
    [("Proyek SPDC (baseline Tugas 2)", {"bold": True, "color": NAVY, "size": 17})],
    "BMKG → server (cek tiap 5 menit) → MQTT → perangkat ESP32 → LED, lampu rotari, sirene",
    "Sponsor BPBD · 6 perangkat · 3 wilayah DIY · 92 hari kerja (4 Jan – 11 Mei 2027)",
    [("IoT Monitoring: ", {"bold": True, "color": BIRU}),
     ("heartbeat + diagnosa sensor kondisi perangkat (tegangan aki, sensor arus keluaran)", {})],
], size=14, space_after=5)
kotak(s, 6.85, 1.45, 5.85, 2.6, fill=ABU_MUDA)
teks(s, 7.1, 1.55, 5.4, 2.45, [
    [("Tanggal status", {"bold": True, "color": NAVY, "size": 17})],
    [("Jumat, 9 April 2027", {"bold": True, "size": 24, "font": JUDUL_FONT})],
    "Minggu ke-14 dari 19 · hari kerja ke-70 dari 92",
    [("Data simulasi, ", {"italic": True, "color": ABU}),
     ("disusun dari WBS, jadwal, dan Risk Register Tugas 2", {"italic": True, "color": ABU})],
], size=14, space_after=5)
for i, (besar, kecil, warna, latar) in enumerate([
        (PROG, f"selesai (rencana {RENC})", NAVY, ABU_MUDA),
        (SPI, "SPI · < 1 = terlambat", RGBColor(0xB8, 0x86, 0x0B), KUNING_MUDA),
        (CPI, "CPI · < 1 = boros", RGBColor(0xB8, 0x86, 0x0B), KUNING_MUDA),
        ("R-01", "penyebab utama: komponen terlambat", MERAH, MERAH_MUDA)]):
    kartu_angka(s, 0.6 + i * 3.075, 4.35, 2.9, 1.6, besar, kecil, warna, latar, ukuran=30)
teks(s, 0.6, 6.15, 12.1, 0.6, [[("Kondisi: ", {"bold": True, "color": MERAH}),
                                ("terlambat dan melebihi anggaran, tetapi masih zona kuning (belum merah)", {})]],
     size=16, align=PP_ALIGN.CENTER)

# =============== 3. Tur dashboard ===============
s = slide_baru("Satu halaman, enam elemen", penyaji=EKA, catatan=(
    "[Eka · ±1:00] Ini dashboard-nya, dibuat di Excel, satu halaman A3. Urutannya: baris atas Progress, EVM, dan kurva S; "
    "lalu KPI dan status milestone; lalu risiko dengan heatmap dan issues; lalu anggaran; dan paling bawah analisis "
    "manajer proyek beserta tindakan korektif. Warna mengikuti pola merah-kuning-hijau: hijau sesuai target, kuning "
    "waspada, merah perlu tindakan, dan setiap warna selalu disertai tulisan statusnya. "
    "Yang penting, semua angka dihitung dengan rumus dari lembar data. Kalau satu data diperbarui, misalnya persen selesai "
    "uji integrasi, seluruh dashboard ikut berubah. Selanjutnya Erlisnawati menjelaskan progres, KPI, jadwal, dan risiko."))
w, h = gambar(s, "dashboard.png", 0.6, 1.35, h=5.5)
x0 = 0.6 + w + 0.4
elemen = [
    ("1", "Progress", "gauge % selesai + batang per fase"),
    ("2", "KPI", "9 KPI, target vs aktual, hijau/kuning/merah"),
    ("3", "EVM", "PV, EV, AC, SV, CV, SPI, CPI + interpretasi; kurva S"),
    ("4", "Risk Status", "level High/Medium/Low, mitigasi, heatmap 5×5"),
    ("5", "Schedule Status", "milestone M1–M6: tepat waktu / delayed"),
    ("6", "Budget Status", "PV/EV/AC per fase; EAC (perkiraan biaya akhir)"),
]
for i, (n, nama, isi) in enumerate(elemen):
    y = 1.4 + i * 0.68
    bulat = kotak(s, x0, y + 0.05, 0.45, 0.45, fill=NAVY, bentuk=MSO_SHAPE.OVAL)
    label(bulat, n, size=14, color=PUTIH, bold=True)
    teks(s, x0 + 0.6, y, 12.7 - x0 - 0.6, 0.62, [[(nama + "  ", {"bold": True, "color": NAVY, "size": 16}),
                                                  (isi, {"size": 14})]], size=14)
kotak(s, x0, 5.6, 12.7 - x0, 1.2, fill=ABU_MUDA)
teks(s, x0 + 0.2, 5.65, 12.7 - x0 - 0.4, 1.1, [
    [("Excel, 12 lembar: ", {"bold": True, "color": NAVY}),
     ("Dashboard + lembar data. Teks biru = data masukan; teks hitam = rumus.", {})],
    [("Dinamis: ", {"bold": True, "color": NAVY}),
     ("ubah % selesai satu pekerjaan → gauge, EVM, EAC, dan warna KPI ikut berubah.", {})],
], size=14, space_after=4, anchor=MSO_ANCHOR.MIDDLE)

# =============== 4. Progress dan KPI ===============
k07 = next(k for k in KPI if k[0] == "K-07")
s = slide_baru(f"Progress {PROG} (rencana {RENC}) dan 9 KPI", penyaji=ERLIS, catatan=(
    f"[Erlisnawati · ±1:00] Terima kasih. Progres dihitung dari nilai pekerjaan yang sudah selesai dibagi total anggaran. "
    f"Hasilnya {PROG}, sedangkan menurut rencana seharusnya {RENC}, jadi tertinggal sekitar 4,4 poin. Dari batang per fase "
    "terlihat ketertinggalannya hanya di fase 1.6 Perangkat IoT dan 1.7 Pengujian; fase lain sesuai rencana. "
    f"Di sebelah kanan ada 9 KPI: 5 KPI proyek dan 4 KPI mutu produk dari data diagnosa dua prototipe. Hasilnya "
    f"{WARNA_KPI['Hijau']} hijau, {WARNA_KPI['Kuning']} kuning, dan {WARNA_KPI['Merah']} merah. Yang merah adalah K-07, "
    "frekuensi putus koneksi MQTT: kedua prototipe putus hampir tepat setiap 24 jam. Pesannya tidak hilang, tetapi ini "
    "tanda dini, leading indicator, bahwa perangkat di lapangan bisa sesaat tidak menerima perintah peringatan."))
gambar(s, "elemen_1_progress.png", 0.6, 1.45, w=4.9)
gambar(s, "elemen_2_kpi.png", 5.75, 1.45, w=7.0)
kotak(s, 0.6, 4.3, 4.9, 2.45, fill=ABU_MUDA)
teks(s, 0.8, 4.4, 4.5, 2.3, [
    [("Progress = EV ÷ BAC", {"bold": True, "color": NAVY, "size": 16})],
    f"Aktual {PROG}  ·  rencana {RENC}  ·  selisih −4,4 poin",
    [("Tertinggal hanya di ", {}), ("1.6 Perangkat IoT", {"bold": True}), (" dan ", {}),
     ("1.7 Pengujian", {"bold": True}), (" (jalur kritis perangkat keras)", {})],
], size=14, space_after=6)
kotak(s, 5.75, 4.7, 7.0, 2.05, fill=MERAH_MUDA)
teks(s, 5.95, 4.8, 6.6, 1.9, [
    [(f"{WARNA_KPI['Hijau']} hijau · {WARNA_KPI['Kuning']} kuning · {WARNA_KPI['Merah']} merah",
      {"bold": True, "color": NAVY, "size": 16})],
    [("K-07 merah: ", {"bold": True, "color": MERAH}),
     (f"MQTT putus {k07[8].split('= ')[-1]} (target ≤ 0,5/hari), selalu setelah ±24 jam tersambung", {})],
    [("Leading indicator: ", {"bold": True}), ("tanda dini sebelum masalah muncul di lapangan", {})],
], size=14, space_after=5)

# =============== 5. Schedule ===============
s = slide_baru("Schedule: M1–M3 tepat waktu, M4–M6 mundur 4 hari", penyaji=ERLIS, catatan=(
    "[Erlisnawati · ±1:00] Ini status enam milestone. M1 sampai M3, yaitu proyek disahkan, kebutuhan disetujui, dan desain "
    "disetujui, semuanya tepat waktu. M4 sampai M6 belum terjadi; tanggalnya adalah perkiraan bila tidak ada tindakan. "
    "Karena komponen terlambat, jalur kritis mundur 4 hari kerja, sehingga UAT diperkirakan 7 Mei, serah terima 12 Mei, "
    "dan proyek ditutup 17 Mei 2027. Statusnya kuning, Delayed, belum merah, karena masih di dalam cadangan waktu 5 hari "
    "yang batasnya 18 Mei. Tetapi sisa cadangannya hanya 1 hari, jadi tetap perlu tindakan."))
gambar(s, "elemen_5_jadwal.png", 0.6, 1.45, w=7.6)
for i, (besar, kecil, warna, latar) in enumerate([
        ("3 / 3", "milestone jatuh tempo tepat waktu", RGBColor(0x0A, 0x7A, 0x1E), HIJAU_MUDA),
        ("+4 hari", "perkiraan M4–M6 tanpa tindakan", RGBColor(0xB8, 0x86, 0x0B), KUNING_MUDA),
        ("1 hari", "sisa cadangan waktu (batas 18 Mei)", MERAH, MERAH_MUDA)]):
    kartu_angka(s, 8.5, 1.45 + i * 1.3, 4.2, 1.15, besar, kecil, warna, latar, ukuran=24)
kotak(s, 0.6, 5.45, 12.1, 1.3, fill=ABU_MUDA)
teks(s, 0.85, 5.5, 11.6, 1.2, [
    [("Aturan status: ", {"bold": True, "color": NAVY}),
     ("Selesai tepat waktu · On-track (perkiraan ≤ rencana) · Delayed (perkiraan > rencana) · "
      "Kritis (melewati cadangan waktu, hari ke-97)", {})],
    [("Penyebab: ", {"bold": True, "color": NAVY}),
     ("R-01 menggeser jalur kritis 6 hari; fast tracking firmware memperkecilnya menjadi 4 hari", {})],
], size=14, space_after=4, anchor=MSO_ANCHOR.MIDDLE)

# =============== 6. Risk ===============
s = slide_baru(f"Risk: {JML['High']} High, {JML['Medium']} Medium, {JML['Low']} Low", penyaji=ERLIS, catatan=(
    "[Erlisnawati · ±1:00] Risk Register dari Tugas 2 kami perbarui. Skor risiko adalah kemungkinan kali dampak, skala "
    "1 sampai 5, lalu dikelompokkan menjadi High, Medium, dan Low. Ada 8 risiko aktif: satu High, lima Medium, dua Low. "
    "Dua risiko sudah ditutup: R-01 karena sudah terjadi dan sudah ditangani, dan R-02 karena izin sudah terbit. "
    "Heatmap di kanan menunjukkan posisinya. Satu-satunya di zona merah adalah R-06, bug jauh lebih banyak saat uji "
    "integrasi, yang naik dari skor 9 menjadi 16 karena dua bug kritis ditemukan di hari kedua uji integrasi. Pemicu "
    "respons R-06 adalah bug berat masih terbuka di hari ke-5 uji integrasi, yaitu Rabu 14 April, jadi sudah dekat. "
    "R-05 dan R-07 juga trennya naik. Selanjutnya Sri Rejeki menjelaskan sisi biaya."))
gambar(s, "elemen_4_risiko.png", 0.6, 1.4, w=12.1)
kotak(s, 0.6, 5.35, 12.1, 1.4, fill=MERAH_MUDA)
teks(s, 0.85, 5.4, 11.6, 1.3, [
    [("R-06 High (skor 9 → 16): ", {"bold": True, "color": MERAH}),
     ("2 bug kritis di hari ke-2 uji integrasi. Pemicu respons: bug berat masih terbuka pada hari kerja ke-73 "
      "(Rabu, 14 April 2027)", {})],
    [("Tren naik: ", {"bold": True, "color": NAVY}), ("R-05 listrik/internet putus · R-07 Engineer IoT berhalangan   ·   ", {}),
     ("Ditutup: ", {"bold": True, "color": NAVY}), ("R-01 (sudah terjadi, ditangani), R-02 (izin terbit)", {})],
], size=14, space_after=4, anchor=MSO_ANCHOR.MIDDLE)

# =============== 7. EVM ===============
s = slide_baru("EVM: tiga angka dasar, empat perbandingan", penyaji=SRI, catatan=(
    "[Sri Rejeki · ±1:15] Terima kasih. EVM mengukur jadwal dan biaya dalam satuan uang, supaya pekerjaan yang "
    "bermacam-macam bisa dibandingkan. Ada tiga angka dasar. PV: nilai pekerjaan yang seharusnya sudah selesai menurut "
    f"rencana, {juta(PV)}. EV: nilai pekerjaan yang benar-benar sudah selesai, {juta(EV)}. AC: uang yang sudah keluar, "
    f"{juta(AC)}. Contoh kecil dari proyek kita sendiri: perakitan 6 unit perangkat, anggarannya {rb(_bac)}. Menurut "
    f"jadwal, pada 9 April keenam unit seharusnya sudah selesai, jadi PV {rb(C_PV)}. Ternyata baru 2 unit, jadi EV "
    f"{rb(C_EV)}. Uang yang keluar juga {rb(C_AC)}, itu AC. SPI-nya {koma(C_SPI)}, sangat terlambat karena komponen "
    f"datang telat, tetapi CPI-nya {koma(C_CPI)}, tidak boros, karena uang yang keluar sesuai hasilnya. Jadi terlambat "
    "dan boros adalah dua hal yang berbeda. "
    f"Kembali ke proyek secara keseluruhan: SV sama dengan EV dikurangi PV, {juta(EVM['SV'])}, negatif artinya terlambat. CV sama dengan EV "
    f"dikurangi AC, {juta(EVM['CV'])}, negatif artinya boros. SPI {SPI}: kemajuan hanya 94,5 persen dari rencana. "
    f"CPI {CPI}: setiap satu rupiah hanya menghasilkan pekerjaan senilai 94 sen. Keduanya masih zona kuning."))
dasar = [("PV", "Planned Value", "seharusnya selesai", PV, W_PV),
         ("EV", "Earned Value", "benar-benar selesai", EV, W_EV),
         ("AC", "Actual Cost", "uang yang sudah keluar", AC, W_AC)]
for i, (kode, nama, arti, nilai, warna) in enumerate(dasar):
    x = 0.6 + i * 4.1
    kotak(s, x, 1.45, 3.9, 1.9, fill=ABU_MUDA)
    kotak(s, x, 1.45, 0.14, 1.9, fill=warna, bentuk=MSO_SHAPE.RECTANGLE)
    teks(s, x + 0.35, 1.5, 3.4, 0.5, [[(kode + "  ", {"bold": True, "color": warna, "size": 22}),
                                       (nama, {"italic": True, "color": ABU, "size": 13})]], size=13)
    teks(s, x + 0.35, 2.05, 3.4, 0.6, juta(nilai), size=28, bold=True, color=NAVY, font=JUDUL_FONT)
    teks(s, x + 0.35, 2.75, 3.4, 0.5, arti, size=15, color=TINTA)
banding = [("SV = EV − PV", juta(EVM["SV"]), "negatif → terlambat"),
           ("CV = EV − AC", juta(EVM["CV"]), "negatif → melebihi anggaran"),
           ("SPI = EV ÷ PV", SPI, "kemajuan 94,5% dari rencana"),
           ("CPI = EV ÷ AC", CPI, "Rp 1 → pekerjaan senilai Rp 0,94")]
for i, (rumus, nilai, arti) in enumerate(banding):
    x = 0.6 + i * 3.075
    kotak(s, x, 3.6, 2.9, 1.85, fill=KUNING_MUDA)
    teks(s, x + 0.2, 3.68, 2.5, 0.4, rumus, size=14, bold=True, color=NAVY)
    teks(s, x + 0.2, 4.1, 2.5, 0.6, nilai, size=26, bold=True, color=MERAH, font=JUDUL_FONT)
    teks(s, x + 0.2, 4.8, 2.5, 0.6, arti, size=13, color=TINTA)
kotak(s, 0.6, 5.7, 12.1, 1.05, fill=BIRU_MUDA)
teks(s, 0.85, 5.75, 11.6, 0.95, [
    [("Contoh kecil, 1.6.5 Perakitan 6 unit: ", {"bold": True, "color": NAVY}),
     (f"seharusnya 6 unit selesai (PV {rb(C_PV)}), baru 2 unit (EV {rb(C_EV)}), uang keluar {rb(C_AC)} (AC) → ", {}),
     (f"SPI {koma(C_SPI)} sangat terlambat, CPI {koma(C_CPI)} tidak boros", {"bold": True}),
     (" (terlambat belum tentu boros)", {})],
], size=14, anchor=MSO_ANCHOR.MIDDLE)

# =============== 8. Kurva S ===============
s = slide_baru("Kurva S: rencana, nilai hasil, dan biaya per minggu", penyaji=SRI, catatan=(
    "[Sri Rejeki · ±0:45] Kurva S menggambar tiga angka tadi minggu demi minggu, dijumlahkan dari awal proyek. Biru PV, "
    "oranye EV, hijau AC. Cara membacanya: kalau garis oranye di bawah biru, proyek terlambat; kalau garis hijau di atas "
    "oranye, proyek boros. Jarak terlebar ada di minggu ke-8, saat izin dan pembelian komponen tertunda. Minggu ke-10 "
    "hampir menyusul setelah komponen datang, lalu tertinggal lagi. Sejak minggu ke-10 garis biaya selalu di atas: biaya "
    "tambahan akibat R-01 tidak pernah tertutup. Garisnya tampak berimpit karena selisihnya hanya sekitar 5 persen."))
gambar(s, "elemen_3_kurva_s.png", 0.6, 1.45, w=7.4)
kotak(s, 8.3, 1.45, 4.4, 5.3, fill=ABU_MUDA)
teks(s, 8.5, 1.55, 4.0, 5.1, [
    [("Cara membaca", {"bold": True, "color": NAVY, "size": 17})],
    [("EV (oranye) di bawah PV (biru)", {"bold": True, "color": W_EV}), (" → terlambat", {})],
    [("AC (hijau) di atas EV (oranye)", {"bold": True, "color": W_AC}), (" → boros", {})],
    [("Minggu ke-8: ", {"bold": True}), ("jarak EV–PV terlebar (Rp 19,7 jt); izin dan komponen tertunda", {})],
    [("Minggu ke-10: ", {"bold": True}), ("EV hampir menyusul; sesudahnya AC selalu di atas PV dan EV", {})],
    [("Minggu ke-14: ", {"bold": True}), (f"PV {juta(PV)} · EV {juta(EV)} · AC {juta(AC)}", {})],
], size=14, space_after=10)

# =============== 9. Budget dan EAC ===============
pengadaan = next(f for f in FASE if f[0].startswith("1.4"))
s = slide_baru("Budget: boros di Pengadaan, perkiraan akhir Rp 277,3 jt", penyaji=SRI, catatan=(
    "[Sri Rejeki · ±1:00] Grafik per fase menunjukkan di mana borosnya: fase 1.4 Pengadaan, batang hijau paling tinggi, "
    f"selisih {juta(pengadaan[6])}, akibat pemasok cadangan dan kirim kilat. Lalu perkiraan biaya akhir, EAC. Ada tiga "
    f"cara menghitung. Kalau pemborosan dianggap sekali saja: {juta(EVM['EAC (1)'])}. Kalau pemborosan berlanjut dengan laju "
    f"yang sama, yaitu BAC dibagi CPI: {juta(EVM['EAC (2)'])}. Kalau makin parah karena juga terlambat: "
    f"{juta(EVM['EAC (3)'])}. Kami memakai yang tengah, karena sisa pekerjaan masih dibayangi bug dan kekurangan tenaga, "
    "dan materi kuliah menyebut CPI cenderung stabil sampai akhir proyek. Hasilnya melebihi anggaran plus dana cadangan "
    f"sekitar {LEBIH} juta rupiah. Selanjutnya Eka menyampaikan analisis dan tindakan."))
gambar(s, "elemen_6_per_fase.png", 0.6, 1.4, w=7.3)
eac = [("EAC (1) = AC + (BAC − EV)", EVM["EAC (1)"], "pemborosan sekali terjadi", ABU_MUDA, NAVY),
       ("EAC (2) = BAC ÷ CPI  ← dipakai", EVM["EAC (2)"], "pemborosan berlanjut", KUNING_MUDA, MERAH),
       ("EAC (3) = AC + (BAC − EV) ÷ (CPI × SPI)", EVM["EAC (3)"], "makin parah karena terlambat", ABU_MUDA, NAVY)]
for i, (rumus, nilai, arti, latar, warna) in enumerate(eac):
    y = 1.4 + i * 1.12
    kotak(s, 8.15, y, 4.55, 1.0, fill=latar)
    teks(s, 8.3, y + 0.05, 4.3, 0.35, rumus, size=12, bold=True, color=NAVY)
    teks(s, 8.3, y + 0.42, 4.3, 0.5, [[(juta(nilai), {"bold": True, "size": 20, "color": warna, "font": JUDUL_FONT}),
                                       ("   " + arti, {"size": 12, "color": ABU})]], size=12)
kotak(s, 0.6, 4.95, 12.1, 1.8, fill=MERAH_MUDA)
teks(s, 0.85, 5.0, 11.6, 1.7, [
    [("BAC ", {"bold": True}), (juta(BAC, 2), {}), ("  ·  BAC + cadangan kontinjensi 5% ", {"bold": True}),
     (juta(f"{ANGGARAN_PROYEK}"), {}), ("  ·  EAC (2) ", {"bold": True}), (juta(EVM["EAC (2)"]), {"bold": True, "color": MERAH})],
    [(f"EAC (2) melebihi anggaran + cadangan ±Rp {LEBIH} jt. ", {"bold": True, "color": MERAH}),
     (f"TCPI {TCPI}: agar tetap di dalam BAC, sisa pekerjaan harus jauh lebih hemat dari sekarang (CPI {CPI}) "
      "→ tidak realistis; cadangan perlu dipakai dan perubahan anggaran disiapkan", {})],
], size=14, space_after=6, anchor=MSO_ANCHOR.MIDDLE)

# =============== 10. Analisis dan tindakan ===============
s = slide_baru("Analisis dan tindakan korektif", penyaji=EKA, catatan=(
    "[Eka · ±1:15] Terima kasih. Kalau disatukan, keenam elemen bercerita hal yang sama. Penyebabnya R-01: komponen "
    "terlambat, sehingga Pengadaan boros dan jalur kritis mundur. Akibatnya jadwal tertinggal dan milestone akhir mundur "
    "4 hari, biaya akhir diperkirakan di atas anggaran, dan ancaman ke depan datang dari data perangkat: koneksi MQTT "
    "putus harian dan dua bug kritis. Tindakan kami ada enam. Satu, tambah teknisi harian untuk merakit, supaya engineer "
    "IoT fokus memperbaiki bug; ini crashing, menambah orang dengan tambahan biaya sekitar 2,4 juta. Dua, mulai memasang "
    "begitu 3 unit pertama siap; ini fast tracking. Tiga, perbaiki dua masalah perangkat sebelum uji kegagalan dan tambah "
    "uji koneksi lebih dari 24 jam. Empat, jaga cadangan waktu dengan target UAT kembali ke 4 Mei. Lima, minta izin sponsor "
    "memakai dana cadangan, dan bila masih kurang, ajukan perubahan anggaran resmi. Enam, laporkan semua ini ke BPBD di "
    "rapat minggu ke-15."))
rantai = [("Penyebab", "R-01 komponen terlambat", MERAH_MUDA, MERAH),
          ("Jadwal", f"SPI {SPI}; M4–M6 +4 hari", KUNING_MUDA, NAVY),
          ("Biaya", f"CPI {CPI}; EAC {juta(EVM['EAC (2)'])}", KUNING_MUDA, NAVY),
          ("Ancaman", "MQTT putus harian; R-06 High", MERAH_MUDA, MERAH)]
for i, (h, d, latar, warna) in enumerate(rantai):
    x = 0.6 + i * 3.1
    kotak(s, x, 1.4, 2.75, 1.15, fill=latar)
    teks(s, x + 0.12, 1.45, 2.5, 1.05, [[(h, {"bold": True, "color": warna, "size": 16})], d], size=13,
         align=PP_ALIGN.CENTER, space_after=2, anchor=MSO_ANCHOR.MIDDLE)
    if i < 3:
        panah(s, x + 2.8, 1.8, w=0.25, h=0.3, fill=REDUP)
t = s.shapes.add_table(7, 3, Inches(0.6), Inches(2.8), Inches(12.1), Inches(3.95)).table
for j, w_ in enumerate((0.5, 8.3, 3.3)):
    t.columns[j].width = Inches(w_)
for j, h_ in enumerate(("No", "Tindakan", "Teknik / proses PMBOK")):
    tabel_sel(t.cell(0, j), h_, size=13, bold=True, color=PUTIH, fill=NAVY)
tindakan = [
    ("Tambah 1 teknisi harian untuk merakit unit produksi; Engineer IoT fokus pada uji integrasi dan perbaikan bug (±Rp 2,4 jt)",
     "Crashing · Control Schedule"),
    ("Mulai pemasangan begitu 3 unit pertama siap, tanpa menunggu keenam unit (hemat ±2 hari)",
     "Fast tracking · Control Schedule"),
    ("Perbaiki MQTT putus (I-01) dan reset watchdog (I-02) sebelum uji kegagalan; tambah uji koneksi > 24 jam",
     "Monitor and Control Risks"),
    ("Jaga cadangan waktu 5 hari; target UAT (M4) kembali ke 4 Mei 2027", "Control Schedule"),
    ("Ajukan pemakaian cadangan biaya ke sponsor; bila EAC tetap > Rp 274 jt, ajukan change request",
     "Control Costs · Integrated Change Control"),
    ("Laporkan kondisi dan rencana pemulihan ke BPBD di rapat minggu ke-15", "Komunikasi pemangku kepentingan"),
]
for i, (isi, teknik) in enumerate(tindakan, start=1):
    latar = BIRU_MUDA if i % 2 else PUTIH
    tabel_sel(t.cell(i, 0), str(i), size=13, bold=True, color=NAVY, fill=latar, align=PP_ALIGN.CENTER)
    tabel_sel(t.cell(i, 1), isi, size=13, fill=latar)
    tabel_sel(t.cell(i, 2), teknik, size=12, color=NAVY, fill=latar)

# =============== 11. Penutup ===============
s = slide_baru("Kesimpulan", penyaji=EKA, catatan=(
    "[Eka · ±0:30] Kesimpulannya: dashboard memuat keenam elemen yang diminta dalam satu halaman Excel, dengan angka yang "
    "dihitung rumus dari data proyek. Pada minggu ke-14 proyek SPDC sedikit terlambat dan sedikit boros, terutama karena "
    "komponen terlambat. Tanda dini terpenting justru datang dari pemantauan perangkat IoT itu sendiri, sehingga "
    "tindakan dipusatkan pada perbaikan mutu perangkat, pemendekan jadwal, dan persetujuan sponsor untuk biaya. "
    "Terima kasih."))
poin = [
    ("Enam elemen, satu halaman", "Progress, KPI, EVM, Risk, Schedule, Budget di Excel; angka dihitung rumus dari data proyek"),
    ("Sedikit terlambat, sedikit boros", f"Progress {PROG} (rencana {RENC}) · SPI {SPI} · CPI {CPI} · EAC {juta(EVM['EAC (2)'])}"),
    ("Tanda dini dari perangkat IoT", "MQTT putus ±24 jam (K-07 merah) dan 2 bug kritis → R-06 High"),
    ("Tindakan", "Crashing + fast tracking untuk jadwal; perbaikan mutu perangkat; persetujuan sponsor untuk biaya"),
]
for i, (h, d) in enumerate(poin):
    y = 1.45 + i * 1.15
    kotak(s, 0.6, y, 8.6, 1.0, fill=BIRU_MUDA if i % 2 == 0 else ABU_MUDA)
    teks(s, 0.85, y + 0.06, 8.2, 0.9, [[(h, {"bold": True, "color": NAVY, "size": 17})], d], size=14, space_after=2,
         anchor=MSO_ANCHOR.MIDDLE)
teks(s, 9.5, 1.45, 3.2, 4.45, "Terima kasih", size=36, bold=True, color=BIRU, font=JUDUL_FONT,
     align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)
teks(s, 0.6, 6.25, 12.1, 0.5, "Berkas: Tugas3_Dashboard_SPDC.xlsx · laporan (DOCX/PDF) · slide ini", size=13,
     color=ABU, align=PP_ALIGN.CENTER)

# =============== L1. Daftar istilah (lampiran) ===============
s = slide_baru("Daftar istilah", catatan="Slide lampiran; tidak dipresentasikan.")
glos = [
    ("BAC", "total anggaran baseline"),
    ("PV (Planned Value)", "nilai pekerjaan yang seharusnya sudah selesai"),
    ("EV (Earned Value)", "nilai pekerjaan yang benar-benar sudah selesai"),
    ("AC (Actual Cost)", "uang yang sudah keluar"),
    ("SV / CV", "EV − PV / EV − AC; negatif = terlambat / boros"),
    ("SPI / CPI", "EV ÷ PV / EV ÷ AC; < 1 = terlambat / boros"),
    ("EAC", "perkiraan total biaya saat proyek selesai"),
    ("TCPI", "efisiensi yang dibutuhkan agar tetap dalam anggaran"),
    ("Cadangan kontinjensi", "dana cadangan untuk risiko yang sudah diketahui"),
    ("Kurva S", "grafik kumulatif PV, EV, AC per minggu"),
    ("KPI", "ukuran kinerja dengan target"),
    ("Leading / lagging", "tanda dini / hasil yang sudah terjadi"),
    ("RAG", "warna status merah-kuning-hijau"),
    ("Heatmap risiko", "matriks kemungkinan × dampak berwarna"),
    ("Issue", "masalah yang sudah terjadi (risiko = belum)"),
    ("Milestone", "titik pencapaian penting, durasi nol"),
    ("Jalur kritis", "rangkaian pekerjaan tanpa kelonggaran waktu"),
    ("Crashing", "mempercepat dengan menambah orang (ada biaya)"),
    ("Fast tracking", "mempercepat dengan mengerjakan paralel"),
    ("Change request", "permintaan resmi mengubah baseline"),
    ("MQTT", "protokol kirim pesan ringan untuk perangkat IoT"),
    ("Heartbeat / watchdog", "sinyal 'masih hidup' / pengaman reset otomatis"),
]
for k, bagian in enumerate((glos[:11], glos[11:])):
    tbl = s.shapes.add_table(len(bagian), 2, Inches(0.6 + k * 6.2), Inches(1.4), Inches(5.95), Inches(5.2)).table
    tbl.columns[0].width, tbl.columns[1].width = Inches(2.1), Inches(3.85)
    for i, (t_, d) in enumerate(bagian):
        tabel_sel(tbl.cell(i, 0), t_, size=12, bold=True, color=NAVY, fill=BIRU_MUDA if i % 2 == 0 else PUTIH)
        tabel_sel(tbl.cell(i, 1), d, size=12, fill=BIRU_MUDA if i % 2 == 0 else PUTIH)

# =============== L2. Daftar pustaka (lampiran) ===============
lap = (DRAF / "laporan_tugas3.md").read_text(encoding="utf8")
s = slide_baru("Daftar Pustaka", catatan="Slide lampiran; tidak dipresentasikan.")
pustaka = lap[lap.index("# Daftar Pustaka"):].split("\n#")[0].split("<!--")[0]
teks(s, 0.6, 1.4, 12.1, 5.4, [b.replace("*", "") for b in pustaka.splitlines()[1:] if b.strip()],
     size=13, color=TINTA, space_after=8)

HASIL.mkdir(exist_ok=True)
prs.save(OUT)
print("Tersimpan:", OUT)
subprocess.run(["soffice", "--headless", "--convert-to", "pdf", "--outdir", str(HASIL), str(OUT)],
               check=True, capture_output=True)
print("Tersimpan:", OUT.with_suffix(".pdf"))
