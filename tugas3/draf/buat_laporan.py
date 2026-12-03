"""Membuat laporan Tugas 3 (Dashboard Monitoring Proyek SPDC) dalam format .docx dan .pdf dari laporan_tugas3.md.

Disalin dari tugas2/draf/buat_laporan.py lalu disesuaikan: bagian khusus Tugas 2 (Gantt, matriks risiko,
diagram WBS) dibuang; ditambah teks `kode`, butir bertingkat, warna status di tabel, dan ukuran gambar
mengikuti dpi gambar (paling lebar selebar halaman).

Jalankan dengan venv mata kuliah (berisi python-docx dan Pillow):
    .venv/bin/python tugas3/draf/buat_laporan.py

Hasil: tugas3/hasil/Tugas3_Dashboard_SPDC_Laporan.docx dan .pdf (PDF dibuat dengan LibreOffice).

Berkas .md adalah satu-satunya sumber isi. Markup yang dikenali:
    # / ## / ###        judul bab, subbab, sub-subbab
    - teks / 1. teks    butir dan butir bernomor; indentasi 3 spasi = butir tingkat kedua
    | tabel |           tabel Markdown; <!-- tabel: judul | lebar: persen,... --> tepat sebelumnya
    **tebal**, *miring*, ***tebal miring***, `kode`
    <!-- SAMPUL ... -->                 data sampul (kunci: nilai)
    <!-- LANDSCAPE --> / <!-- PORTRAIT -->   ganti orientasi halaman
    ![keterangan](jalur)                gambar; jalur relatif terhadap folder ini
"""
import re
import subprocess
from pathlib import Path

from docx import Document
from docx.enum.section import WD_ORIENT, WD_SECTION
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_BREAK
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm, Emu, Pt, RGBColor
from PIL import Image

DRAF = Path(__file__).resolve().parent
SUMBER = DRAF / "laporan_tugas3.md"
HASIL = DRAF.parent / "hasil"
OUT = HASIL / "Tugas3_Dashboard_SPDC_Laporan.docx"

TOKEN = re.compile(r"(\*\*\*|\*\*|\*|`)")
# Warna sel status (versi muda dari warna dashboard, agar teks tetap terbaca saat dicetak)
HIJAU, KUNING, MERAH = "C6EFCE", "FFEB9C", "FFC7CE"
WARNA_STATUS = {"High": MERAH, "Medium": KUNING, "Low": HIJAU,
                "Merah": MERAH, "Kuning": KUNING, "Hijau": HIJAU,
                "Delayed": KUNING, "Kritis": MERAH, "On-track": HIJAU, "Selesai tepat waktu": HIJAU}
KOLOM_STATUS = ("Level", "Status")

teks_md = SUMBER.read_text(encoding="utf8")
doc = Document()

# ---------- Pengaturan halaman & gaya ----------
sec = doc.sections[0]
sec.page_width, sec.page_height = Cm(21), Cm(29.7)
for side in ("left_margin", "right_margin", "top_margin", "bottom_margin"):
    setattr(sec, side, Cm(2.5))

normal = doc.styles["Normal"]
normal.font.name = "Times New Roman"
normal.element.rPr.rFonts.set(qn("w:eastAsia"), "Times New Roman")
normal.font.size = Pt(12)
normal.paragraph_format.space_after = Pt(6)
normal.paragraph_format.line_spacing = 1.3
for nama, ukuran in (("Heading 1", 14), ("Heading 2", 12), ("Heading 3", 12), ("Title", 18)):
    st = doc.styles[nama]
    st.font.name = "Arial"
    st.element.rPr.rFonts.set(qn("w:eastAsia"), "Arial")
    st.font.size = Pt(ukuran)
    st.font.bold = True
    st.font.color.rgb = RGBColor(0, 0, 0)
doc.styles["Heading 1"].paragraph_format.space_before = Pt(6)
doc.styles["Heading 2"].paragraph_format.space_before = Pt(10)
doc.styles["Heading 3"].font.italic = True


def lebar_isi():
    s = doc.sections[-1]
    return s.page_width - s.left_margin - s.right_margin


