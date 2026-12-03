# Rencana Tugas 3: Dashboard Monitoring Proyek SPDC

> Berkas kerja: rencana dan tahapan pengerjaan Tugas 3.
> Sumber soal: `Tugas IT-Project-Management - Monitoring-and-Controlling.pdf` (folder ini), sama dengan slide dosen Pertemuan 11 (`materi/Slide Dosen (Melwin Syafrizal)-20261025/11. IT-Project-Management - Monitoring-and-Controlling.pdf`, hlm. 29–30).
> Disusun: Kamis, 3 Desember 2026.
> Butir yang belum disetujui diberi tanda **[USULAN]**. Istilah asing dijelaskan di **Glosarium** (Bagian 7).

---

## 1. Keputusan yang sudah disepakati (3 Des 2026)

| Hal | Keputusan |
|---|---|
| Topik | **IoT Monitoring**, memakai proyek **SPDC** (Sistem Peringatan Dini Cuaca Publik) dari Tugas 2 |
| Kecocokan dengan topik | Fitur diagnosa jarak jauh (WBS 1.6.4) dan pemantauan *heartbeat* (1.5.6) diperjelas: firmware mengirim data diagnostik (uptime, riwayat reset, heap, RSSI, putus Wi-Fi/MQTT, pesan terkirim/gagal), server menyimpannya sebagai deret waktu, dasbor admin menampilkan tren dan peringatan. Lingkup Tugas 2 **tidak diubah**, hanya diperjelas. Data diagnostik menjadi **sumber KPI kualitas produk** di dashboard proyek |
| Data sensor (keputusan 3 Des 2026: **opsi A**) | "Analitik data sensor" dipenuhi oleh **sensor kondisi perangkat** yang sudah ada di lingkup 1.6.4 ("melaporkan kondisi daya, koneksi, dan keluaran"): tegangan baterai dan catu daya (kondisi daya) serta pemeriksaan apakah sirene dan lampu benar-benar menyala, misalnya lewat sensor arus (kondisi keluaran). Laporan menulis terus terang bahwa data sensornya adalah **kondisi perangkat, bukan kondisi lingkungan**. Opsi B (menambah sensor lingkungan) ditolak karena SPDC hanya meneruskan peringatan resmi BMKG dan tidak membuat prakiraan sendiri, serta menambah pekerjaan tanpa menambah nilai pada elemen yang dinilai. Opsi C (bertanya ke dosen) tetap dianjurkan bila sempat |
| Alat | **Excel** (.xlsx) dulu. Bila hasilnya kurang, pindah ke alat lain (lihat Bagian 4, Tahap 2) |
| Kelompok | EKA PUTRA KURNIA (25.55.2927), ERLISNAWATI (25.55.2882), SRI REJEKI (25.55.2906) |
| Tenggat | **Rabu, 9 Desember 2026, 02.00 UTC (09.00 WIB)** |
| Yang dikumpulkan | Dashboard Excel, laporan (DOCX dan PDF), slide |

**Catatan penting:** dashboard yang dinilai adalah **dashboard proyek** (progres, KPI, EVM, risiko, jadwal, anggaran untuk tim dan sponsor), **bukan** dasbor produk SPDC untuk admin perangkat. Grafik diagnostik per perangkat tidak menjadi isi utama.

---

## 2. Syarat minimum dari soal

| No | Elemen | Syarat |
|---|---|---|
| 1 | Progress Proyek | Persentase penyelesaian; gauge, progress bar, atau burndown chart |
| 2 | KPI | Minimal 3 KPI dengan target, nilai aktual, dan status hijau/kuning/merah |
| 3 | EVM | PV, EV, AC, SV, CV, SPI, CPI, disertai interpretasi |
| 4 | Risk Status | Risiko aktif dengan level High/Medium/Low, status mitigasi, risk heatmap |
| 5 | Schedule Status | Milestone dengan status on-track/delayed |
| 6 | Budget Status | Anggaran rencana vs aktual dan proyeksi biaya akhir (EAC) |

Setiap elemen harus memakai **data yang realistis** dan **visualisasi yang jelas**. Tugas terbaik dipresentasikan pada pertemuan berikutnya.

**Catatan dari materi:**
- Slide tidak memuat rumus EAC. Rumusnya ada di PMBOK 4 Bagian 7.3.2.2 (buku hlm. 184–185 = PDF hlm. 215–216; dikoreksi 3 Des 2026, sebelumnya tertulis hlm. 183–184): `EAC = AC + (BAC − EV)`, `EAC = BAC / CPI`, `EAC = AC + (BAC − EV) / (CPI × SPI)`. TCPI ada di Bagian 7.3.2.3 (hlm. 185): `TCPI = (BAC − EV) / (BAC − AC)`.
- Slide 18 ("Contoh Perhitungan EVM") menyebut PV sebagai "perkiraan biaya project dari awal hingga selesai". Itu definisi **BAC**. Slide 12 dan PMBOK mendefinisikan PV dengan benar. Tugas ini mengikuti slide 12 dan menampilkan BAC terpisah.
- Pola penutup dashboard mengikuti slide 28 (simulasi Smart Campus): angka, lalu analisis, lalu tindakan PM.

