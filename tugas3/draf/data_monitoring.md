# Data Induk Monitoring Proyek SPDC

> Berkas kerja Tugas 3 (Tahap 1). Dashboard Excel, laporan, dan slide **wajib** mengambil angka dari berkas ini. Kalau ada perubahan, ubah di sini dulu.
> Disusun: Kamis, 3 Desember 2026. Lihat [RENCANA_Tugas3.md](../RENCANA_Tugas3.md) dan [PANDUAN_Tugas3.md](../PANDUAN_Tugas3.md).
> **Status: disetujui pengguna, Kamis 3 Desember 2026** (angka simulasi, analisis, tindakan korektif, dan EAC utama; lihat Bagian 14). Butir yang perlu dicek ulang diberi tanda **[CEK]**.
> Baseline (WBS, jadwal, Risk Register) diambil dari Tugas 2 ([laporan_tugas2.md](../../tugas2/draf/laporan_tugas2.md)). Istilah dijelaskan di glosarium Panduan.

---

## 1. Identitas dan tanggal status

| Data | Isi |
|---|---|
| Proyek | Sistem Peringatan Dini Cuaca Publik (SPDC) Berbasis IoT (Audio-Visual) Terintegrasi Data BMKG |
| Topik Tugas 3 | IoT Monitoring |
| Sponsor | BPBD (Badan Penanggulangan Bencana Daerah) |
| Lingkup | 6 perangkat di 3 wilayah percontohan DIY (Kota Yogyakarta, Kab. Sleman, Kab. Bantul) |
| Mulai | Senin, 4 Januari 2027 (hari kerja ke-1) |
| Selesai menurut baseline | Selasa, 11 Mei 2027 (hari kerja ke-92, M6) |
| **Tanggal status** | **Jumat, 9 April 2027 = akhir minggu ke-14 = akhir hari kerja ke-70** |
| Cadangan waktu | 5 hari kerja (dari respons R-06 di Tugas 2), dipegang manajer proyek; batas paling lambat hari ke-97 (Selasa, 18 Mei 2027) |

**Alasan memilih minggu ke-14 (bukan minggu ke-13 seperti di rencana):**
- Fitur diagnosa jarak jauh (1.6.4) selesai pada hari ke-64 (aktual). Pada hari ke-65 data sensor daya dan keluaran baru berumur 1 hari, sehingga KPI sensor belum bermakna. Pada hari ke-70 datanya sudah 8 hari.
- Proyek sudah berjalan ±76% (cukup data untuk tren dan peramalan EAC), dan masih tersisa 22 hari kerja sampai akhir proyek untuk tindakan korektif.

**Konvensi hari kerja:** sama dengan Tugas 2. ES = 0 berarti mulai pada awal hari kerja ke-1; EF = 5 berarti selesai pada akhir hari kerja ke-5. Minggu ke-*n* berakhir pada hari kerja ke-5*n*.

**[CEK] Kalender.** Laporan Tugas 2 menyebut "hari libur nasional tidak dihitung", tetapi skrip ClickUp Tugas 2 hanya melewati Sabtu–Minggu (hari ke-92 = 11 Mei 2027 hanya cocok bila libur **tidak** dilewati). Tugas 3 mengikuti skrip ClickUp supaya tanggalnya sama dengan Gantt Tugas 2. Catatan: Idulfitri 1448 H diperkirakan ±9–10 Maret 2027 (minggu ke-10), Jumat Agung 26 Maret 2027, dan Kenaikan Isa Almasih 6 Mei 2027 jatuh di dalam jadwal.

---

## 2. Skenario sampai tanggal status

| Minggu | Hari kerja | Kejadian |
|---|---|---|
| 1–6 | 1–29 | Sesuai rencana. M1 (hari 5), M2 (hari 21), dan M3 (hari 29) tercapai tepat waktu. Survei lokasi (1.2.4) sedikit lebih mahal: transport +Rp 200.000 |
| 4–8 | 17–40 | Izin pemasangan (1.4.4) diajukan hari 17. Sampai hari 26 (10 hari kerja) belum dijawab, sehingga **pemicu R-02** tercapai dan izin dieskalasi ke BPBD. Izin terbit hari 40, terlambat 7 hari kerja tetapi masih di dalam *float* 37 hari, sehingga jadwal tidak terganggu |
| 7–10 | 32–48 | **R-01 terjadi.** Pesanan dikirim hari 32. Hari 36 resi pengiriman panel LED *outdoor* dan modem 4G belum ada (pemicu R-01). Respons dijalankan: pindah ke pemasok cadangan (harga +Rp 3.000.000) dan kirim kilat (+Rp 2.500.000). Komponen lengkap hari 48, terlambat 6 hari. Board ESP32 untuk prototipe dibeli di toko lokal, sehingga perakitan prototipe (1.6.1) bisa mulai hari 48 |
| 9–12 | 42–60 | *Fast tracking*: firmware (1.6.2) mulai hari 50 memakai board pengembangan, sebelum prototipe selesai, dengan lembur (biaya tenaga +20%). Keterlambatan jalur kritis turun dari 5 menjadi **4 hari**. Dasbor admin (1.5.5) dan pemantauan heartbeat (1.5.6) masing-masing mundur 1 hari karena penyimpanan data diagnostik sebagai deret waktu lebih rumit dari perkiraan; keduanya bukan jalur kritis |
| 12 | 60 | Fitur heartbeat (1.6.3) selesai (Jumat, 26 Maret 2027). Dua prototipe (P1, P2) mulai **uji ketahanan** (*burn-in*) dan mengirim data diagnostik ke server |
| 13 | 64 | Fitur diagnosa jarak jauh (1.6.4) selesai (Kamis, 1 April 2027). Data sensor daya dan keluaran mulai terkumpul |
| 13–14 | 65–68 | Uji perangkat keras (1.7.3) lulus |
| 14 | 69–70 | Perakitan unit produksi (1.6.5) dan uji integrasi (1.7.4) mulai bersamaan pada hari 69 (Kamis, 8 April 2027). Engineer IoT (EI) dibutuhkan di keduanya (**I-04**). Dua hari pertama uji integrasi menemukan dua bug kritis (**I-01**, **I-02**) |

