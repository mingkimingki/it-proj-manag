# Panduan Tugas 3 (Kelompok): Dashboard Monitoring Proyek

> Berkas kerja: panduan untuk memahami dan mengerjakan Tugas 3.
> Sumber soal: `Tugas IT-Project-Management - Monitoring-and-Controlling.pdf` (folder ini), sama dengan slide dosen Pertemuan 11 (`materi/Slide Dosen (Melwin Syafrizal)-20261025/11. IT-Project-Management - Monitoring-and-Controlling.pdf`, hlm. 29–30).
> Rencana dan keputusan: [RENCANA_Tugas3.md](RENCANA_Tugas3.md). Angka proyek: [draf/data_monitoring.md](draf/data_monitoring.md).
> Aturan penulisan: setiap istilah asing dijelaskan singkat saat pertama muncul, lalu dikumpulkan di **Glosarium** (Bagian 9).

---

## Daftar isi

1. [Tugas ini sebenarnya apa?](#1-tugas-ini-sebenarnya-apa)
2. [Yang dikumpulkan](#2-yang-dikumpulkan)
3. [Enam elemen wajib dan cara memenuhinya](#3-enam-elemen-wajib-dan-cara-memenuhinya)
4. [EVM: rumus, arti, dan rujukan](#4-evm-rumus-arti-dan-rujukan)
5. [KPI dan warna status](#5-kpi-dan-warna-status)
6. [Risiko, jadwal, dan anggaran](#6-risiko-jadwal-dan-anggaran)
7. [Dari angka ke tindakan: proses PMBOK yang dipakai](#7-dari-angka-ke-tindakan-proses-pmbok-yang-dipakai)
8. [Daftar periksa sebelum mengumpulkan](#8-daftar-periksa-sebelum-mengumpulkan)
9. [Glosarium](#9-glosarium)
10. [Rujukan](#10-rujukan)

---

## 1. Tugas ini sebenarnya apa?

Di Tugas 2 kelompok menyusun **rencana** proyek SPDC: WBS (daftar pekerjaan bertingkat), jadwal, dan Risk Register (daftar risiko). Tugas 3 melanjutkan cerita itu ke tahap berikutnya: proyek sudah berjalan, dan manajer proyek perlu **memantau** apakah pelaksanaannya masih sesuai rencana.

Alat pemantauannya adalah **dashboard**, yaitu satu tampilan visual yang merangkum kondisi proyek sehingga tim dan sponsor (pihak yang membiayai proyek) bisa melihatnya sekilas (slide 11 hlm. 24). Dalam PMBOK (*Project Management Body of Knowledge*, standar manajemen proyek dari PMI), kegiatan ini termasuk kelompok proses ***Monitoring and Controlling***: mengukur kinerja, membandingkannya dengan rencana, mengendalikan perubahan, dan mengambil tindakan korektif (slide 11 hlm. 4).

Dua hal penting:

1. **Yang dibuat adalah dashboard proyek, bukan dasbor produk.** Isinya kemajuan, biaya, jadwal, risiko, dan KPI proyek untuk tim dan sponsor. Dasbor admin SPDC untuk memantau perangkat adalah *hasil* proyek dan tidak dinilai di sini. Data diagnostik perangkat hanya masuk sebagai **KPI kualitas produk**.
2. **Proyeknya tidak dijalankan sungguhan.** Angka pada dashboard adalah **simulasi** kondisi proyek pada satu **tanggal status** (titik waktu pengukuran). Soal meminta "data yang realistis", jadi angka harus masuk akal dan konsisten dengan baseline Tugas 2.

Topik yang dipilih adalah **IoT Monitoring**. SPDC memenuhinya karena proyek ini membangun pemantauan perangkat IoT dengan *heartbeat*, peringatan ke admin, serta analitik data sensor kondisi perangkat (tegangan daya dan sensor arus keluaran; WBS 1.5.6 dan 1.6.4).

---

## 2. Yang dikumpulkan

| No | Berkas | Keterangan |
|---|---|---|
| 1 | Dashboard Excel (`hasil/Tugas3_Dashboard_SPDC.xlsx`) | Lembar Dashboard dan lembar data dengan rumus aktif |
| 2 | Laporan (DOCX dan PDF) | Penjelasan rancangan dashboard, pembahasan keenam elemen, analisis, dan tindakan korektif |
| 3 | Slide (PDF) | ±10 halaman, untuk berjaga-jaga bila terpilih presentasi |

- **Kelompok:** Eka Putra Kurnia (25.55.2927), Erlisnawati (25.55.2882), Sri Rejeki (25.55.2906).
- **Tenggat:** Rabu, 9 Desember 2026, 09.00 WIB (02.00 UTC).
- Soal tidak memuat rubrik penilaian. Pegangan yang dipakai adalah syarat minimum di Bagian 3 dan *learning outcome* slide 11 hlm. 2: memahami proses, mengukur kinerja dengan KPI, menerapkan EVM, dan membangun dashboard.

---

## 3. Enam elemen wajib dan cara memenuhinya

| No | Elemen (soal) | Syarat minimum | Visual di Excel | Sumber angka (`data_monitoring.md`) |
|---|---|---|---|---|
| 1 | Progress Proyek | % penyelesaian; gauge, progress bar, atau burndown | Gauge % selesai (EV/BAC) dibanding % rencana (PV/BAC); progress bar per fase | Bagian 5 dan 7 |
| 2 | KPI | ≥ 3 KPI, target dan aktual, warna hijau/kuning/merah | Kartu KPI berwarna | Bagian 11 |
| 3 | EVM | PV, EV, AC, SV, CV, SPI, CPI, beserta interpretasi | Tabel EVM dan kurva S | Bagian 4, 5, dan 6 |
| 4 | Risk Status | Risiko aktif, level H/M/L, status mitigasi, heatmap | Tabel risiko dan heatmap 5×5 | Bagian 9 |
| 5 | Schedule Status | Milestone dengan status on-track/delayed | Tabel milestone berwarna | Bagian 8 |
| 6 | Budget Status | Rencana vs aktual, EAC | Grafik batang per fase dan kotak EAC | Bagian 3, 5, dan 7 |
| + | Issues | Tidak wajib; ada di komponen dashboard slide 11 hlm. 25 | Daftar | Bagian 10 |
| + | Analisis PM | Tidak wajib; pola slide 11 hlm. 28 (angka → analisis → tindakan) | Kotak teks | Bagian 13 |

---

## 4. EVM: rumus, arti, dan rujukan

**EVM** (*Earned Value Management*) mengukur kinerja jadwal dan biaya dalam satu satuan, yaitu uang. Caranya: setiap pekerjaan diberi nilai anggaran, lalu dibandingkan apa yang **direncanakan**, apa yang **sudah dihasilkan**, dan berapa yang **sudah dibelanjakan** (slide 11 hlm. 11–12; PMBOK 4 §7.3.2.1, hlm. 181–183).

### 4.1 Tiga nilai dasar dan BAC

| Singkatan | Nama | Arti | Contoh SPDC |
|---|---|---|---|
| **BAC** | *Budget at Completion* | Total anggaran seluruh proyek | Rp 260,95 juta |
| **PV** | *Planned Value* | Anggaran pekerjaan yang **seharusnya** sudah selesai pada tanggal status | Rp 207,4 juta |
| **EV** | *Earned Value* | Anggaran pekerjaan yang **benar-benar** sudah selesai | Rp 196,0 juta |
| **AC** | *Actual Cost* | Biaya yang **benar-benar** sudah dikeluarkan | Rp 208,3 juta |

**Catatan tentang slide 18.** Contoh perhitungan EVM di slide 11 hlm. 18 menulis PV sebagai "perkiraan biaya project dari awal hingga selesai". Itu definisi **BAC**, bukan PV. Slide 11 hlm. 12 dan PMBOK 4 (hlm. 181) mendefinisikan PV dengan benar sebagai nilai yang dijadwalkan **sampai tanggal status**. Tugas ini mengikuti hlm. 12 dan menampilkan BAC terpisah.

### 4.2 Selisih dan indeks

| Ukuran | Rumus | Arti tanda | Rujukan |
|---|---|---|---|
| SV (*Schedule Variance*) | EV − PV | Negatif = terlambat | Slide hlm. 14; PMBOK 4 hlm. 182 |
| CV (*Cost Variance*) | EV − AC | Negatif = melebihi anggaran | Slide hlm. 15; PMBOK 4 hlm. 182 |
| SPI (*Schedule Performance Index*) | EV / PV | < 1 = terlambat | Slide hlm. 16; PMBOK 4 hlm. 182–183 |
| CPI (*Cost Performance Index*) | EV / AC | < 1 = boros | Slide hlm. 17; PMBOK 4 hlm. 183 |

Slide hlm. 17 mencatat bahwa CPI adalah indikator paling stabil: nilai CPI di awal cenderung bertahan sampai akhir proyek. Inilah alasan EAC berbasis CPI dipakai sebagai perkiraan utama.

### 4.3 Peramalan biaya akhir (tidak ada di slide)

Soal meminta **EAC** (*Estimate at Completion*, perkiraan total biaya saat proyek selesai), tetapi slide 11 tidak memuat rumusnya. Rumus diambil dari **PMBOK 4 §7.3.2.2, hlm. 184–185** (PDF hlm. 215–216):

| Ukuran | Rumus | Dipakai bila | SPDC |
|---|---|---|---|
| EAC (1) | AC + (BAC − EV) | Penyimpangan dianggap sekali terjadi; sisa pekerjaan sesuai anggaran | Rp 273,25 juta |
| EAC (2) | BAC / CPI | Efisiensi biaya sekarang diperkirakan berlanjut | Rp 277,33 juta |
| EAC (3) | AC + (BAC − EV) / (CPI × SPI) | Jadwal yang ketat ikut memengaruhi biaya sisa pekerjaan | Rp 281,34 juta |
| ETC (*Estimate to Complete*) | EAC − AC | Biaya untuk menyelesaikan sisa pekerjaan | Rp 69,03 juta |
| VAC (*Variance at Completion*) | BAC − EAC | Negatif = diperkirakan melebihi anggaran | −Rp 16,38 juta |
| TCPI (*To-Complete Performance Index*) | (BAC − EV) / (BAC − AC) | Efisiensi yang dibutuhkan pada sisa pekerjaan agar tetap dalam BAC (§7.3.2.3, hlm. 185) | 1,234 |

PMBOK menyebut ketiga EAC sama-sama sah. Pilihannya bergantung pada penyebab penyimpangan, dan pilihan itu harus **dijelaskan** di laporan (lihat `data_monitoring.md` Bagian 5).

**Catatan:** `RENCANA_Tugas3.md` menyebut hlm. 183–184 (PDF 214–215). Setelah diperiksa ulang, rumus EAC ada di **hlm. 184–185 (PDF 215–216)** dan TCPI di **hlm. 185**.

### 4.4 Cara menghitung EV di proyek ini

- EV *work package* = BAC *work package* × % selesai.
- % selesai diukur dari **hasil fisik** bila ada, misalnya 2 dari 6 unit dirakit atau 8 dari 28 skenario uji lulus. PMBOK 4 hlm. 181 meminta kriteria pengukuran kemajuan ditetapkan untuk setiap komponen WBS.
- Pekerjaan pendukung yang berjalan sepanjang proyek (1.1.2 rapat dan 1.1.3 pengendalian) dihitung sebagai *level of effort*: % selesai sebanding dengan waktu berjalan.

---

## 5. KPI dan warna status

**KPI** (*Key Performance Indicator*) adalah ukuran kuantitatif untuk menilai apakah proyek mencapai sasarannya (slide 11 hlm. 6). KPI yang baik bersifat **SMART**: *Specific*, *Measurable*, *Achievable*, *Relevant*, *Time-bound*.

- **Leading indicator** bersifat prediktif dan memberi tanda dini, misalnya tren risiko atau jumlah bug terbuka.
- **Lagging indicator** bersifat retrospektif dan mengukur hasil yang sudah terjadi, misalnya SPI, CPI, atau milestone yang terlewat.

Sumbernya slide 11 hlm. 9 dan PMBOK 7 §2.7.1.1 (Guide hlm. 95). Dashboard memuat keduanya, dan setiap KPI diberi label jenisnya.

**Warna status** mengikuti pola *stoplight* atau **RAG** (*red-amber-green*): hijau sesuai target, kuning perlu diwaspadai, merah perlu tindakan. PMBOK 7 §2.7.3.1 (Guide hlm. 106) menambahkan bahwa ukuran yang keluar dari ambang sebaiknya **diberi penjelasan teks**. Karena itu setiap KPI kuning atau merah di dashboard diberi catatan singkat.

Dashboard memuat 9 KPI dalam dua kelompok (rinciannya di `data_monitoring.md` Bagian 11):
- **KPI proyek:** SPI, CPI, milestone tepat waktu, risiko High aktif, bug kritis terbuka.
- **KPI produk** (dari data diagnostik perangkat uji): keberhasilan kirim MQTT, frekuensi putus MQTT, kondisi daya (sensor tegangan), keberhasilan uji keluaran (sensor arus).

Contoh KPI proyek TI di slide 11 hlm. 7 dan studi kasus Smart Campus di hlm. 10 (*Device Uptime %*, anomali per minggu) menjadi rujukan bentuk KPI ini.

---

## 6. Risiko, jadwal, dan anggaran

### 6.1 Risk Status

- *Risk monitoring* adalah pengawasan risiko yang berkelanjutan, bukan sekali di awal: tinjau risiko berkala, perbarui Risk Register (risiko baru, status berubah, risiko ditutup), dan nilai apakah mitigasi efektif (slide 11 hlm. 19–20; PMBOK 4 §11.6 *Monitor and Control Risks*, hlm. 308).
- **Heatmap** adalah matriks kemungkinan × dampak berwarna untuk memprioritaskan risiko (slide 11 hlm. 21). Slide memakai matriks 3×3. Tugas 2 memakai skala 1–5, sehingga dashboard memakai heatmap **5×5**, lalu levelnya dipetakan ke tiga level soal: **High** = skor 13–25, **Medium** = 6–12, **Low** = 1–5.
- Setiap risiko ditampilkan dengan skor awal (Tugas 2) dan skor kini, status (Aktif/Ditutup/Terjadi), status mitigasi, dan tren (naik/turun/tetap).

### 6.2 Schedule Status

- Milestone M1–M6 dari Tugas 2: tanggal rencana dibandingkan tanggal aktual atau perkiraan.
- Status: Selesai tepat waktu, On-track, Delayed, atau Kritis (melewati cadangan waktu 5 hari).
- Rujukan: PMBOK 4 §6.6 *Control Schedule* (hlm. 160).

### 6.3 Budget Status

- Anggaran rencana (PV, BAC) dibandingkan biaya aktual (AC) per fase, ditambah EAC.
- **Baseline biaya** (*cost performance baseline*) adalah anggaran resmi yang disebar menurut waktu dan menjadi pembanding (PMBOK 4 §7.2.3.1, hlm. 178).
- **Cadangan kontinjensi** (*contingency reserve*) adalah dana cadangan untuk risiko yang sudah diketahui (PMBOK 4 §7.1.2.6, hlm. 173). Di SPDC cadangan ini 5% dari BAC dan dipegang manajer proyek.
- Rujukan proses: PMBOK 4 §7.3 *Control Costs* (hlm. 179).

---

## 7. Dari angka ke tindakan: proses PMBOK yang dipakai

Dashboard yang baik tidak berhenti di angka. Slide 11 hlm. 28 mencontohkan polanya: angka → analisis → tindakan PM (rapat status, *crashing*/*fast tracking*, laporan ke sponsor).

| Temuan di dashboard | Proses PMBOK 4 | Contoh tindakan |
|---|---|---|
| SPI < 1, milestone Delayed | *Control Schedule* (§6.6, hlm. 160) | Kompresi jadwal (§6.5.2.7, hlm. 156–157): ***crashing*** (menambah sumber daya dengan tambahan biaya) atau ***fast tracking*** (mengerjakan paralel aktivitas yang semula berurutan) |
| CPI < 1, EAC > BAC | *Control Costs* (§7.3, hlm. 179) | Pakai cadangan kontinjensi, perketat pengeluaran, ramalkan ulang EAC |
| Risiko naik ke High, pemicu tercapai | *Monitor and Control Risks* (§11.6, hlm. 308) | Jalankan respons risiko, perbarui Risk Register |
| Baseline perlu diubah | *Perform Integrated Change Control* (§4.5, hlm. 93) | Ajukan permintaan perubahan (*change request*) ke sponsor |

---

## 8. Daftar periksa sebelum mengumpulkan

**Isi dashboard**
- [ ] Keenam elemen wajib ada dan terbaca dalam satu tampilan
- [ ] Minimal 3 KPI, masing-masing dengan target, aktual, dan warna; KPI kuning/merah diberi penjelasan
- [ ] EVM lengkap (PV, EV, AC, SV, CV, SPI, CPI) beserta interpretasinya
- [ ] Risiko dengan level H/M/L, status mitigasi, dan heatmap
- [ ] Milestone dengan status on-track/delayed
- [ ] Anggaran rencana vs aktual dan EAC
- [ ] Tanggal status tertulis jelas

**Konsistensi**
- [ ] Angka di Excel, laporan, dan slide sama persis dengan `data_monitoring.md`
- [ ] Kode WBS, milestone, dan risiko sama dengan Tugas 2
- [ ] Rumus Excel aktif, tidak diketik manual
- [ ] Berkas dicoba dibuka di Excel (bukan hanya LibreOffice) oleh anggota kelompok

**Laporan dan slide**
- [ ] Sumber baseline (Tugas 2 dan penyusunnya) disebut
- [ ] Istilah asing dijelaskan saat pertama muncul dan ada di glosarium
- [ ] Rujukan slide dan PMBOK disertai nomor bagian dan halaman
- [ ] Nama dan NIM ketiga anggota, nama dosen pengampu

---

## 9. Glosarium

| Istilah | Arti |
|---|---|
| AC (*Actual Cost*) | Biaya yang benar-benar sudah dikeluarkan sampai tanggal status |
| ADC (*Analog-to-Digital Converter*) | Bagian mikrokontroler yang mengubah sinyal analog (misalnya tegangan aki) menjadi angka digital |
| BAC (*Budget at Completion*) | Total anggaran proyek menurut baseline |
| Baseline | Rencana resmi yang disetujui (lingkup, jadwal, biaya) sebagai pembanding |
| *Bottom-up estimating* | Memperkirakan biaya per pekerjaan kecil, lalu menjumlahkannya ke atas |
| Cadangan kontinjensi (*contingency reserve*) | Dana atau waktu cadangan untuk risiko yang sudah diketahui |
| *Change request* | Permintaan resmi untuk mengubah baseline |
| CPI (*Cost Performance Index*) | EV / AC; < 1 berarti boros |
| *Crashing* | Memperpendek jadwal dengan menambah sumber daya, dengan tambahan biaya |
| CV (*Cost Variance*) | EV − AC; negatif berarti melebihi anggaran |
| Dashboard | Tampilan visual terpusat yang merangkum kondisi proyek |
| EAC (*Estimate at Completion*) | Perkiraan total biaya saat proyek selesai |
| ETC (*Estimate to Complete*) | Perkiraan biaya untuk menyelesaikan sisa pekerjaan |
| EV (*Earned Value*) | Nilai anggaran dari pekerjaan yang benar-benar sudah selesai |
| EVM (*Earned Value Management*) | Metode mengukur kinerja jadwal dan biaya dalam satuan uang |
| *Fast tracking* | Memperpendek jadwal dengan mengerjakan paralel aktivitas yang semula berurutan |
| *Float* | Kelonggaran waktu sebuah aktivitas tanpa menunda proyek |
| Heap | Memori kerja yang tersedia di mikrokontroler |
| *Heartbeat* | Sinyal berkala dari perangkat yang menandakan perangkat masih hidup |
| Heatmap risiko | Matriks kemungkinan × dampak berwarna untuk memprioritaskan risiko |
| Issue | Masalah yang sudah terjadi dan perlu ditangani (risiko adalah yang belum terjadi) |
| Jalur kritis | Rangkaian aktivitas tanpa kelonggaran; keterlambatannya langsung menunda proyek |
| KPI (*Key Performance Indicator*) | Ukuran kuantitatif kinerja dengan target tertentu |
| Kurva S | Grafik kumulatif PV, EV, dan AC terhadap waktu |
| Lagging indicator | Indikator yang mengukur hasil yang sudah terjadi |
| Leading indicator | Indikator yang memberi tanda dini sebelum masalah terjadi |
| *Level of effort* | Pekerjaan pendukung yang nilainya bertambah seiring waktu, bukan karena hasil fisik |
| Milestone | Titik pencapaian penting berdurasi nol |
| MQTT | Protokol kirim pesan ringan untuk perangkat IoT |
| PV (*Planned Value*) | Nilai anggaran pekerjaan yang seharusnya sudah selesai pada tanggal status |
| RAG (*red-amber-green*) | Pewarnaan status merah-kuning-hijau |
| RSSI | Ukuran kekuatan sinyal Wi-Fi yang diterima perangkat (dBm; makin mendekati 0 makin kuat) |
| Sensor arus | Sensor yang mengukur arus listrik; dipakai untuk memastikan sirene atau lampu benar-benar menyala |
| SPI (*Schedule Performance Index*) | EV / PV; < 1 berarti terlambat |
| Sponsor | Pihak yang membiayai dan memiliki proyek (di SPDC: BPBD) |
| SV (*Schedule Variance*) | EV − PV; negatif berarti terlambat |
| Tanggal status | Titik waktu saat semua angka pemantauan diukur |
| TCPI (*To-Complete Performance Index*) | Efisiensi biaya yang harus dicapai pada sisa pekerjaan agar target biaya terpenuhi |
| Uji ketahanan (*burn-in*) | Menjalankan perangkat terus-menerus untuk menemukan kegagalan dini |
| VAC (*Variance at Completion*) | BAC − EAC; negatif berarti diperkirakan melebihi anggaran |
| *Watchdog* | Pengaman di mikrokontroler yang me-reset perangkat bila program macet |

---

## 10. Rujukan

- Syafrizal, M. (2026). *Monitoring and Controlling: KPI – EVM – Risk Monitoring – Dashboard* [Slide kuliah Pertemuan 11]. Program Studi S2 PJJ Informatika, Universitas Amikom Yogyakarta.
- Project Management Institute. (2008). *A Guide to the Project Management Body of Knowledge (PMBOK® Guide)* (4th ed.). PMI. Bagian 4.5 (hlm. 93), 6.5.2.7 (hlm. 156–157), 6.6 (hlm. 160), 7.1.2.6 (hlm. 173), 7.2.3.1 (hlm. 178), 7.3 (hlm. 179–187), 11.6 (hlm. 308). Nomor halaman PDF = halaman buku + 31.
- Project Management Institute. (2021). *A Guide to the Project Management Body of Knowledge (PMBOK® Guide)* (7th ed.). PMI. Bagian 2.7.1.1 (Guide hlm. 95) dan 2.7.3.1 (Guide hlm. 106). Nomor halaman PDF = halaman Guide + 95.
- Baseline proyek SPDC: laporan Tugas 2 kelompok (Eka Putra Kurnia, Erlisnawati, Sri Rejeki, Cucu Tri Eka Yuliana), `tugas2/draf/laporan_tugas2.md`.