---

## 3. Gambaran isi dashboard

Dashboard memotret proyek SPDC pada satu **tanggal status**.

**[USULAN] Tanggal status:** Jumat, 9 April 2027, akhir minggu ke-14 dari 19 (hari kerja ke-70). Semula diusulkan minggu ke-13, lalu digeser karena dalam skenario fitur diagnosa (1.6.4) baru selesai hari ke-64, sehingga di minggu ke-13 data sensor daya dan keluaran baru berumur 1 hari (lihat `draf/data_monitoring.md` Bagian 1).

**[USULAN] Skenario:** risiko R-01 (komponen terlambat) benar-benar terjadi, sehingga jalur kritis perangkat keras mundur (SPI < 1). Ongkos kirim kilat dan lembur membuat CPI sedikit < 1. Proyek terlambat dan sedikit boros, tetapi masih dapat dipulihkan.

| No | Elemen | Visual di Excel | Isi |
|---|---|---|---|
| 1 | Progress | Gauge dan progress bar per fase | % selesai = EV/BAC; % rencana vs % aktual |
| 2 | KPI | Kartu KPI hijau/kuning/merah | 5–6 KPI: SPI, CPI, ketepatan milestone, jumlah risiko tinggi terbuka, serta 2 KPI diagnostik perangkat uji (keberhasilan kirim MQTT, frekuensi putus per hari) |
| 3 | EVM | Tabel dan kurva S mingguan | PV, EV, AC, SV, CV, SPI, CPI, beserta interpretasi singkat |
| 4 | Risiko | Daftar risiko dan heatmap 5×5 | R-01 s.d. R-10: level H/M/L, status mitigasi, tren naik/turun |
| 5 | Jadwal | Tabel milestone | M1–M6: tanggal baseline vs perkiraan; status Selesai / On-track / Delayed |
| 6 | Anggaran | Grafik batang rencana vs aktual per fase | BAC, AC, ETC, 3 varian EAC, VAC, TCPI |
| + | Issues | Daftar | Masalah terbuka, misalnya MQTT putus setiap ±24 jam dan reset *watchdog* |
| + | Analisis PM | Kotak teks | Kesimpulan dan tindakan korektif |

**[USULAN] Contoh KPI diagnostik** (dari contoh data firmware, akan diskalakan ke lama uji yang sesuai tanggal status):

| KPI (perangkat uji) | Dihitung dari | Contoh nilai | Target |
|---|---|---|---|
| Keberhasilan kirim pesan MQTT | dikirim / (dikirim + gagal) | 63233 / 63233 = 100% | ≥ 99,5% |
| Frekuensi putus MQTT | putus ÷ hari uptime | 37 ÷ 33,5 ≈ 1,1 kali/hari | ≤ 0,5 kali/hari |
| Kekuatan sinyal Wi-Fi | RSSI | −67 dBm | ≥ −70 dBm |
| Reset tidak terduga | jumlah reset *watchdog* | 1 dari 8 riwayat terakhir | 0 |
| Kondisi daya | % perangkat uji dengan tegangan baterai di atas ambang | (ditentukan di Tahap 1) | 100% |
| Uji keluaran | % perintah uji yang terdeteksi benar-benar menyalakan sirene/lampu (sensor arus) | (ditentukan di Tahap 1) | ≥ 99% |

---

## 4. Tahapan

Setiap tahap baru dimulai setelah tahap sebelumnya disetujui.

### Tahap 1: Panduan dan data induk (target Kamis, 3 Des)

**Berkas:** `tugas3/PANDUAN_Tugas3.md`, `tugas3/draf/data_monitoring.md`

1. **Panduan:** penjelasan soal, 6 elemen wajib, rumus EVM dan EAC beserta rujukannya (slide 11; PMBOK 4 §7.3.2, buku hlm. 181–184), catatan tentang slide 18, daftar periksa, glosarium.
2. **Data induk** (semua butir [USULAN]):
   - tanggal status dan kalender minggu proyek (mulai Senin, 4 Jan 2027, sesuai Tugas 2);
   - anggaran (BAC) per fase dan per *work package*, dengan dasar tarif orang-hari dan harga komponen;
   - PV mingguan dari jadwal Tugas 2; EV dan AC mingguan sampai tanggal status, mengikuti skenario;
   - status M1–M6, R-01 s.d. R-10, dan issues;
   - KPI beserta target dan ambang warna; data diagnostik perangkat uji.