def isi_runs(par, teks, ukuran=None):
    """Tulis teks dengan markup ***, **, *, ` (bisa bersarang) ke paragraf."""
    tebal = miring = kode = False
    for bagian in TOKEN.split(teks):
        if bagian == "`":
            kode = not kode
        elif kode:
            r = par.add_run(bagian)
            r.font.name = "Courier New"
            r.font.size = Pt((ukuran or 12) - 1)
        elif bagian == "***":
            tebal, miring = not tebal, not miring
        elif bagian == "**":
            tebal = not tebal
        elif bagian == "*":
            miring = not miring
        elif bagian:
            r = par.add_run(bagian)
            r.bold, r.italic = tebal or None, miring or None
            if ukuran:
                r.font.size = Pt(ukuran)
    return par


def p(teks, align=WD_ALIGN_PARAGRAPH.JUSTIFY, ukuran=None):
    par = doc.add_paragraph()
    par.alignment = align
    return isi_runs(par, teks, ukuran)


def butir(teks, nomor=None, tingkat=0):
    par = doc.add_paragraph()
    par.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    pf = par.paragraph_format
    kiri = Cm(0.9 + 0.8 * tingkat)
    pf.left_indent, pf.first_line_indent, pf.space_after = kiri, Cm(-0.6), Pt(3)
    tanda = f"{nomor}.\t" if nomor else ("–\t" if tingkat else "•\t")
    isi_runs(par, tanda + teks)
    pf.tab_stops.add_tab_stop(kiri)


def judul_tabel(teks):
    par = doc.add_paragraph()
    par.alignment = WD_ALIGN_PARAGRAPH.CENTER
    par.paragraph_format.keep_with_next = True
    par.paragraph_format.space_before = Pt(6)
    r = par.add_run(teks)
    r.italic = True
    r.font.size = Pt(10)


def arsir(cell, warna):
    tcPr = cell._tc.get_or_add_tcPr()
    shd = OxmlElement("w:shd")
    shd.set(qn("w:val"), "clear"); shd.set(qn("w:color"), "auto"); shd.set(qn("w:fill"), warna)
    tcPr.append(shd)


def atur_lebar(t, lebar):
    # Lebar kolom harus ditulis juga di <w:tblGrid> (tblLayout "fixed" sudah diset oleh
    # t.autofit = False), kalau tidak Word Online/LibreOffice membagi kolom sama lebar.
    tblPr = t._tbl.tblPr
    tblW = tblPr.find(qn("w:tblW"))
    if tblW is None:
        tblW = OxmlElement("w:tblW"); tblPr.append(tblW)
    tblW.set(qn("w:w"), str(sum(Emu(x).twips for x in lebar))); tblW.set(qn("w:type"), "dxa")
    for gc, w in zip(t._tbl.tblGrid.findall(qn("w:gridCol")), lebar):
        gc.set(qn("w:w"), str(Emu(w).twips))
    for row in t.rows:
        for i, c in enumerate(row.cells):
            c.width = lebar[i]


def ulang_header(t):
    trPr = t.rows[0]._tr.get_or_add_trPr()
    th = OxmlElement("w:tblHeader"); th.set(qn("w:val"), "true"); trPr.append(th)


def tabel(header, baris, persen=None, judul=None):
    if judul:
        judul_tabel(judul)
    persen = persen or [100 / len(header)] * len(header)
    ukuran = 10 if len(header) <= 5 else 8.5
    t = doc.add_table(rows=1, cols=len(header))
    t.style = "Table Grid"
    t.alignment = WD_TABLE_ALIGNMENT.CENTER
    t.autofit = False
    kol_status = [i for i, h in enumerate(header) if h.strip("* ") in KOLOM_STATUS]
    for i, h in enumerate(header):
        c = t.rows[0].cells[i]
        isi_runs(c.paragraphs[0], f"**{h.replace('**', '')}**", ukuran)
        arsir(c, "E8E8E8")
    for b in baris:
        cells = t.add_row().cells
        for i, v in enumerate(b):
            isi_runs(cells[i].paragraphs[0], v, ukuran)
            if i in kol_status and v.strip("* ") in WARNA_STATUS:
                arsir(cells[i], WARNA_STATUS[v.strip("* ")])
    atur_lebar(t, [int(lebar_isi() * x / sum(persen)) for x in persen])
    kecil = len(baris) <= 14    # tabel pendek dijaga tetap di satu halaman
    for n, row in enumerate(t.rows):
        for c in row.cells:
            for par in c.paragraphs:
                par.paragraph_format.space_after = Pt(0)
                par.paragraph_format.line_spacing = 1.05
                par.alignment = WD_ALIGN_PARAGRAPH.LEFT
                par.paragraph_format.keep_with_next = kecil and n < len(t.rows) - 1
        trPr = row._tr.get_or_add_trPr()
        cs = OxmlElement("w:cantSplit"); cs.set(qn("w:val"), "true"); trPr.append(cs)
    ulang_header(t)
    doc.add_paragraph().paragraph_format.space_after = Pt(2)
    return t


