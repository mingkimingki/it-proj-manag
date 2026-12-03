"""Membuat gambar dashboard untuk laporan dan slide Tugas 3.

Hasil (di folder gambar/):
- dashboard.png          : lembar Dashboard utuh, 160 dpi
- elemen_*.png           : potongan per elemen untuk Bab 4 laporan, 300 dpi

Jalankan setelah hasil/Tugas3_Dashboard_SPDC.xlsx dibuat dan dihitung ulang (recalc):
    .venv/bin/python tugas3/draf/potong_gambar.py
Butuh LibreOffice (soffice), pdftoppm (poppler-utils), dan Pillow.
"""
import subprocess
import tempfile
from pathlib import Path

from PIL import Image

DIR = Path(__file__).resolve().parent
GAMBAR = DIR / "gambar"
XLSX = DIR.parent / "hasil" / "Tugas3_Dashboard_SPDC.xlsx"

# Ukuran halaman Dashboard pada 160 dpi (A3 tegak, area cetak terpakai)
LEBAR, TINGGI = 1871, 2200
# Kotak (kiri, atas, kanan, bawah) dalam piksel pada 160 dpi
POTONGAN = {
    "elemen_1_progress.png": (40, 172, 645, 470),
    "elemen_2_kpi.png": (40, 485, 935, 868),
    "elemen_3_evm.png": (700, 172, 1300, 470),
    "elemen_3_kurva_s.png": (1360, 172, 1832, 470),
    "elemen_4_risiko.png": (40, 912, 1450, 1352),
    "elemen_4_issues.png": (1505, 912, 1832, 1240),
    "elemen_5_jadwal.png": (995, 485, 1832, 768),
    "elemen_6_anggaran.png": (40, 1372, 715, 1700),
    "elemen_6_per_fase.png": (775, 1372, 1832, 1700),
}


def render(pdf, dpi, keluar):
    s = dpi / 160
    subprocess.run(["pdftoppm", "-f", "1", "-l", "1", "-r", str(dpi), "-x", "0", "-y", "0",
                    "-W", str(round(LEBAR * s)), "-H", str(round(TINGGI * s)), "-png", "-singlefile",
                    str(pdf), str(keluar.with_suffix(""))], check=True)
    return Image.open(keluar)


with tempfile.TemporaryDirectory() as tmp:
    tmp = Path(tmp)
    subprocess.run(["soffice", "--headless", "--convert-to", "pdf", "--outdir", str(tmp), str(XLSX)],
                   check=True, capture_output=True, timeout=240)
    pdf = tmp / (XLSX.stem + ".pdf")

    render(pdf, 160, tmp / "d160.png").save(GAMBAR / "dashboard.png")
    print("dashboard.png: 160 dpi")

    s = 300 / 160
    dash = render(pdf, 300, tmp / "d300.png")
    for nama, kotak in POTONGAN.items():
        k = tuple(round(v * s) for v in kotak)
        dash.crop(k).save(GAMBAR / nama, dpi=(300, 300))
        print(f"{nama}: {k[2] - k[0]} × {k[3] - k[1]} piksel, 300 dpi")