**Keputusan pengguna:** tanggal status, besar anggaran, skenario, ambang KPI.

### Tahap 2: Dashboard Excel (target Sabtu, 5 Des)

**Berkas:** `tugas3/draf/buat_dashboard.py` → `tugas3/hasil/Tugas3_Dashboard_SPDC.xlsx`

1. Lembar data: WBS dan anggaran, EVM mingguan, risiko, milestone, KPI, issues. Semua perhitungan memakai **rumus Excel aktif**.
2. Lembar **Dashboard**: seluruh elemen dalam satu layar, pewarnaan otomatis dari rumus.
3. Pemeriksaan: rumus dihitung ulang di LibreOffice dan dicocokkan dengan hitungan manual; dashboard diekspor ke PNG untuk diperiksa tampilannya dan dipakai di laporan dan slide.

**Keputusan pengguna:** tata letak dan tampilan. Anggota kelompok mencoba membuka berkas di Excel.

**Titik keputusan alat (paling lambat Sabtu, 5 Des).** Excel dianggap **kurang** bila salah satu terjadi:
- keenam elemen tidak muat atau tidak terbaca jelas dalam satu tampilan dashboard;
- gauge atau heatmap tampil jelek (Excel tidak punya gauge bawaan; gauge dibuat dari trik grafik donat);
- berkas tampil berbeda atau rusak saat dibuka di Excel milik anggota kelompok (berkas dibuat di Linux, jadi **wajib dicoba** oleh Erlisnawati atau Sri Rejeki).

Agar pindah alat murah, semua angka tetap bersumber dari `draf/data_monitoring.md`; yang dibuat ulang hanya tampilannya.

| Cadangan (urutan rekomendasi) | Kelebihan | Kekurangan |
|---|---|---|
| Google Sheets + Looker Studio | Gratis, dibuka lewat peramban, bisa dibagikan lewat tautan | Perlu akun Google; grafik diatur manual di peramban |
| Dashboard HTML | Tampilan paling bebas dan rapi | Tidak disebut di soal (masuk "tools lain"); rumus tidak terlihat seperti di Excel |
| Power BI | Disebut di soal; contohnya ada di slide 27 | Power BI Desktop hanya berjalan di Windows, jadi dikerjakan anggota yang memakai Windows |

### Tahap 3: Laporan dan slide (target Senin, 7 Des)

**Berkas:** `tugas3/draf/laporan_tugas3.md` → `tugas3/hasil/Tugas3_Dashboard_SPDC_Laporan.docx` dan `.pdf`; slide → `tugas3/hasil/Tugas3_Dashboard_SPDC_Slide.pdf`. Skrip `buat_laporan.py` dan `buat_slide.py` dari Tugas 2 disalin lalu disesuaikan.

**[USULAN] Kerangka laporan:**
1. Pendahuluan: tugas, topik, sumber baseline (Tugas 2)
2. Gambaran proyek SPDC dan kondisi pada tanggal status
3. Rancangan dashboard: alat, struktur lembar, sumber data, aturan warna
4. Pembahasan keenam elemen dan issues
5. Analisis dan tindakan korektif, dikaitkan dengan proses PMBOK: *Control Schedule*, *Control Costs*, *Monitor and Control Risks*, *Perform Integrated Change Control*
6. Penutup
7. Glosarium dan lampiran (tabel data dan rumus)

**[USULAN] Slide** (±10 halaman): judul, proyek dan tanggal status, tampilan dashboard utuh, satu slide per elemen (digabung bila perlu), analisis, tindakan korektif, penutup.

**Keputusan pengguna:** isi laporan dan slide.

### Tahap 4: Pemeriksaan akhir (target Selasa, 8 Des)

- Anggota kelompok membaca dan memberi koreksi; perbaikan dikerjakan.
- Pemeriksaan silang: angka di Excel, laporan, dan slide harus sama.
- *Commit* git hanya bila diminta.
- Berkas dikumpulkan sebelum **Rabu, 9 Des 2026, 09.00 WIB**.

---

## 5. Hal yang masih terbuka dan keputusan Tahap 3