def nomor_halaman(section, mulai=None):
    par = section.footer.paragraphs[0]
    par.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = par.add_run()
    for tag, txt in (("begin", None), (None, "PAGE"), ("end", None)):
        if tag:
            el = OxmlElement("w:fldChar"); el.set(qn("w:fldCharType"), tag)
        else:
            el = OxmlElement("w:instrText"); el.set(qn("xml:space"), "preserve"); el.text = txt
        r._r.append(el)
    r.font.size = Pt(10)
    if mulai:
        pg = OxmlElement("w:pgNumType"); pg.set(qn("w:start"), str(mulai))
        section._sectPr.append(pg)


def kepala_halaman(section, teks):
    par = section.header.paragraphs[0]
    par.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    r = par.add_run(teks)
    r.italic = True
    r.font.size = Pt(9)


def section_baru(landscape):
    s = doc.add_section(WD_SECTION.NEW_PAGE)
    lebar, tinggi = (Cm(29.7), Cm(21)) if landscape else (Cm(21), Cm(29.7))
    s.orientation = WD_ORIENT.LANDSCAPE if landscape else WD_ORIENT.PORTRAIT
    s.page_width, s.page_height = lebar, tinggi
    m = Cm(2) if landscape else Cm(2.5)
    for side in ("left_margin", "right_margin", "top_margin", "bottom_margin"):
        setattr(s, side, m)
    # add_section menyalin pgNumType dari section isi; tanpa dihapus, nomor halaman mulai lagi dari 1
    for el in s._sectPr.findall(qn("w:pgNumType")):
        s._sectPr.remove(el)


def sel(baris):
    return [c.strip() for c in baris.strip().strip("|").split("|")]


def gambar(keterangan, jalur):
    """Gambar 1,4 × ukuran cetak aslinya di dashboard A3 (piksel ÷ dpi), paling lebar selebar halaman A4."""
    berkas = (DRAF / jalur).resolve()
    with Image.open(berkas) as im:
        dpi = im.info.get("dpi", (0, 0))[0]
        lebar = Cm(1.4 * im.width / dpi * 2.54) if dpi else lebar_isi()
    judul_tabel(keterangan)
    par = doc.add_paragraph()
    par.alignment = WD_ALIGN_PARAGRAPH.CENTER
    par.add_run().add_picture(str(berkas), width=min(lebar, lebar_isi()))


# ================= SAMPUL =================
m = re.search(r"<!-- SAMPUL\n(.*?)-->", teks_md, re.S)
SAMPUL = dict(b.split(": ", 1) for b in m.group(1).strip().splitlines())
for _ in range(2):
    doc.add_paragraph()
par = doc.add_paragraph(); par.alignment = WD_ALIGN_PARAGRAPH.CENTER
par.add_run().add_picture(str((DRAF / SAMPUL["logo"]).resolve()), width=Cm(4.5))
doc.add_paragraph()
t = doc.add_paragraph(style="Title"); t.alignment = WD_ALIGN_PARAGRAPH.CENTER
t.add_run(SAMPUL["judul"])
for kunci, ukuran in (("subjudul", 13), ("jenis", 13)):
    par = doc.add_paragraph(); par.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = par.add_run(SAMPUL[kunci]); r.font.size = Pt(ukuran)
for _ in range(3):
    doc.add_paragraph()
p("Disusun oleh:", align=WD_ALIGN_PARAGRAPH.CENTER)
anggota = [a.split("|") for a in SAMPUL["anggota"].split("; ")]
ta = doc.add_table(rows=len(anggota), cols=2)
ta.alignment = WD_TABLE_ALIGNMENT.CENTER
ta.autofit = False
for i, (nama, nim) in enumerate(anggota):
    isi_runs(ta.cell(i, 0).paragraphs[0], nama)
    isi_runs(ta.cell(i, 1).paragraphs[0], nim)