---

## 3. Dasar anggaran

Anggaran (BAC) disusun **dari bawah ke atas** per *work package* (*bottom-up estimating*, PMBOK 4 §7.1.2.4): biaya tenaga ditambah material.

### 3.1 Tarif tenaga (biaya per orang-hari)

| Kode | Peran | Tarif/hari (Rp) |
|---|---|---|
| MP | Manajer Proyek | 1.000.000 |
| AS | Analis Sistem | 750.000 |
| PS | Programmer Server | 750.000 |
| EI | Engineer IoT (merangkap TL) | 750.000 |
| TL | Teknisi Lapangan (dirangkap EI) | 750.000 |
| QA | Penguji | 600.000 |

### 3.2 Aturan alokasi orang

- Satu orang penanggung jawab (PJ) per *work package*, kecuali:
  - 1.2.1 (AS + MP), 1.7.3 (QA + EI), 1.7.4 (QA + PS + EI), 1.7.5 (QA + EI), 1.7.6 (QA + AS);
  - 1.4.2 dan 1.4.4 hanya 0,3 orang (sebagian besar waktunya menunggu pemasok atau jawaban izin);
  - 1.1.2 (rapat dan laporan) 0,2 orang dan 1.1.3 (pengendalian perubahan dan risiko) 0,1 orang, sepanjang hari 5–89. Keduanya *level of effort* (pekerjaan pendukung yang nilainya bertambah seiring waktu, bukan karena hasil fisik).
- Biaya tenaga = tarif × jumlah orang × durasi.
- Biaya disebar **merata** sepanjang durasi *work package* (penyederhanaan, juga untuk material).

### 3.3 Material dan biaya lain

| WBS | Isi | Rp |
|---|---|---|
| 1.2.4 | Transport survei 6 lokasi | 1.000.000 |
| 1.4.2 | Komponen 8 unit (2 prototipe + 6 produksi) × ±Rp 7.500.000, ditambah 1 set cadangan (Rp 4.000.000) dan ongkos kirim (Rp 1.000.000) | 65.000.000 |
| 1.4.3 | Sewa VPS 12 bulan dan domain | 3.000.000 |
| 1.4.4 | Biaya izin, perjanjian lokasi, dan asuransi perangkat (respons R-10) | 4.500.000 |
| 1.4.5 | Alat pengembangan (board pengembangan, multimeter, solder) | 3.000.000 |
| 1.8.1 | Tiang/braket, kabel, dan transport pemasangan 6 lokasi | 6.000.000 |
| 1.8.4 | Materi sosialisasi dan konsumsi | 3.000.000 |
| 1.8.5 | Materi pelatihan operator | 1.500.000 |
| | **Jumlah** | **87.000.000** |

Rincian per unit komponen (±Rp 7.500.000): board ESP32, panel LED *outdoor* dan pengendalinya, lampu rotari, sirene dan penguat, modul *relay*, modem 4G, aki 12 V dan pengisi daya (UPS), *enclosure* IP65, sensor tegangan dan sensor arus (untuk diagnosa 1.6.4), serta kabel dan konektor.

### 3.4 Ringkasan anggaran

| Komponen | Rp |
|---|---|
| Biaya tenaga | 173.950.000 |
| Material dan biaya lain | 87.000.000 |
| **BAC** (*Budget at Completion*) | **260.950.000** |
| Cadangan kontinjensi 5% (*contingency reserve*, PMBOK 4 §7.1.2.6), dipegang manajer proyek, **di luar** BAC | 13.047.500 |
| **Anggaran proyek** (BAC + cadangan) | **273.997.500** |

Cadangan manajemen (*management reserve*) milik sponsor tidak dimodelkan.

---

## 4. Data per *work package*

Kolom rencana diambil dari Lampiran B Tugas 2. "Berjalan" = sedang dikerjakan pada tanggal status. % selesai pada *work package* yang sedang berjalan diukur dari hasil fisik:
- 1.6.5: 2 dari 6 unit produksi selesai dirakit (2/6 = 33%);
- 1.7.4: 8 dari 28 skenario uji integrasi lulus (8/28 = 29%);
- 1.1.2 dan 1.1.3: *level of effort*, sebanding dengan waktu berjalan (65 dari 84 hari = 77%).

Kolom % selesai di tabel dibulatkan; Excel memakai pecahan tepatnya (2/6, 8/28, 65/84).

EV = BAC × % selesai. AC = biaya aktual yang tercatat.