| No | Hal | Status |
|---|---|---|
| 1 | Tanggal status (minggu ke-14, 9 Apr 2027) | Disetujui 3 Des 2026 |
| 2 | Skenario (R-01 terjadi; SPI 0,945, CPI 0,941) beserta angka simulasi lain di `draf/data_monitoring.md` | Disetujui 3 Des 2026 |
| 3 | Laporan menyebut baseline diambil dari Tugas 2 dan mencantumkan keempat penyusunnya (termasuk Cucu Tri Eka Yuliana, yang tidak ikut di Tugas 3) | Dipakai di laporan (3 Des 2026) |
| 4 | Pernyataan penggunaan AI seperti Bab 1.4 UTS | Ya, disertakan (3 Des 2026) |
| 5 | Tabel pembagian kerja anggota | Tidak disertakan (3 Des 2026) |
| 6 | Tanyakan ke dosen apakah SPDC (peringatan dini IoT dengan pemantauan kondisi perangkat) termasuk topik IoT Monitoring | Opsional, bila sempat sebelum 9 Des |
| 7 | Excel cukup atau pindah alat | Diputuskan paling lambat Sabtu, 5 Des (Bagian 4, Tahap 2) |
| 8 | Penyederhanaan dashboard, tautan ke tab rincian, kotak "Cara membaca" | Tidak dikerjakan; dashboard tetap seperti hasil Tahap 2 (3 Des 2026) |
| 9 | Analisis, enam tindakan korektif, dan EAC (2) sebagai EAC utama | Disetujui 3 Des 2026 (diserahkan kepada penyusun draf; koreksi tetap bisa dikerjakan) |
| 10 | Slide | Dibagi per anggota: Eka slide 1–3 dan 10–11, Erlisnawati 4–6, Sri Rejeki 7–9 (3 Des 2026) |

---

## 6. Aturan selama pengerjaan

- Setiap tahap dimulai setelah pengguna menjawab "ya".
- Usulan diberi tanda [USULAN] sampai disetujui.
- Istilah asing dijelaskan saat pertama muncul dan dikumpulkan di glosarium.
- Detail mengikuti yang dinilai soal; rincian teknis SPDC tidak dikembangkan melebihi kebutuhan dashboard.

---

## 7. Glosarium

| Istilah | Arti |
|---|---|
| AC (*Actual Cost*) | Biaya yang benar-benar sudah dikeluarkan sampai tanggal status |
| ADC (*Analog-to-Digital Converter*) | Bagian mikrokontroler yang mengubah sinyal analog (misalnya tegangan baterai) menjadi angka digital |
| BAC (*Budget at Completion*) | Total anggaran proyek menurut baseline |
| Baseline | Rencana resmi yang disetujui (lingkup, jadwal, biaya) sebagai pembanding |
| CPI (*Cost Performance Index*) | EV / AC; < 1 berarti boros |
| CV (*Cost Variance*) | EV − AC; negatif berarti melebihi anggaran |
| Dashboard | Tampilan visual terpusat yang merangkum kondisi proyek |
| EAC (*Estimate at Completion*) | Perkiraan total biaya saat proyek selesai |
| ETC (*Estimate to Complete*) | Perkiraan biaya untuk menyelesaikan sisa pekerjaan |
| EV (*Earned Value*) | Nilai anggaran dari pekerjaan yang benar-benar sudah selesai |
| EVM (*Earned Value Management*) | Metode mengukur kinerja jadwal dan biaya dalam satuan uang |
| Heap | Memori kerja yang tersedia di mikrokontroler |
| *Heartbeat* | Sinyal berkala dari perangkat yang menandakan perangkat masih hidup |
| Heatmap risiko | Matriks kemungkinan × dampak berwarna untuk memprioritaskan risiko |
| Issue | Masalah yang sudah terjadi dan perlu ditangani (berbeda dari risiko, yang belum terjadi) |
| KPI (*Key Performance Indicator*) | Ukuran kuantitatif kinerja proyek dengan target tertentu |
| Kurva S | Grafik kumulatif PV, EV, dan AC terhadap waktu |
| Milestone | Titik pencapaian penting berdurasi nol |
| MQTT | Protokol kirim pesan ringan untuk perangkat IoT |
| PV (*Planned Value*) | Nilai anggaran pekerjaan yang seharusnya sudah selesai pada tanggal status |
| RSSI | Ukuran kekuatan sinyal Wi-Fi yang diterima perangkat (dBm; makin mendekati 0 makin kuat) |
| Sensor arus | Sensor yang mengukur arus listrik; dipakai untuk memastikan sirene atau lampu benar-benar menyala |
| SPI (*Schedule Performance Index*) | EV / PV; < 1 berarti terlambat |
| SV (*Schedule Variance*) | EV − PV; negatif berarti terlambat |
| Tanggal status | Titik waktu saat semua angka pemantauan diukur |
| TCPI (*To-Complete Performance Index*) | Efisiensi biaya yang harus dicapai pada sisa pekerjaan agar target biaya terpenuhi |
| VAC (*Variance at Completion*) | BAC − EAC; negatif berarti diperkirakan melebihi anggaran |
| *Watchdog* | Pengaman di mikrokontroler yang me-reset perangkat bila program macet |