atur_lebar(ta, [Cm(6.5), Cm(3.5)])
for _ in range(3):
    doc.add_paragraph()
for kunci in ("dosen", "prodi", "kampus", "waktu"):
    par = p(SAMPUL[kunci], align=WD_ALIGN_PARAGRAPH.CENTER)
    par.paragraph_format.space_after = Pt(2)
    if kunci in ("prodi", "kampus"):
        for r in par.runs:
            r.bold = True

# Isi di section baru (sampul tanpa kepala halaman dan nomor halaman)
isi = doc.add_section(WD_SECTION.NEW_PAGE)
isi.header.is_linked_to_previous = False
isi.footer.is_linked_to_previous = False
kepala_halaman(isi, SAMPUL["header"])
nomor_halaman(isi, mulai=1)

# ================= ISI (dari .md) =================
teks_isi = re.sub(r"<!-- SAMPUL\n.*?-->", "", teks_md, flags=re.S)
baris = teks_isi.splitlines()
i = 0
info_tabel = None      # (judul, persen) dari penanda "tabel:"
paragraf = []
baru_ganti_halaman = True   # awal section isi = halaman baru
h1_pertama = True


def tutup_paragraf():
    global paragraf, baru_ganti_halaman
    if paragraf:
        p(" ".join(paragraf))
        paragraf = []
        baru_ganti_halaman = False


while i < len(baris):
    b = baris[i].rstrip()
    s = b.strip()
    if s.startswith("<!--"):
        tutup_paragraf()
        komentar = s
        while not komentar.endswith("-->"):
            i += 1
            komentar += "\n" + baris[i]
        isi_k = komentar[4:-3].strip()
        if isi_k in ("LANDSCAPE", "PORTRAIT"):
            section_baru(isi_k == "LANDSCAPE")
            baru_ganti_halaman = True
        elif isi_k.startswith("tabel:"):
            bag = dict(x.strip().split(":", 1) for x in isi_k.split("|"))
            judul = bag.get("tabel", "").strip() or None
            persen = [float(x) for x in bag["lebar"].split(",")] if "lebar" in bag else None
            info_tabel = (judul, persen)
        i += 1
        continue
    if not s:
        tutup_paragraf(); i += 1; continue
    if s.startswith("#"):
        tutup_paragraf()
        tingkat = len(s) - len(s.lstrip("#"))
        teks = s[tingkat:].strip()
        if tingkat == 1:
            if not baru_ganti_halaman and not h1_pertama:
                doc.add_paragraph().add_run().add_break(WD_BREAK.PAGE)
            h1_pertama = False
        h = doc.add_heading("", level=tingkat)
        isi_runs(h, teks)
        h.paragraph_format.keep_with_next = True
        baru_ganti_halaman = False
        i += 1
        continue
    if s.startswith("|"):
        tutup_paragraf()
        blok = []
        while i < len(baris) and baris[i].startswith("|"):
            blok.append(sel(baris[i])); i += 1
        judul, persen = info_tabel or (None, None)
        tabel(blok[0], blok[2:], persen, judul)
        info_tabel = None
        baru_ganti_halaman = False
        continue
    mg = re.match(r"^!\[(.*)\]\((.*)\)$", s)
    if mg:
        tutup_paragraf()
        gambar(*mg.groups())
        baru_ganti_halaman = False
        i += 1
        continue
    mb = re.match(r"^- (.*)", s)
    mn = re.match(r"^(\d+)\. (.*)", s)
    if mb or mn:
        tutup_paragraf()
        tingkat = 1 if len(b) - len(b.lstrip()) >= 2 else 0
        butir(mb.group(1), tingkat=tingkat) if mb else butir(mn.group(2), nomor=mn.group(1), tingkat=tingkat)
        baru_ganti_halaman = False
        i += 1
        continue
    paragraf.append(s)
    i += 1
tutup_paragraf()

HASIL.mkdir(exist_ok=True)
doc.save(OUT)
print("Tersimpan:", OUT)
subprocess.run(["soffice", "--headless", "--convert-to", "pdf", "--outdir", str(HASIL), str(OUT)],
               check=True, capture_output=True)
print("Tersimpan:", OUT.with_suffix(".pdf"))