<!-- tabel: data_wp -->
| Kode | Work package | PJ | Orang | Tarif/hari | ES rencana | EF rencana | Biaya tenaga | Material | BAC | ES aktual | EF aktual | % selesai | AC |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1.1.1 | Project charter dan rencana proyek | MP | 1,0 | 1.000.000 | 0 | 5 | 5.000.000 | 0 | 5.000.000 | 0 | 5 | 100 | 5.000.000 |
| 1.1.2 | Rapat dan laporan kemajuan | MP | 0,2 | 200.000 | 5 | 89 | 16.800.000 | 0 | 16.800.000 | 5 | berjalan | 77 | 13.000.000 |
| 1.1.3 | Pengendalian perubahan dan pemantauan risiko | MP | 0,1 | 100.000 | 5 | 89 | 8.400.000 | 0 | 8.400.000 | 5 | berjalan | 77 | 6.500.000 |
| 1.1.4 | Penutupan proyek dan lessons learned | MP | 1,0 | 1.000.000 | 89 | 92 | 3.000.000 | 0 | 3.000.000 | – | – | 0 | 0 |
| 1.2.1 | Kebutuhan pemangku kepentingan | AS | 2,0 | 1.750.000 | 5 | 10 | 8.750.000 | 0 | 8.750.000 | 5 | 10 | 100 | 8.750.000 |
| 1.2.2 | Studi halaman peringatan dini BMKG | AS | 1,0 | 750.000 | 5 | 8 | 2.250.000 | 0 | 2.250.000 | 5 | 8 | 100 | 2.250.000 |
| 1.2.3 | Daftar wilayah sasaran dan variasi nama | AS | 1,0 | 750.000 | 10 | 13 | 2.250.000 | 0 | 2.250.000 | 10 | 13 | 100 | 2.250.000 |
| 1.2.4 | Survei lokasi pemasangan | TL | 1,0 | 750.000 | 10 | 16 | 4.500.000 | 1.000.000 | 5.500.000 | 10 | 16 | 100 | 5.700.000 |
| 1.2.5 | Spesifikasi kebutuhan sistem (SRS) | AS | 1,0 | 750.000 | 16 | 21 | 3.750.000 | 0 | 3.750.000 | 16 | 21 | 100 | 3.750.000 |
| 1.3.1 | Arsitektur sistem | AS | 1,0 | 750.000 | 21 | 24 | 2.250.000 | 0 | 2.250.000 | 21 | 24 | 100 | 2.250.000 |
| 1.3.2 | Desain logika status peringatan | AS | 1,0 | 750.000 | 24 | 26 | 1.500.000 | 0 | 1.500.000 | 24 | 26 | 100 | 1.500.000 |
| 1.3.3 | Desain database wilayah dan perangkat | PS | 1,0 | 750.000 | 24 | 26 | 1.500.000 | 0 | 1.500.000 | 24 | 26 | 100 | 1.500.000 |
| 1.3.4 | Desain rangkaian perangkat keras | EI | 1,0 | 750.000 | 24 | 29 | 3.750.000 | 0 | 3.750.000 | 24 | 29 | 100 | 3.750.000 |
| 1.3.5 | Desain pesan LED dan pola audio-lampu | AS | 1,0 | 750.000 | 21 | 23 | 1.500.000 | 0 | 1.500.000 | 21 | 23 | 100 | 1.500.000 |
| 1.3.6 | Desain dasbor admin | PS | 1,0 | 750.000 | 26 | 29 | 2.250.000 | 0 | 2.250.000 | 26 | 29 | 100 | 2.250.000 |
| 1.4.1 | Daftar komponen (BOM) | EI | 1,0 | 750.000 | 29 | 31 | 1.500.000 | 0 | 1.500.000 | 29 | 31 | 100 | 1.500.000 |
| 1.4.2 | Pemilihan pemasok dan pembelian komponen | MP | 0,3 | 300.000 | 31 | 42 | 3.300.000 | 65.000.000 | 68.300.000 | 31 | 48 | 100 | 75.600.000 |
| 1.4.3 | Sewa server (VPS) dan domain | PS | 1,0 | 750.000 | 24 | 25 | 750.000 | 3.000.000 | 3.750.000 | 24 | 25 | 100 | 3.750.000 |
| 1.4.4 | Izin pemasangan | MP | 0,3 | 300.000 | 16 | 33 | 5.100.000 | 4.500.000 | 9.600.000 | 16 | 40 | 100 | 11.700.000 |
| 1.4.5 | Penyiapan alat pengembangan | PS | 1,0 | 750.000 | 5 | 7 | 1.500.000 | 3.000.000 | 4.500.000 | 5 | 7 | 100 | 4.500.000 |
| 1.5.1 | Modul pemantau BMKG (Playwright) | PS | 1,0 | 750.000 | 29 | 34 | 3.750.000 | 0 | 3.750.000 | 29 | 34 | 100 | 3.750.000 |
| 1.5.2 | Modul pencocokan nama wilayah | PS | 1,0 | 750.000 | 34 | 38 | 3.000.000 | 0 | 3.000.000 | 34 | 38 | 100 | 3.000.000 |
| 1.5.3 | Modul pengelola status peringatan | PS | 1,0 | 750.000 | 38 | 41 | 2.250.000 | 0 | 2.250.000 | 38 | 41 | 100 | 2.250.000 |
| 1.5.4 | Layanan pengirim perintah (MQTT) | PS | 1,0 | 750.000 | 29 | 32 | 2.250.000 | 0 | 2.250.000 | 29 | 32 | 100 | 2.250.000 |
| 1.5.5 | Dasbor admin | PS | 1,0 | 750.000 | 41 | 49 | 6.000.000 | 0 | 6.000.000 | 41 | 50 | 100 | 6.750.000 |
| 1.5.6 | Pemantauan heartbeat dan notifikasi admin | PS | 1,0 | 750.000 | 32 | 35 | 2.250.000 | 0 | 2.250.000 | 32 | 36 | 100 | 3.000.000 |
| 1.6.1 | Perakitan prototipe | EI | 1,0 | 750.000 | 42 | 45 | 2.250.000 | 0 | 2.250.000 | 47 | 50 | 100 | 2.250.000 |
| 1.6.2 | Firmware C++ | EI | 1,0 | 750.000 | 45 | 53 | 6.000.000 | 0 | 6.000.000 | 49 | 57 | 100 | 7.200.000 |
| 1.6.3 | Fitur heartbeat dan sambung ulang otomatis | EI | 1,0 | 750.000 | 53 | 56 | 2.250.000 | 0 | 2.250.000 | 57 | 60 | 100 | 2.250.000 |
| 1.6.4 | Fitur diagnosa jarak jauh | EI | 1,0 | 750.000 | 56 | 60 | 3.000.000 | 0 | 3.000.000 | 60 | 64 | 100 | 3.000.000 |
| 1.6.5 | Perakitan unit produksi | EI | 1,0 | 750.000 | 64 | 70 | 4.500.000 | 0 | 4.500.000 | 68 | berjalan | 33 | 1.500.000 |
| 1.7.1 | Uji unit perangkat lunak | QA | 1,0 | 600.000 | 49 | 52 | 1.800.000 | 0 | 1.800.000 | 49 | 52 | 100 | 1.800.000 |
| 1.7.2 | Uji pencocokan nama wilayah | QA | 1,0 | 600.000 | 38 | 40 | 1.200.000 | 0 | 1.200.000 | 38 | 40 | 100 | 1.200.000 |
| 1.7.3 | Uji perangkat keras | QA | 2,0 | 1.350.000 | 60 | 64 | 5.400.000 | 0 | 5.400.000 | 64 | 68 | 100 | 5.400.000 |
| 1.7.4 | Uji integrasi ujung ke ujung | QA | 3,0 | 2.100.000 | 64 | 71 | 14.700.000 | 0 | 14.700.000 | 68 | berjalan | 29 | 4.200.000 |
| 1.7.5 | Uji kegagalan | QA | 2,0 | 1.350.000 | 71 | 76 | 6.750.000 | 0 | 6.750.000 | – | – | 0 | 0 |
| 1.7.6 | Uji coba lapangan dan UAT | QA | 2,0 | 1.350.000 | 76 | 86 | 13.500.000 | 0 | 13.500.000 | – | – | 0 | 0 |
| 1.8.1 | Pemasangan perangkat di lokasi | TL | 1,0 | 750.000 | 70 | 75 | 3.750.000 | 6.000.000 | 9.750.000 | – | – | 0 | 0 |
| 1.8.2 | Deploy perangkat lunak server dan pengamanan dasar | PS | 1,0 | 750.000 | 52 | 54 | 1.500.000 | 0 | 1.500.000 | 52 | 54 | 100 | 1.500.000 |
| 1.8.3 | Konfigurasi wilayah dan pendaftaran perangkat | PS | 1,0 | 750.000 | 75 | 76 | 750.000 | 0 | 750.000 | – | – | 0 | 0 |
| 1.8.4 | Sosialisasi ke warga | MP | 1,0 | 1.000.000 | 75 | 78 | 3.000.000 | 3.000.000 | 6.000.000 | – | – | 0 | 0 |
| 1.8.5 | Pelatihan operator | AS | 1,0 | 750.000 | 76 | 78 | 1.500.000 | 1.500.000 | 3.000.000 | – | – | 0 | 0 |
| 1.8.6 | Serah terima dan dokumentasi | MP | 1,0 | 1.000.000 | 86 | 89 | 3.000.000 | 0 | 3.000.000 | – | – | 0 | 0 |

Penyebab selisih AC terhadap anggaran:

| WBS | Selisih (Rp) | Penyebab |
|---|---|---|
| 1.2.4 | +200.000 | Transport survei |
| 1.4.2 | +7.300.000 | Pemasok cadangan +3.000.000, kirim kilat +2.500.000, waktu MP +6 hari × 0,3 orang +1.800.000 (R-01) |
| 1.4.4 | +2.100.000 | Waktu MP +7 hari × 0,3 orang (R-02) |
| 1.5.5, 1.5.6 | +750.000 masing-masing | Masing-masing +1 hari kerja |
| 1.6.2 | +1.200.000 | Lembur 20% untuk *fast tracking* |

---

## 5. Ringkasan EVM pada tanggal status

| Ukuran | Rumus | Nilai | Arti |
|---|---|---|---|
| BAC | jumlah anggaran semua *work package* | Rp 260.950.000 | Total anggaran baseline |
| PV | anggaran pekerjaan yang dijadwalkan selesai sampai hari ke-70 | Rp 207.400.000 | 79,5% dari BAC |
| EV | Σ (BAC *work package* × % selesai) | Rp 196.000.000 | **75,1% dari BAC = progres proyek** |
| AC | biaya aktual | Rp 208.300.000 | 79,8% dari BAC |
| SV | EV − PV | −Rp 11.400.000 | Terlambat (−5,5% dari PV) |
| CV | EV − AC | −Rp 12.300.000 | Melebihi anggaran (−6,3% dari EV) |
| SPI | EV / PV | 0,945 | Setiap hari kerja hanya menghasilkan 94,5% dari rencana |
| CPI | EV / AC | 0,941 | Setiap Rp 1 hanya menghasilkan pekerjaan senilai Rp 0,94 |
| EAC (1) | AC + (BAC − EV) | Rp 273.250.000 | Sisa pekerjaan berjalan sesuai anggaran (penyimpangan dianggap sekali terjadi) |
| **EAC (2)** | **BAC / CPI** | **Rp 277.325.944** | **Efisiensi biaya sekarang berlanjut. Dipakai sebagai EAC utama** |
| EAC (3) | AC + (BAC − EV) / (CPI × SPI) | Rp 281.340.718 | Biaya dan jadwal sama-sama memengaruhi sisa pekerjaan (pesimis) |
| ETC | EAC (2) − AC | Rp 69.025.944 | Biaya untuk menyelesaikan sisa pekerjaan |
| VAC | BAC − EAC (2) | −Rp 16.375.944 | Diperkirakan melebihi BAC |
| TCPI (BAC) | (BAC − EV) / (BAC − AC) | 1,234 | Efisiensi yang dibutuhkan agar tetap dalam BAC: **tidak realistis** (CPI sekarang 0,941) |

**Alasan memakai EAC (2) sebagai EAC utama:** sebagian penyimpangan biaya memang sekali terjadi (komponen sudah dibeli), sehingga EAC (1) terlalu optimis. Namun sisa pekerjaan adalah pengujian dan pemasangan yang masih dibayangi R-06 (bug) dan bentrok alokasi EI (I-04). Jadi efisiensi biaya sekarang kemungkinan berlanjut.

**Perbandingan dengan cadangan:** EAC (2) Rp 277,3 juta melampaui anggaran proyek (BAC + cadangan kontinjensi = Rp 274,0 juta) sebesar **±Rp 3,3 juta**. EAC (1) Rp 273,25 juta masih di dalamnya.

---

## 6. Kurva S mingguan (kumulatif, Rp)

PV dihitung dari jadwal baseline; EV dan AC dari jadwal aktual sampai minggu ke-14. Excel menghitung ulang nilai ini dari tabel Bagian 4; tabel ini menjadi pembanding.

<!-- tabel: kurva_s -->
| Minggu | Hari kerja ke- | Tanggal | PV | EV | AC |
|---|---|---|---|---|---|
| 1 | 5 | 08-01-2027 | 5.000.000 | 5.000.000 | 5.000.000 |
| 2 | 10 | 15-01-2027 | 22.000.000 | 22.000.000 | 22.000.000 |
| 3 | 15 | 22-01-2027 | 30.333.333 | 30.333.333 | 30.500.000 |
| 4 | 20 | 29-01-2027 | 38.008.824 | 37.350.000 | 37.900.000 |
| 5 | 25 | 05-02-2027 | 52.832.353 | 51.350.000 | 52.337.500 |
| 6 | 30 | 12-02-2027 | 66.155.882 | 63.850.000 | 65.275.000 |
| 7 | 35 | 19-02-2027 | 102.436.364 | 91.108.088 | 95.250.735 |
| 8 | 40 | 26-02-2027 | 139.931.818 | 120.208.824 | 127.123.529 |
| 9 | 45 | 05-03-2027 | 159.850.000 | 145.213.725 | 154.608.824 |
| 10 | 50 | 12-03-2027 | 168.700.000 | 165.700.000 | 176.950.000 |
| 11 | 55 | 19-03-2027 | 176.650.000 | 173.650.000 | 185.650.000 |
| 12 | 60 | 26-03-2027 | 181.900.000 | 178.900.000 | 191.200.000 |
| 13 | 65 | 02-04-2027 | 191.650.000 | 184.750.000 | 197.050.000 |
| 14 | 70 | 09-04-2027 | 207.400.000 | 196.000.000 | 208.300.000 |
| 15 | 75 | 16-04-2027 | 226.150.000 | | |
| 16 | 80 | 23-04-2027 | 244.150.000 | | |
| 17 | 85 | 30-04-2027 | 252.400.000 | | |
| 18 | 90 | 07-05-2027 | 258.950.000 | | |
| 19 | 92 | 11-05-2027 | 260.950.000 | | |

Catatan: EV minggu ke-4 sampai ke-9 sedikit di bawah PV karena izin (1.4.4) dan pembelian komponen (1.4.2) berjalan lebih lambat. Di minggu ke-10 EV hampir menyusul PV, lalu tertinggal lagi karena jalur kritis perangkat keras mundur 4 hari.

---

## 7. Anggaran per fase pada tanggal status (Rp)

<!-- tabel: per_fase -->
| Fase | BAC | PV | EV | AC | SV | CV | CPI |
|---|---|---|---|---|---|---|---|
| 1.1 Manajemen Proyek | 33.200.000 | 24.500.000 | 24.500.000 | 24.500.000 | 0 | 0 | 1,00 |
| 1.2 Analisis Kebutuhan | 22.500.000 | 22.500.000 | 22.500.000 | 22.700.000 | 0 | −200.000 | 0,99 |
| 1.3 Desain Sistem | 12.750.000 | 12.750.000 | 12.750.000 | 12.750.000 | 0 | 0 | 1,00 |
| 1.4 Pengadaan | 87.650.000 | 87.650.000 | 87.650.000 | 97.050.000 | 0 | −9.400.000 | 0,90 |
| 1.5 Pengembangan Perangkat Lunak Server | 19.500.000 | 19.500.000 | 19.500.000 | 21.000.000 | 0 | −1.500.000 | 0,93 |
| 1.6 Pengembangan Perangkat IoT | 18.000.000 | 18.000.000 | 15.000.000 | 16.200.000 | −3.000.000 | −1.200.000 | 0,93 |
| 1.7 Pengujian | 43.350.000 | 21.000.000 | 12.600.000 | 12.600.000 | −8.400.000 | 0 | 1,00 |
| 1.8 Pemasangan dan Peluncuran | 24.000.000 | 1.500.000 | 1.500.000 | 1.500.000 | 0 | 0 | 1,00 |
| **Total** | **260.950.000** | **207.400.000** | **196.000.000** | **208.300.000** | **−11.400.000** | **−12.300.000** | **0,94** |

Pembengkakan biaya terbesar ada di fase Pengadaan (R-01). Keterlambatan nilai pekerjaan terbesar ada di fase Pengujian dan Perangkat IoT (jalur kritis).

---

## 8. Status milestone

Perkiraan tanggal dihitung dengan menggeser seluruh sisa jalur kritis 4 hari kerja, **tanpa** tindakan korektif.

<!-- tabel: milestone -->
| Kode | Milestone | Rencana (hari ke-) | Tanggal rencana | Aktual/perkiraan (hari ke-) | Tanggal aktual/perkiraan | Selisih (hari kerja) | Status |
|---|---|---|---|---|---|---|---|
| M1 | Proyek disahkan | 5 | 08-01-2027 | 5 | 08-01-2027 | 0 | Selesai tepat waktu |
| M2 | Kebutuhan disetujui sponsor | 21 | 01-02-2027 | 21 | 01-02-2027 | 0 | Selesai tepat waktu |
| M3 | Desain disetujui | 29 | 11-02-2027 | 29 | 11-02-2027 | 0 | Selesai tepat waktu |
| M4 | UAT disetujui sponsor | 86 | 03-05-2027 | 90 | 07-05-2027 | +4 | Delayed |
| M5 | Sistem diserahterimakan | 89 | 06-05-2027 | 93 | 12-05-2027 | +4 | Delayed |
| M6 | Proyek ditutup | 92 | 11-05-2027 | 96 | 17-05-2027 | +4 | Delayed (masih dalam cadangan waktu; batas hari ke-97, 18-05-2027) |

Aturan status: **Selesai tepat waktu**; **On-track** (perkiraan ≤ rencana); **Delayed** (perkiraan > rencana); **Kritis** (perkiraan > hari ke-97, yaitu melewati cadangan waktu).

---

## 9. Status risiko

Level mengikuti skala Tugas 2 (K × D, 1–25), lalu dipetakan ke tiga level soal: **High** = Tinggi/Kritikal (13–25), **Medium** = Sedang (6–12), **Low** = Rendah (1–5). *Heatmap* memuat risiko berstatus Aktif saja.

<!-- tabel: risiko -->
| ID | Risiko (ringkas) | WBS | K awal | D awal | Skor awal | K kini | D kini | Skor kini | Level kini | Status | Status mitigasi | Tren | Catatan |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| R-01 | Pengiriman komponen terlambat | 1.4.2 | 4 | 4 | 16 | – | – | – | – | Terjadi → ditutup | Selesai | – | Terjadi hari 36–48; respons berjalan (pemasok cadangan, kirim kilat, *fast tracking*); semua komponen diterima. Dampak: +6 hari pada 1.4.2, +4 hari pada jalur kritis, +Rp 7,3 juta |
| R-02 | Izin pemasangan terlambat | 1.4.4, 1.8.1 | 2 | 4 | 8 | – | – | – | – | Ditutup | Selesai | – | Pemicu tercapai hari 26 → dieskalasi ke BPBD; izin terbit hari 40, masih dalam *float* |
| R-03 | Situs BMKG berubah atau membatasi akses | 1.5.1 | 3 | 5 | 15 | 2 | 3 | 6 | Medium | Aktif | Selesai (status "gagal muat", mode manual siap) | Tetap | Belum pernah gagal muat 3 kali berturut-turut |
| R-04 | Salah cocok nama wilayah | 1.5.2, 1.7.2 | 3 | 4 | 12 | 1 | 4 | 4 | Low | Aktif | Selesai | Turun | Uji 1.7.2 lulus: 0 salah cocok |
| R-05 | Listrik/internet di lokasi putus | 1.6.3, 1.7.5 | 3 | 4 | 12 | 4 | 3 | 12 | Medium | Aktif | Berjalan | **Naik** | Data diagnostik: MQTT putus ±1 kali/hari (I-01). Baterai lolos uji |
| R-06 | Bug jauh lebih banyak saat uji integrasi | 1.7.4, 1.7.5 | 3 | 3 | 9 | 4 | 4 | 16 | **High** | Aktif | Berjalan | **Naik** | 2 bug kritis di hari ke-2 uji integrasi (I-01, I-02); pemicu (bug berat masih terbuka di hari ke-5 uji integrasi) belum tercapai; hari ke-5 jatuh pada hari kerja ke-73 (Rabu, 14 April 2027) |
| R-07 | EI berhalangan (firmware hanya dikuasai satu orang) | 1.6.x | 2 | 4 | 8 | 3 | 4 | 12 | Medium | Aktif | Berjalan | **Naik** | EI dibutuhkan bersamaan di 1.6.5, 1.7.4, dan perbaikan bug (I-04) |
| R-08 | Kode dibantu AI tanpa diperiksa teliti | 1.5.x, 1.6.x | 3 | 4 | 12 | 2 | 3 | 6 | Medium | Aktif | Berjalan | Tetap | Tinjauan kode berjalan; tidak ada data rahasia di repositori |
| R-09 | Warga mengeluh soal sirene | 1.3.5, 1.8.4 | 4 | 3 | 12 | 2 | 3 | 6 | Medium | Aktif | Belum mulai (sosialisasi minggu 16) | Tetap | Pola bunyi sudah disepakati di desain |
| R-10 | Perangkat dicuri atau dirusak | 1.8.1 | 2 | 3 | 6 | 2 | 2 | 4 | Low | Aktif | Selesai (asuransi dan perjanjian lokasi) | Turun | Pemasangan belum dimulai |

Ringkasan: 8 risiko aktif = **1 High** (R-06), **5 Medium** (R-03, R-05, R-07, R-08, R-09), **2 Low** (R-04, R-10). Dua risiko ditutup (R-01 terjadi dan sudah ditangani; R-02).

---

## 10. Issues (masalah terbuka)

*Issue* adalah masalah yang **sudah terjadi**, berbeda dengan risiko yang belum terjadi.

<!-- tabel: issues -->
| ID | Masalah | Sumber data | Terkait | PJ | Prioritas | Status | Target selesai |
|---|---|---|---|---|---|---|---|
| I-01 | MQTT kedua prototipe putus ±1 kali sehari karena *timeout* koneksi (kode −4), selalu setelah tersambung hampir tepat 24 jam. Dugaan: sesi diputus router atau *broker* secara berkala (masa sewa DHCP atau batas sesi) | Diagnostik P1, P2 | R-05, R-06, KPI K-07 | PS + EI | Tinggi (bug kritis) | Diselidiki | Sebelum uji kegagalan 1.7.5 |
| I-02 | Reset *watchdog* pada P2 saat uji integrasi (8 Apr 2027). Dugaan: firmware tertahan terlalu lama saat menyambung ulang | Diagnostik P2 | R-06 | EI | Tinggi (bug kritis) | Diperbaiki | Sebelum uji kegagalan 1.7.5 |
| I-03 | Uji keluaran P2: lampu 1 kali tidak terdeteksi menyala (1 dari 20 perintah). Dugaan: sambungan sensor arus longgar | Diagnostik P2 | KPI K-09 | EI | Sedang | Diperiksa | Sebelum pemasangan 1.8.1 |
| I-04 | EI dibutuhkan bersamaan di perakitan unit produksi (1.6.5) dan uji integrasi (1.7.4), serta untuk perbaikan I-01 dan I-02, karena keterlambatan menggeser keduanya ke hari yang sama (hari 69–74) | Jadwal aktual | R-07 | MP | Tinggi | Terbuka | Segera (lihat tindakan korektif) |

---

## 11. KPI

Ambang warna mengikuti pola merah-kuning-hijau (RAG, PMBOK 7 §2.7.3.1). *Leading indicator* memberi tanda dini; *lagging indicator* mengukur hasil yang sudah terjadi (slide 11 hlm. 9; PMBOK 7 §2.7.1.1).

<!-- tabel: kpi -->
| ID | Kelompok | KPI | Rumus/sumber | Target | Hijau | Kuning | Merah | Aktual | Status | Jenis | Catatan |
|---|---|---|---|---|---|---|---|---|---|---|---|
| K-01 | Proyek | SPI | EV / PV | ≥ 1,00 | ≥ 0,95 | 0,90 – < 0,95 | < 0,90 | 0,945 | Kuning | Lagging | Jalur kritis mundur 4 hari kerja akibat R-01 |
| K-02 | Proyek | CPI | EV / AC | ≥ 1,00 | ≥ 0,95 | 0,90 – < 0,95 | < 0,90 | 0,941 | Kuning | Lagging | Harga komponen, kirim kilat, dan lembur; CPI fase Pengadaan 0,90 |
| K-03 | Proyek | Milestone tepat waktu | milestone jatuh tempo yang selesai tepat waktu ÷ milestone jatuh tempo | 100% | 100% | 80 – < 100% | < 80% | 3/3 = 100% | Hijau | Lagging | M1–M3 tepat waktu; M4–M6 diperkirakan +4 hari |
| K-04 | Proyek | Risiko High aktif | jumlah risiko aktif dengan skor ≥ 13 | 0 | 0 | 1 | ≥ 2 | 1 (R-06) | Kuning | Leading | R-06 naik ke High setelah 2 bug kritis |
| K-05 | Proyek | Bug kritis terbuka | jumlah bug kritis belum ditutup | 0 sebelum UAT (hari 76) | 0 | 1–2 | ≥ 3 | 2 (I-01, I-02) | Kuning | Leading | MQTT putus harian (I-01) dan reset watchdog (I-02) |
| K-06 | Produk (perangkat uji) | Keberhasilan kirim MQTT | dikirim ÷ (dikirim + gagal) | ≥ 99,5% | ≥ 99,5% | 98 – < 99,5% | < 98% | 53.386/53.386 = 100% | Hijau | Lagging | Tidak ada pesan gagal selama 14 hari |
| K-07 | Produk (perangkat uji) | Frekuensi putus MQTT | jumlah putus ÷ unit-hari | ≤ 0,5/hari | ≤ 0,5 | > 0,5 – 1,0 | > 1,0 | 29/28 = 1,04/hari | Merah | Leading | Putus setiap ±24 jam (I-01); diperbaiki sebelum uji kegagalan 1.7.5 |
| K-08 | Produk (sensor daya) | Kondisi daya | unit dengan tegangan aki minimum ≥ 12,2 V ÷ jumlah unit | 100% | 100% | 90 – < 100% | < 90% | 2/2 = 100% | Hijau | Leading | Tegangan aki minimum 12,5–12,7 V |
| K-09 | Produk (sensor arus) | Keberhasilan uji keluaran | perintah uji yang terdeteksi menyalakan sirene/lampu ÷ perintah uji | ≥ 99% | ≥ 99% | 95 – < 99% | < 95% | 39/40 = 97,5% | Kuning | Lagging | Lampu P2 1 kali tidak terdeteksi (I-03) |

Ringkasan warna: 3 hijau, 5 kuning, 1 merah.

---

## 12. Data diagnostik perangkat uji

Dua prototipe (P1, P2) menjalani uji ketahanan di laboratorium sejak Jumat, 26 Maret 2027 (selesainya 1.6.3) sampai tanggal status: **14 hari = 28 unit-hari**. Data sensor daya dan keluaran tersedia sejak Kamis, 1 April 2027 (selesainya 1.6.4): 8 hari. Server menjumlahkan penghitung lintas *boot*, jadi angka MQTT di bawah adalah total 14 hari, bukan sejak *boot* terakhir.

Format laporan mengikuti contoh data firmware dari pengguna (3 Des 2026); angkanya disesuaikan dengan lama uji.

<!-- tabel: diagnostik -->
| Data | P1 | P2 |
|---|---|---|
| Uptime sejak *boot* terakhir | 8 hari 02:41:15 | 1 hari 05:48:12 |
| Boot ke- | 37 | 41 |
| Reset terakhir | restart software (pembaruan firmware 1.6.4, 1 Apr) | **watchdog** (8 Apr, saat uji integrasi) |
| Riwayat reset (terbaru dulu) | restart software, power-on, restart software, power-on, power-on | watchdog, restart software, power-on, restart software, power-on |
| Heap bebas (minimum, blok terbesar) | 203.104 B (165.220 B; 110.580 B) | 198.560 B (158.012 B; 98.304 B) |
| RSSI Wi-Fi | −67 dBm | −72 dBm |
| Wi-Fi putus (14 hari) · alasan terakhir | 2 kali · 2 (auth kedaluwarsa) | 4 kali · 2 (auth kedaluwarsa) |
| MQTT putus (14 hari) | 15 kali | 14 kali |
| Putus MQTT terakhir | *timeout* koneksi (−4) setelah tersambung 0 hari 23:58:10 | *timeout* koneksi (−4) setelah tersambung 0 hari 23:55:47 |
| Pesan MQTT dikirim · gagal (14 hari) | 26.874 · 0 | 26.512 · 0 |
| Tegangan aki minimum (8 hari) | 12,7 V | 12,5 V |
| Uji keluaran (8 hari) | 20/20 | 19/20 (lampu 1 kali tidak terdeteksi) |

Data RSSI (P2 −72 dBm, sedikit di bawah batas −70 dBm) dan reset *watchdog* tidak dijadikan KPI tersendiri, tetapi tampil di dashboard sebagai bagian dari *issues* I-01 dan I-02.

---

## 13. Analisis dan tindakan korektif

**Kesimpulan kondisi proyek:**
- Proyek **terlambat** (SPI 0,945; jalur kritis mundur 4 hari kerja) dan **sedikit melebihi anggaran** (CPI 0,941). Penyebab utamanya R-01 (komponen terlambat), yang dampak jadwalnya sudah dikurangi dengan *fast tracking*.
- Tanpa tindakan, M4 (UAT) mundur ke 7 Mei 2027 dan proyek selesai 17 Mei 2027, masih di dalam cadangan waktu 5 hari tetapi hanya tersisa 1 hari.
- EAC (2) Rp 277,3 juta melampaui BAC + cadangan kontinjensi (Rp 274,0 juta). TCPI 1,23 menunjukkan BAC tidak lagi realistis.
- Tanda dini paling penting justru dari data perangkat: MQTT putus ±1 kali/hari (K-07 merah) dan dua bug kritis membuat R-06 naik menjadi High.

**Tindakan korektif** (proses PMBOK 4: *Control Schedule* §6.6, *Control Costs* §7.3, *Monitor and Control Risks* §11.6; perubahan baseline lewat *Perform Integrated Change Control* §4.5):

| No | Tindakan | Teknik | Dampak yang diharapkan | Biaya |
|---|---|---|---|---|
| 1 | Tambah 1 teknisi harian untuk perakitan unit produksi (1.6.5), sehingga EI fokus pada uji integrasi dan perbaikan I-01/I-02 | *Crashing* (PMBOK 4 §6.5.2.7) | Mengatasi I-04 dan menurunkan R-07; 1.6.5 tidak menahan 1.7.4 | ±Rp 2.400.000 (6 hari × Rp 400.000) |
| 2 | Mulai pemasangan (1.8.1) begitu 3 unit pertama selesai dirakit dan lulus uji, tidak menunggu keenam unit | *Fast tracking* (PMBOK 4 §6.5.2.7) | Menghemat ±2 hari pada jalur kritis | Tidak ada; risiko pengerjaan ulang bila ada cacat unit |
| 3 | Selesaikan I-01 dan I-02 sebelum uji kegagalan (1.7.5); tambah skenario uji koneksi lebih dari 24 jam | Tindakan korektif mutu | Menurunkan R-06 dan R-05; K-07 diharapkan ≤ 0,5/hari | Termasuk dalam 1.7.4 |
| 4 | Pertahankan cadangan waktu 5 hari; target pemulihan: M4 hari ke-87 (4 Mei 2027) | Pengendalian jadwal | Proyek kembali hampir sesuai baseline | – |
| 5 | Ajukan pemakaian cadangan kontinjensi ke sponsor dan pantau CPI setiap minggu; bila EAC tetap di atas Rp 274 juta, ajukan permintaan perubahan anggaran | *Perform Integrated Change Control* (§4.5) | Baseline biaya tetap sah dan disetujui | – |
| 6 | Laporkan kondisi ini dan rencana pemulihannya ke BPBD di rapat status minggu ke-15 (1.1.2) | Komunikasi pemangku kepentingan | Sponsor tidak terkejut di akhir proyek | – |

---

## 14. Keputusan pengguna

Nomor 1–7 serta Bagian 13 disetujui pengguna pada Kamis, 3 Desember 2026.

| No | Hal | Isi |
|---|---|---|
| 1 | Tanggal status | Jumat, 9 April 2027 (minggu ke-14, hari ke-70) |
| 2 | Skenario | R-01 terjadi; jalur kritis mundur 4 hari; SPI 0,945, CPI 0,941 |
| 3 | Tarif tenaga dan material (BAC Rp 260,95 juta) | Bagian 3 |
| 4 | Cadangan kontinjensi 5% di luar BAC | Bagian 3.4 |
| 5 | EAC utama = BAC / CPI | Bagian 5 |
| 6 | Sembilan KPI dan ambang warnanya | Bagian 11 |
| 7 | Data diagnostik P1/P2 | Bagian 12 |
| 8 | Kalender tanpa libur nasional, sama dengan ClickUp Tugas 2 | [CEK] Bagian 1 |
