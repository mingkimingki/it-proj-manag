<!-- SAMPUL
judul: Dashboard Monitoring Proyek Sistem Peringatan Dini Cuaca Publik (SPDC) Berbasis IoT
subjudul: Topik IoT Monitoring: Progress, KPI, EVM, Risk Status, Schedule Status, dan Budget Status
jenis: Tugas Kelompok — IT Project Management
anggota: EKA PUTRA KURNIA|25.55.2927; ERLISNAWATI|25.55.2882; SRI REJEKI|25.55.2906
prodi: Program Studi S2 PJJ Informatika
kampus: Universitas Amikom Yogyakarta
dosen: Dosen Pengampu: Melwin Syafrizal, S.Kom., M.Eng., Ph.D.
waktu: Semester Ganjil 2026/2027 — Desember 2026
logo: ../../tugas1/sumber/logo_amikom.png
header: Dashboard Monitoring Proyek SPDC — Tugas Kelompok IT Project Management
-->

<!--
Draf laporan Tugas 3 (berkas sumber). Dokumen .docx dan .pdf dibuat dari berkas ini oleh buat_laporan.py.
Semua angka diambil dari data_monitoring.md dan sama dengan hasil rumus di hasil/Tugas3_Dashboard_SPDC.xlsx.
Gambar elemen_*.png dipotong dari gambar/dashboard.png oleh potong_gambar.py (Tahap 3 Langkah 2).
Penanda khusus untuk skrip: LANDSCAPE / PORTRAIT (ganti orientasi halaman),
"tabel: judul | lebar: persen,..." (judul dan lebar kolom tabel berikutnya).
-->

# 1. Pendahuluan

## 1.1 Latar belakang

Setelah sebuah proyek direncanakan, pekerjaan manajer proyek belum selesai. Selama proyek berjalan, kemajuan, biaya, jadwal, dan risiko harus terus dipantau supaya penyimpangan dari rencana diketahui sejak dini. Dalam PMBOK (*Project Management Body of Knowledge*, standar manajemen proyek dari *Project Management Institute*), kegiatan ini termasuk kelompok proses ***Monitoring and Controlling***: mengukur kinerja, membandingkannya dengan rencana, mengendalikan perubahan, dan mengambil tindakan korektif (Syafrizal, 2026, hlm. 4).

Alat utama untuk pemantauan ini adalah **dashboard**, yaitu antarmuka visual terpusat yang merangkum data kinerja proyek menjadi tampilan yang mudah dipahami seluruh pemangku kepentingan. Dashboard memberi gambaran kondisi terkini tanpa menunggu laporan berkala, mendeteksi penyimpangan sejak dini, dan menyajikan informasi ringkas untuk keputusan manajemen dan *sponsor* (pihak yang membiayai proyek) (Syafrizal, 2026, hlm. 24).

Tugas ini meminta kelompok membuat dashboard monitoring proyek yang memuat enam elemen minimum: *Progress* proyek, KPI, EVM, *Risk Status*, *Schedule Status*, dan *Budget Status*, dengan data yang realistis dan visualisasi yang jelas (Syafrizal, 2026, hlm. 29–30).

## 1.2 Topik dan proyek

Kelompok memilih topik **IoT Monitoring** dengan proyek **Sistem Peringatan Dini Cuaca Publik (SPDC) Berbasis IoT**, yaitu proyek yang rencananya sudah disusun kelompok di Tugas 2. SPDC membaca halaman peringatan dini BMKG setiap 5 menit dan, bila wilayah sasaran disebut, menyalakan panel LED, lampu rotari, dan sirene di wilayah itu. Proyek dibiayai BPBD (Badan Penanggulangan Bencana Daerah) dan memasang 6 perangkat di 3 wilayah percontohan DIY.

SPDC sesuai dengan topik IoT Monitoring karena proyek ini membangun **pemantauan perangkat IoT**:
- setiap perangkat mengirim ***heartbeat*** (sinyal berkala "masih hidup") ke server, dan admin menerima peringatan bila perangkat terputus (WBS 1.5.6 dan 1.6.3);
- fitur diagnosa jarak jauh (WBS 1.6.4) melaporkan kondisi daya, koneksi, dan keluaran perangkat. Datanya berasal dari **sensor kondisi perangkat**: sensor tegangan untuk aki dan catu daya, serta sensor arus untuk memastikan sirene dan lampu benar-benar menyala.

Perlu ditegaskan bahwa data sensor di sini adalah **kondisi perangkat, bukan kondisi lingkungan**. SPDC tidak mengukur cuaca dan tidak membuat prakiraan sendiri; sistem hanya meneruskan peringatan resmi BMKG. Lingkup Tugas 2 tidak diubah, hanya diperjelas isi data diagnosanya.

Dashboard yang dibuat adalah **dashboard proyek**, yaitu alat manajer proyek untuk memantau kemajuan, biaya, jadwal, dan risiko pembangunan SPDC. Dashboard ini berbeda dengan dasbor admin SPDC yang memantau perangkat di lapangan, yang merupakan *hasil* proyek. Data diagnosa perangkat masuk ke dashboard proyek sebagai **KPI mutu produk**, karena data itu menunjukkan apakah hasil proyek sudah layak diserahkan.

## 1.3 Sumber data dan sifat simulasi

Proyek SPDC tidak dijalankan sungguhan. Semua angka di dashboard adalah **simulasi** kondisi proyek pada satu **tanggal status** (titik waktu saat semua angka diukur), yaitu **Jumat, 9 April 2027**. Simulasi disusun agar realistis dan konsisten dengan ***baseline*** (rencana resmi yang disetujui sebagai pembanding) dari laporan Tugas 2 (Kurnia dkk., 2026):
- WBS (*Work Breakdown Structure*, pemecahan pekerjaan proyek secara bertingkat) dengan 8 fase dan 43 *work package* (elemen terbawah WBS yang bisa ditugaskan dan dipantau);
- jadwal 92 hari kerja (Senin, 4 Januari sampai Selasa, 11 Mei 2027) dengan milestone M1–M6;
- *Risk Register* dengan 10 risiko (R-01 sampai R-10).

Laporan Tugas 2 disusun oleh Eka Putra Kurnia, Erlisnawati, Sri Rejeki, dan Cucu Tri Eka Yuliana. Tugas 3 dikerjakan oleh tiga anggota pertama.

Tugas 2 belum merinci anggaran. Karena EVM membutuhkan anggaran per pekerjaan, Tugas 3 menambahkan **baseline biaya** yang disusun dari bawah ke atas per *work package* (Bagian 2.3).

## 1.4 Alat, berkas, dan penggunaan AI

Dashboard dibuat di **Microsoft Excel** (.xlsx). Soal membebaskan pilihan alat, misalnya Jira, Power BI, Trello, atau Excel. Excel dipilih karena tersedia di komputer semua anggota, rumusnya dapat diperiksa langsung oleh pembaca, dan berkasnya dapat dibuka dosen tanpa akun atau langganan tambahan.

<!-- tabel: Tabel 1.1 Berkas yang diserahkan | lebar: 40,60 -->
| Berkas | Isi |
|---|---|
| `Tugas3_Dashboard_SPDC.xlsx` | Dashboard satu halaman dan 11 lembar pendukung dengan rumus aktif |
| `Tugas3_Dashboard_SPDC_Laporan.docx` dan `.pdf` | Laporan ini |
| `Tugas3_Dashboard_SPDC_Slide.pdf` | Slide presentasi |

**Pernyataan penggunaan AI.** Penyusunan tugas ini dibantu AI (Claude, Anthropic) untuk menelusuri rujukan dalam materi kuliah dan PMBOK, menyusun data simulasi dari baseline Tugas 2, membuat skrip yang menghasilkan dashboard Excel beserta rumusnya, menyusun draf laporan, analisis, dan tindakan korektif, serta memeriksa kesamaan angka antara dashboard, laporan, dan slide. Pemilihan topik, proyek, dan alat, serta persetujuan atas data simulasi, analisis, dan tindakan korektif ditetapkan penyusun.

# 2. Kondisi Proyek pada Tanggal Status

## 2.1 Tanggal status

<!-- tabel: Tabel 2.1 Identitas proyek dan tanggal status | lebar: 30,70 -->
| Data | Isi |
|---|---|
| Proyek | Sistem Peringatan Dini Cuaca Publik (SPDC) Berbasis IoT (Audio-Visual) Terintegrasi Data BMKG |
| Sponsor | BPBD |
| Mulai | Senin, 4 Januari 2027 (hari kerja ke-1) |
| Selesai menurut baseline | Selasa, 11 Mei 2027 (hari kerja ke-92, M6) |
| **Tanggal status** | **Jumat, 9 April 2027 = akhir minggu ke-14 dari 19 = akhir hari kerja ke-70** |
| Cadangan waktu | 5 hari kerja, dipegang manajer proyek; batas paling lambat hari kerja ke-97 (Selasa, 18 Mei 2027) |

Minggu ke-14 dipilih karena dua alasan. Pertama, proyek sudah berjalan sekitar 76% waktunya, sehingga datanya cukup untuk melihat tren dan meramalkan biaya akhir, dan masih tersisa 22 hari kerja untuk tindakan korektif. Kedua, fitur diagnosa jarak jauh (1.6.4) baru selesai pada hari ke-64. Pada hari ke-70 data sensor perangkat sudah terkumpul 8 hari, sehingga KPI mutu produk sudah bermakna.

Kalender mengikuti Gantt Chart Tugas 2 di ClickUp: Senin–Jumat, dan hari libur nasional tidak dilewati.

## 2.2 Kejadian sampai tanggal status

<!-- tabel: Tabel 2.2 Ringkasan kejadian minggu ke-1 sampai ke-14 | lebar: 10,12,78 -->
| Minggu | Hari kerja | Kejadian |
|---|---|---|
| 1–6 | 1–29 | Sesuai rencana. M1 (hari ke-5), M2 (hari ke-21), dan M3 (hari ke-29) tercapai tepat waktu. Survei lokasi (1.2.4) sedikit lebih mahal: transport +Rp 200.000 |
| 4–8 | 17–40 | Izin pemasangan (1.4.4) belum dijawab 10 hari kerja setelah diajukan, sehingga **pemicu risiko R-02** tercapai dan izin dieskalasi ke BPBD. Izin terbit hari ke-40, terlambat 7 hari kerja, tetapi masih di dalam ***float*** (kelonggaran waktu tanpa menunda proyek) 37 hari |
| 7–10 | 32–48 | **Risiko R-01 terjadi.** Panel LED *outdoor* dan modem 4G belum dikirim pada hari ke-36. Respons Tugas 2 dijalankan: pindah ke pemasok cadangan (+Rp 3.000.000) dan kirim kilat (+Rp 2.500.000). Komponen lengkap pada hari ke-48, terlambat 6 hari |
| 9–12 | 42–60 | ***Fast tracking*** (mengerjakan paralel pekerjaan yang semula berurutan): firmware (1.6.2) mulai memakai board pengembangan sebelum prototipe selesai, dengan lembur (biaya tenaga +20%). Keterlambatan **jalur kritis** (rangkaian pekerjaan tanpa kelonggaran) turun dari 5 menjadi **4 hari kerja** |
| 12 | 60 | Fitur *heartbeat* (1.6.3) selesai. Dua prototipe (P1, P2) mulai **uji ketahanan** (*burn-in*, menjalankan perangkat terus-menerus untuk menemukan kegagalan dini) |
| 13 | 64 | Fitur diagnosa jarak jauh (1.6.4) selesai; data sensor daya dan keluaran mulai terkumpul |
| 13–14 | 65–68 | Uji perangkat keras (1.7.3) lulus |
| 14 | 69–70 | Perakitan unit produksi (1.6.5) dan uji integrasi (1.7.4) mulai bersamaan. Engineer IoT dibutuhkan di keduanya (**issue I-04**). Dua hari pertama uji integrasi menemukan dua *bug* kritis (**I-01**, **I-02**) |

## 2.3 Baseline biaya

Anggaran disusun dengan ***bottom-up estimating***, yaitu memperkirakan biaya setiap *work package* lalu menjumlahkannya ke atas (PMI, 2008, §7.1.2.4). Biaya setiap *work package* = tarif per orang-hari × jumlah orang × durasi, ditambah material. Biaya dianggap tersebar merata sepanjang durasi *work package*.

<!-- tabel: Tabel 2.3 Tarif tenaga per orang-hari | lebar: 12,48,40 -->
| Kode | Peran | Tarif/hari (Rp) |
|---|---|---|
| MP | Manajer Proyek | 1.000.000 |
| AS | Analis Sistem | 750.000 |
| PS | Programmer Server | 750.000 |
| EI | Engineer IoT (merangkap Teknisi Lapangan) | 750.000 |
| QA | Penguji | 600.000 |

<!-- tabel: Tabel 2.4 Ringkasan anggaran | lebar: 70,30 -->
| Komponen | Rp |
|---|---|
| Biaya tenaga | 173.950.000 |
| Material dan biaya lain (komponen 8 unit, VPS, izin dan asuransi, alat, pemasangan, sosialisasi, pelatihan) | 87.000.000 |
| **BAC** (*Budget at Completion*, total anggaran baseline) | **260.950.000** |
| Cadangan kontinjensi 5%, di luar BAC | 13.047.500 |
| **Anggaran proyek** (BAC + cadangan) | **273.997.500** |

**Cadangan kontinjensi** (*contingency reserve*) adalah dana cadangan untuk risiko yang sudah diketahui, dipegang manajer proyek (PMI, 2008, §7.1.2.6, hlm. 173). Rincian per *work package* ada di Lampiran A.

## 2.4 Cara mengukur kemajuan

Kemajuan setiap *work package* dinyatakan sebagai **% selesai**, diukur dari **hasil fisik** bila ada, sesuai anjuran PMBOK agar kriteria pengukuran kemajuan ditetapkan untuk setiap komponen WBS (PMI, 2008, hlm. 181):
- *work package* yang sudah selesai = 100%; yang belum mulai = 0%;
- perakitan unit produksi (1.6.5): 2 dari 6 unit selesai dirakit = 33%;
- uji integrasi (1.7.4): 8 dari 28 skenario uji lulus = 29%;
- rapat dan laporan (1.1.2) serta pengendalian perubahan dan risiko (1.1.3) adalah ***level of effort***, yaitu pekerjaan pendukung yang nilainya bertambah seiring waktu, bukan karena hasil fisik: 65 dari 84 hari = 77%.

# 3. Rancangan Dashboard

## 3.1 Tampilan utama

Lembar **Dashboard** memuat keenam elemen dalam satu halaman A3 tegak, sehingga kondisi proyek terbaca sekilas. Bagian atas memuat tanggal status dan kesimpulan kondisi ("Terlambat dan melebihi anggaran"). Elemen disusun dari yang paling sering dilihat ke yang paling rinci:
1. baris pertama: Progress, EVM, dan Kurva S;
2. baris kedua: KPI dan Schedule Status;
3. baris ketiga: Risk Status, *heatmap* risiko, dan *issues*;
4. baris keempat: Budget Status dan grafik anggaran per fase;
5. bagian bawah: analisis manajer proyek dan tindakan korektif.

Susunan ini mengikuti pola pada materi kuliah: angka → analisis → tindakan manajer proyek (Syafrizal, 2026, hlm. 28).

![Gambar 3.1 Dashboard monitoring proyek SPDC pada tanggal status 9 April 2027](gambar/dashboard.png)

## 3.2 Struktur berkas

Selain lembar Dashboard, berkas Excel berisi 11 lembar pendukung. Lembar pendukung memuat data masukan dan perhitungan rinci, sedangkan lembar Dashboard hanya mengambil hasilnya.

<!-- tabel: Tabel 3.1 Lembar dalam berkas Excel | lebar: 18,52,30 -->
| Lembar | Isi | Dipakai untuk elemen |
|---|---|---|
| Dashboard | Tampilan utama satu halaman | Semua |
| EVM | BAC, PV, EV, AC, SV, CV, SPI, CPI, EAC, ETC, VAC, TCPI | EVM, Budget |
| WBS_Anggaran | 43 *work package*: jadwal rencana dan aktual, anggaran, % selesai, PV, EV, AC | Sumber semua angka uang |
| Kurva_S | PV, EV, dan AC kumulatif per minggu | EVM |
| Per_Fase | Anggaran dan kemajuan per fase | Progress, Budget |
| Milestone | M1–M6: rencana, aktual atau perkiraan, status | Schedule |
| Risiko | Risk Register yang diperbarui: skor awal dan kini, level, status mitigasi, tren | Risk |
| KPI | 9 KPI: target, ambang warna, nilai aktual, status | KPI |
| Issues | Masalah terbuka I-01 sampai I-04 | Issues |
| Diagnostik | Data diagnosa dua prototipe (P1, P2) | KPI mutu produk |
| Parameter | Tanggal mulai, tanggal status, cadangan, tarif | Semua |
| Catatan | Legenda, asumsi, dan rujukan | – |

## 3.3 Aliran data

Angka di dashboard **dihitung dengan rumus**, tidak diketik manual. Di semua lembar, **teks biru** menandai data masukan dan **teks hitam** menandai hasil rumus. Alurnya:
1. Data masukan diketik di lembar WBS_Anggaran (jadwal aktual, % selesai, biaya aktual), Parameter (tanggal status, tarif), Risiko, Issues, dan Diagnostik.
2. Rumus di WBS_Anggaran menghitung PV, EV, dan AC setiap *work package*. PV dihitung dari posisi tanggal status terhadap jadwal rencana; EV = BAC × % selesai.
3. Lembar EVM, Kurva_S, Per_Fase, dan KPI menjumlahkan dan membandingkan hasil itu.
4. Lembar Dashboard mengambil hasil akhirnya, termasuk *gauge* (diagram setengah lingkaran) progres dan warna status.

Akibatnya, bila satu data masukan diperbarui, seluruh dashboard ikut berubah. Contoh: bila % selesai uji integrasi (1.7.4) diubah dari 8/28 menjadi 28/28, EV naik Rp 10,5 juta, progres di *gauge* naik dari 75,1% menjadi 79,1%, dan SPI serta CPI ikut membaik. Cara mencobanya ada di Lampiran C.

## 3.4 Aturan warna

Status memakai pola **RAG** (*red-amber-green*, merah-kuning-hijau): **hijau** = sesuai target, **kuning** = perlu diwaspadai, **merah** = perlu tindakan. PMBOK 7 menganjurkan agar ukuran yang keluar dari ambang diberi penjelasan teks (PMI, 2021, §2.7.3.1, hlm. 106). Karena itu setiap warna selalu disertai teks statusnya, dan setiap KPI kuning atau merah diberi catatan penyebab.

Warna diterapkan dengan ***conditional formatting*** (pemformatan bersyarat), sehingga warna berubah sendiri mengikuti nilai. Di semua grafik, warna seri dibuat tetap: **biru = PV** (rencana), **oranye = EV** (nilai hasil), **hijau tosca = AC** (biaya aktual).

# 4. Pembahasan Elemen Dashboard

## 4.1 Progress Proyek

![Gambar 4.1 Elemen Progress Proyek](gambar/elemen_1_progress.png)

Progres keseluruhan diukur sebagai **EV ÷ BAC**, yaitu bagian anggaran yang pekerjaannya sudah benar-benar selesai. Pada tanggal status progres proyek **75,1%**, sedangkan rencananya **79,5%** (PV ÷ BAC). Proyek tertinggal **4,4 poin persen** dari rencana.

Batang per fase di sebelah *gauge* menunjukkan letak ketertinggalannya:

<!-- tabel: Tabel 4.1 Progres per fase (% dari BAC fase) | lebar: 46,18,18,18 -->
| Fase | Rencana | Aktual | Selisih (poin) |
|---|---|---|---|
| 1.1 Manajemen Proyek | 73,8% | 73,8% | 0 |
| 1.2 Analisis Kebutuhan | 100% | 100% | 0 |
| 1.3 Desain Sistem | 100% | 100% | 0 |
| 1.4 Pengadaan | 100% | 100% | 0 |
| 1.5 Pengembangan Perangkat Lunak Server | 100% | 100% | 0 |
| 1.6 Pengembangan Perangkat IoT | 100% | 83,3% | −16,7 |
| 1.7 Pengujian | 48,4% | 29,1% | −19,4 |
| 1.8 Pemasangan dan Peluncuran | 6,3% | 6,3% | 0 |

Ketertinggalan hanya terjadi di fase 1.6 dan 1.7, yaitu di jalur kritis perangkat keras yang mundur 4 hari akibat R-01. Fase lain sesuai rencana.

## 4.2 KPI

![Gambar 4.2 Elemen KPI](gambar/elemen_2_kpi.png)

**KPI** (*Key Performance Indicator*) adalah ukuran kuantitatif untuk menilai sejauh mana proyek mencapai sasarannya (Syafrizal, 2026, hlm. 6). Dashboard memuat 9 KPI dalam dua kelompok: 5 **KPI proyek** (K-01 sampai K-05) dan 4 **KPI mutu produk** dari data diagnosa dua prototipe (K-06 sampai K-09). Setiap KPI diberi label jenisnya (Syafrizal, 2026, hlm. 9; PMI, 2021, §2.7.1.1, hlm. 95):
- ***Leading indicator***: memberi tanda dini sebelum masalah membesar, misalnya jumlah risiko tinggi atau *bug* terbuka.
- ***Lagging indicator***: mengukur hasil yang sudah terjadi, misalnya SPI, CPI, atau milestone yang terlewat.

<!-- tabel: Tabel 4.2 KPI pada tanggal status | lebar: 7,22,10,15,13,10,23 -->
| ID | KPI | Jenis | Target | Aktual | Status | Catatan |
|---|---|---|---|---|---|---|
| K-01 | SPI | Lagging | ≥ 1,00 | 0,945 | Kuning | Jalur kritis mundur 4 hari kerja akibat R-01 |
| K-02 | CPI | Lagging | ≥ 1,00 | 0,941 | Kuning | Harga komponen, kirim kilat, lembur; CPI fase Pengadaan 0,90 |
| K-03 | Milestone tepat waktu | Lagging | 100% | 3/3 = 100% | Hijau | M1–M3 tepat waktu; M4–M6 diperkirakan +4 hari |
| K-04 | Risiko High aktif | Leading | 0 | 1 (R-06) | Kuning | R-06 naik ke High setelah 2 *bug* kritis |
| K-05 | *Bug* kritis terbuka | Leading | 0 sebelum UAT | 2 (I-01, I-02) | Kuning | MQTT putus harian dan *reset watchdog* |
| K-06 | Keberhasilan kirim MQTT | Lagging | ≥ 99,5% | 53.386/53.386 = 100% | Hijau | Tidak ada pesan gagal selama 14 hari |
| K-07 | Frekuensi putus MQTT | Leading | ≤ 0,5/hari | 29/28 = 1,04/hari | Merah | Putus setiap ±24 jam (I-01) |
| K-08 | Kondisi daya | Leading | 100% | 2/2 = 100% | Hijau | Tegangan aki minimum 12,5–12,7 V |
| K-09 | Keberhasilan uji keluaran | Lagging | ≥ 99% | 39/40 = 97,5% | Kuning | Lampu P2 satu kali tidak terdeteksi menyala (I-03) |

Ringkasan: **3 hijau, 5 kuning, 1 merah**. Ambang warna setiap KPI ada di lembar KPI. Contoh: SPI hijau bila ≥ 0,95, kuning bila 0,90–< 0,95, dan merah bila < 0,90.

Beberapa istilah pada KPI mutu produk:
- **MQTT**: protokol kirim pesan ringan yang dipakai server untuk mengirim perintah ke perangkat.
- **Frekuensi putus MQTT**: jumlah koneksi MQTT yang putus dibagi **unit-hari** (jumlah perangkat × jumlah hari uji). Dua prototipe diuji 14 hari, jadi ada 28 unit-hari.
- **UAT** (*User Acceptance Test*): uji penerimaan oleh pengguna.
- ***Watchdog***: pengaman di mikrokontroler yang me-*reset* perangkat bila program macet.

KPI yang paling penting justru K-07, satu-satunya yang merah. Koneksi kedua prototipe putus hampir tepat setiap 24 jam. Pesan tidak hilang (K-06 tetap 100%), tetapi pola putus berkala ini dapat membuat perangkat di lapangan sesaat tidak menerima perintah peringatan. KPI ini *leading*: ia memberi tanda sebelum masalahnya muncul di lapangan.

## 4.3 EVM

![Gambar 4.3 Elemen EVM](gambar/elemen_3_evm.png)

**EVM** (*Earned Value Management*) mengukur kinerja jadwal dan biaya dalam satu satuan, yaitu uang (Syafrizal, 2026, hlm. 11–12; PMI, 2008, §7.3.2.1, hlm. 181–183). Pekerjaan proyek bermacam-macam (menulis kode, membeli komponen, merakit, menguji) dan tidak bisa dijumlahkan dalam satuan "buah". Dengan memakai nilai anggarannya, semua pekerjaan bisa dijumlahkan dan dibandingkan.

<!-- tabel: Tabel 4.3 Hasil EVM pada tanggal status | lebar: 22,18,20,40 -->
| Ukuran | Rumus | Nilai | Interpretasi |
|---|---|---|---|
| BAC (*Budget at Completion*) | Σ anggaran *work package* | Rp 260.950.000 | Total anggaran baseline |
| PV (*Planned Value*) | Anggaran pekerjaan yang dijadwalkan selesai s.d. hari ke-70 | Rp 207.400.000 | Nilai pekerjaan yang **seharusnya** sudah selesai (79,5% dari BAC) |
| EV (*Earned Value*) | Σ (BAC *work package* × % selesai) | Rp 196.000.000 | Nilai pekerjaan yang **benar-benar** sudah selesai (75,1% dari BAC) |
| AC (*Actual Cost*) | Biaya yang tercatat | Rp 208.300.000 | Uang yang **sudah keluar** (79,8% dari BAC) |
| SV (*Schedule Variance*) | EV − PV | −Rp 11.400.000 | Negatif: **terlambat**, nilai pekerjaan 5,5% di bawah rencana |
| CV (*Cost Variance*) | EV − AC | −Rp 12.300.000 | Negatif: **melebihi anggaran**, biaya 6,3% lebih besar dari nilai pekerjaan |
| SPI (*Schedule Performance Index*) | EV ÷ PV | 0,945 | < 1: kemajuan hanya 94,5% dari kemajuan yang direncanakan |
| CPI (*Cost Performance Index*) | EV ÷ AC | 0,941 | < 1: setiap Rp 1 yang keluar hanya menghasilkan pekerjaan senilai Rp 0,94 |

Rumus SV, CV, SPI, dan CPI mengikuti Syafrizal (2026, hlm. 14–17). Contoh perhitungan pada hlm. 18 slide yang sama menyebut PV sebagai "perkiraan biaya proyek dari awal hingga selesai". Pengertian itu adalah BAC. Laporan ini mengikuti definisi PV pada hlm. 12 dan PMBOK (PMI, 2008, hlm. 181), yaitu nilai yang dijadwalkan **sampai tanggal status**, dan menampilkan BAC terpisah.

**Interpretasi:** proyek **sedikit terlambat dan sedikit boros**. Kedua indeks berada di sekitar 0,94, masih di zona kuning (0,90–0,95), belum merah. Penyebab utamanya satu kejadian, yaitu R-01, yang membuat pembelian komponen lebih mahal dan menggeser jalur kritis.

**Kurva S** menggambarkan PV, EV, dan AC kumulatif minggu demi minggu (Gambar 4.4 dan Tabel 4.4).

![Gambar 4.4 Kurva S per minggu](gambar/elemen_3_kurva_s.png)

<!-- tabel: Tabel 4.4 Kurva S, minggu terpilih (Rp juta, kumulatif) | lebar: 16,21,21,21,21 -->
| Minggu | Tanggal | PV | EV | AC |
|---|---|---|---|---|
| 6 | 12-02-2027 | 66,2 | 63,9 | 65,3 |
| 8 | 26-02-2027 | 139,9 | 120,2 | 127,1 |
| 10 | 12-03-2027 | 168,7 | 165,7 | 177,0 |
| 12 | 26-03-2027 | 181,9 | 178,9 | 191,2 |
| 14 | 09-04-2027 | 207,4 | 196,0 | 208,3 |
| 19 | 11-05-2027 | 261,0 | – | – |

Cara membacanya: bila garis EV (oranye) berada di bawah PV (biru), proyek terlambat; bila garis AC (hijau) berada di atas EV, proyek boros. Jarak EV terhadap PV paling lebar pada minggu ke-8 (Rp 19,7 juta), saat izin dan pembelian komponen tertunda. Pada minggu ke-10 EV hampir menyusul PV setelah komponen tiba dan *fast tracking* berjalan, lalu tertinggal lagi karena jalur kritis perangkat keras mundur 4 hari. Sejak minggu ke-10, garis AC berada di atas EV dan PV: biaya tambahan R-01 tidak pernah tertutup kembali. Ketiga garis tampak berimpit karena selisihnya hanya sekitar 5%; angka pastinya ada di lembar Kurva_S.

## 4.4 Risk Status

![Gambar 4.5 Elemen Risk Status dan heatmap risiko](gambar/elemen_4_risiko.png)

*Risk Register* Tugas 2 diperbarui pada tanggal status. Pemantauan risiko adalah proses berkelanjutan: risiko ditinjau berkala, statusnya diperbarui, dan efektivitas mitigasinya dinilai (Syafrizal, 2026, hlm. 19–20; PMI, 2008, §11.6, hlm. 308). Skor risiko = Kemungkinan (K) × Dampak (D), skala 1–5 seperti Tugas 2, lalu dipetakan ke tiga level soal: **High** = skor 13–25, **Medium** = 6–12, **Low** = 1–5.

<!-- tabel: Tabel 4.5 Risiko aktif pada tanggal status | lebar: 7,31,9,9,10,8,26 -->
| ID | Risiko | Skor awal | Skor kini | Level | Tren | Status mitigasi |
|---|---|---|---|---|---|---|
| R-06 | *Bug* jauh lebih banyak saat uji integrasi | 9 | 16 | **High** | Naik | Berjalan |
| R-05 | Listrik/internet di lokasi putus | 12 | 12 | Medium | Naik | Berjalan |
| R-07 | Engineer IoT berhalangan (firmware hanya dikuasai satu orang) | 8 | 12 | Medium | Naik | Berjalan |
| R-03 | Situs BMKG berubah atau membatasi akses | 15 | 6 | Medium | Tetap | Selesai (status "gagal muat" dan mode manual siap) |
| R-08 | Kode dibantu AI tanpa diperiksa teliti | 12 | 6 | Medium | Tetap | Berjalan (tinjauan kode) |
| R-09 | Warga mengeluh soal sirene | 12 | 6 | Medium | Tetap | Belum mulai (sosialisasi minggu ke-16) |
| R-04 | Salah cocok nama wilayah | 12 | 4 | Low | Turun | Selesai (uji 1.7.2 lulus) |
| R-10 | Perangkat dicuri atau dirusak | 6 | 4 | Low | Turun | Selesai (asuransi dan perjanjian lokasi) |

Ringkasan: 8 risiko aktif terdiri atas **1 High, 5 Medium, dan 2 Low**. Dua risiko ditutup: R-01 (sudah terjadi dan ditangani) dan R-02 (izin sudah terbit).

**Heatmap risiko** adalah matriks Kemungkinan × Dampak berwarna untuk memprioritaskan risiko (Syafrizal, 2026, hlm. 21). Materi kuliah memakai matriks 3×3; dashboard memakai **5×5** agar sesuai dengan skala Tugas 2. Setiap risiko aktif diletakkan di sel sesuai K (baris) dan D (kolom)-nya. Zona merah hanya berisi R-06 (K4 × D4). R-05 dan R-07 berada di zona kuning dekat batas merah dan trennya naik, sehingga perlu diawasi ketat.

R-06 naik dari skor 9 menjadi 16 karena dua *bug* kritis ditemukan di hari kedua uji integrasi. Pemicu respons R-06 menurut Tugas 2 adalah "*bug* berat masih terbuka pada hari ke-5 uji integrasi", yang jatuh pada hari kerja ke-73 (Rabu, 14 April 2027). Pemicu itu belum tercapai pada tanggal status, tetapi sudah dekat.

## 4.5 Schedule Status

![Gambar 4.6 Elemen Schedule Status](gambar/elemen_5_jadwal.png)

<!-- tabel: Tabel 4.6 Status milestone | lebar: 7,27,14,17,10,25 -->
| Kode | Milestone | Rencana | Aktual/perkiraan | Selisih | Status |
|---|---|---|---|---|---|
| M1 | Proyek disahkan | 08-01-2027 | 08-01-2027 | 0 | Selesai tepat waktu |
| M2 | Kebutuhan disetujui sponsor | 01-02-2027 | 01-02-2027 | 0 | Selesai tepat waktu |
| M3 | Desain disetujui | 11-02-2027 | 11-02-2027 | 0 | Selesai tepat waktu |
| M4 | UAT disetujui sponsor | 03-05-2027 | 07-05-2027 | +4 hari kerja | Delayed |
| M5 | Sistem diserahterimakan | 06-05-2027 | 12-05-2027 | +4 hari kerja | Delayed |
| M6 | Proyek ditutup | 11-05-2027 | 17-05-2027 | +4 hari kerja | Delayed |

Status dihitung otomatis dari selisih tanggal:
- **Selesai tepat waktu**: milestone sudah tercapai pada tanggal rencana.
- **On-track**: perkiraan tidak melewati tanggal rencana.
- **Delayed**: perkiraan melewati tanggal rencana.
- **Kritis**: perkiraan melewati batas cadangan waktu (hari kerja ke-97).

Tanggal M4–M6 adalah **perkiraan tanpa tindakan korektif**: sisa jalur kritis digeser 4 hari kerja. M6 diperkirakan jatuh pada hari kerja ke-96, masih di dalam cadangan waktu 5 hari, tetapi sisanya **hanya 1 hari**. Karena itu statusnya Delayed (kuning), belum Kritis (merah), dan tetap perlu tindakan (Bab 5).

## 4.6 Budget Status

**Anggaran rencana vs aktual per fase.** Grafik batang di dashboard membandingkan PV, EV, dan AC setiap fase sampai tanggal status (Gambar 4.7 dan Tabel 4.7).

![Gambar 4.7 Grafik anggaran per fase](gambar/elemen_6_per_fase.png)

<!-- tabel: Tabel 4.7 Anggaran per fase s.d. tanggal status (Rp juta) | lebar: 34,11,11,11,11,11,11 -->
| Fase | BAC | PV | EV | AC | CV | CPI |
|---|---|---|---|---|---|---|
| 1.1 Manajemen Proyek | 33,20 | 24,50 | 24,50 | 24,50 | 0 | 1,00 |
| 1.2 Analisis Kebutuhan | 22,50 | 22,50 | 22,50 | 22,70 | −0,20 | 0,99 |
| 1.3 Desain Sistem | 12,75 | 12,75 | 12,75 | 12,75 | 0 | 1,00 |
| 1.4 Pengadaan | 87,65 | 87,65 | 87,65 | 97,05 | −9,40 | 0,90 |
| 1.5 Perangkat Lunak Server | 19,50 | 19,50 | 19,50 | 21,00 | −1,50 | 0,93 |
| 1.6 Perangkat IoT | 18,00 | 18,00 | 15,00 | 16,20 | −1,20 | 0,93 |
| 1.7 Pengujian | 43,35 | 21,00 | 12,60 | 12,60 | 0 | 1,00 |
| 1.8 Pemasangan dan Peluncuran | 24,00 | 1,50 | 1,50 | 1,50 | 0 | 1,00 |
| **Total** | **260,95** | **207,40** | **196,00** | **208,30** | **−12,30** | **0,94** |

Pembengkakan biaya terbesar ada di fase **Pengadaan** (−Rp 9,4 juta, 76% dari seluruh CV), akibat R-01: pemasok cadangan, kirim kilat, dan tambahan waktu manajer proyek. Fase lain hanya menyumbang sedikit: lembur *fast tracking* (1.6.2), tambahan satu hari pada dua modul server, dan izin yang lebih lama.

**Perkiraan biaya akhir.** Soal meminta **EAC** (*Estimate at Completion*), yaitu perkiraan total biaya saat proyek selesai. Materi kuliah tidak memuat rumusnya, sehingga rumus diambil dari PMBOK (PMI, 2008, §7.3.2.2, hlm. 184–185). Panel Budget Status menampilkannya bersama BAC, AC, dan cadangan (Gambar 4.8).

![Gambar 4.8 Elemen Budget Status](gambar/elemen_6_anggaran.png)

<!-- tabel: Tabel 4.8 Perkiraan biaya akhir | lebar: 20,26,18,36 -->
| Ukuran | Rumus | Nilai | Anggapan |
|---|---|---|---|
| EAC (1) | AC + (BAC − EV) | Rp 273.250.000 | Penyimpangan hanya sekali terjadi; sisa pekerjaan sesuai anggaran |
| **EAC (2), dipakai** | **BAC ÷ CPI** | **Rp 277.325.944** | **Efisiensi biaya sekarang berlanjut** |
| EAC (3) | AC + (BAC − EV) ÷ (CPI × SPI) | Rp 281.340.718 | Biaya dan keterlambatan sama-sama membebani sisa pekerjaan |
| ETC (*Estimate to Complete*) | EAC (2) − AC | Rp 69.025.944 | Biaya untuk menyelesaikan sisa pekerjaan |
| VAC (*Variance at Completion*) | BAC − EAC (2) | −Rp 16.375.944 | Negatif: diperkirakan melebihi BAC |
| TCPI (*To-Complete Performance Index*) | (BAC − EV) ÷ (BAC − AC) | 1,234 | Efisiensi yang dibutuhkan agar tetap di dalam BAC (PMI, 2008, §7.3.2.3, hlm. 185) |

PMBOK menyebut ketiga EAC sama-sah; pilihannya bergantung pada penyebab penyimpangan. Kelompok memakai **EAC (2)** sebagai angka utama. Sebagian penyimpangan memang hanya sekali terjadi (komponen sudah dibeli), sehingga EAC (1) terlalu optimis. Namun sisa pekerjaan adalah pengujian dan pemasangan yang masih dibayangi R-06 (*bug*) dan bentrok tugas Engineer IoT (I-04), sehingga efisiensi biaya sekarang kemungkinan berlanjut. Materi kuliah juga mencatat bahwa CPI adalah indikator paling stabil: nilainya di awal proyek cenderung bertahan sampai akhir (Syafrizal, 2026, hlm. 17).

Dibandingkan dengan anggaran proyek (BAC + cadangan kontinjensi = Rp 273.997.500), EAC (2) **melebihi sekitar Rp 3,3 juta**. TCPI 1,234 berarti, agar tetap di dalam BAC, setiap Rp 1 sisa anggaran harus menghasilkan pekerjaan senilai Rp 1,23. Ini tidak realistis karena CPI sekarang baru 0,941. Jadi cadangan kontinjensi hampir pasti terpakai, dan perubahan anggaran perlu disiapkan.

## 4.7 Issues

*Issue* adalah masalah yang **sudah terjadi** dan perlu ditangani, berbeda dengan risiko yang belum terjadi. Daftar *issues* tidak termasuk enam elemen wajib, tetapi termasuk komponen dashboard pada materi kuliah (Syafrizal, 2026, hlm. 25). Di dashboard, panel ini diletakkan di sebelah *heatmap* risiko dan hanya memuat ringkasan; uraian lengkapnya ada di Tabel 4.9.

![Gambar 4.9 Panel issues terbuka](gambar/elemen_4_issues.png)

<!-- tabel: Tabel 4.9 Issues terbuka | lebar: 7,45,13,10,25 -->
| ID | Masalah | Status | PJ | Terkait |
|---|---|---|---|---|
| I-01 | Koneksi MQTT kedua prototipe putus ±1 kali sehari karena *timeout* (batas waktu tunggu habis), selalu setelah tersambung hampir tepat 24 jam. Dugaan: sesi diputus router atau *broker* (server penyalur pesan MQTT) secara berkala | Diselidiki | PS + EI | R-05, R-06, K-07 |
| I-02 | *Reset watchdog* pada P2 saat uji integrasi. Dugaan: firmware tertahan terlalu lama saat menyambung ulang | Diperbaiki | EI | R-06, K-05 |
| I-03 | Uji keluaran P2: lampu satu kali tidak terdeteksi menyala (1 dari 20 perintah). Dugaan: sambungan sensor arus longgar | Diperiksa | EI | K-09 |
| I-04 | Engineer IoT dibutuhkan bersamaan di perakitan unit produksi (1.6.5), uji integrasi (1.7.4), dan perbaikan I-01/I-02 | Terbuka | MP | R-07 |

PJ = penanggung jawab. I-01 sampai I-03 ditemukan dari data diagnosa perangkat. Ini contoh nyata manfaat pemantauan IoT bagi manajemen proyek: masalah mutu produk terlihat sebelum perangkat dipasang di lapangan. Data diagnosa lengkap ada di Lampiran B.

## 4.8 Pemenuhan syarat soal

<!-- tabel: Tabel 4.10 Pemenuhan enam elemen minimum | lebar: 16,38,46 -->
| Elemen | Syarat soal | Pemenuhan di dashboard |
|---|---|---|
| Progress Proyek | % penyelesaian keseluruhan; *gauge*, *progress bar*, atau *burndown chart* | *Gauge* 75,1% (EV/BAC) dengan pembanding rencana 79,5%; batang progres per fase |
| KPI | ≥ 3 KPI dengan target, aktual, dan status hijau/kuning/merah | 9 KPI (5 proyek, 4 mutu produk), masing-masing dengan target, aktual, warna, jenis, dan catatan |
| EVM | PV, EV, AC, SV, CV, SPI, CPI, disertai interpretasi | Tabel EVM dengan kolom interpretasi; Kurva S |
| Risk Status | Risiko aktif, level H/M/L, status mitigasi, *heatmap* | 8 risiko aktif dan 2 ditutup, dengan level, tren, dan status mitigasi; *heatmap* 5×5 |
| Schedule Status | Milestone dengan status on-track/delayed | M1–M6 dengan tanggal rencana, aktual/perkiraan, selisih, dan status berwarna |
| Budget Status | Anggaran rencana vs aktual; EAC | Grafik PV/EV/AC per fase; tabel BAC, AC, tiga EAC, ETC, VAC, cadangan, TCPI |

# 5. Analisis dan Tindakan Korektif

## 5.1 Kesimpulan kondisi proyek

Keenam elemen dashboard saling menjelaskan dan menunjuk ke satu cerita yang sama:
1. **Penyebab utama: R-01.** Keterlambatan komponen membuat fase Pengadaan boros Rp 9,4 juta (Budget, CPI fase 0,90) dan menggeser jalur kritis perangkat keras. *Fast tracking* firmware memperkecil pergeseran dari 5 menjadi 4 hari kerja.
2. **Akibat pada jadwal.** Fase Perangkat IoT dan Pengujian tertinggal (Progress), SPI turun ke 0,945 (EVM), dan M4–M6 diperkirakan mundur 4 hari kerja (Schedule). Proyek masih di dalam cadangan waktu, tetapi sisanya hanya 1 hari.
3. **Akibat pada biaya.** CPI 0,941. Bila berlanjut, biaya akhir sekitar Rp 277,3 juta, melebihi anggaran proyek termasuk cadangan sekitar Rp 3,3 juta. TCPI 1,234 menunjukkan BAC tidak lagi realistis.
4. **Ancaman ke depan.** Tanda dini terpenting justru datang dari data perangkat: MQTT putus ±1 kali/hari (K-07 merah) dan dua *bug* kritis membuat R-06 naik menjadi High. Bila tidak segera ditangani, uji kegagalan (1.7.5) dan UAT akan mundur lagi, dan cadangan waktu yang tinggal 1 hari habis.

## 5.2 Tindakan korektif

Tindakan dikelompokkan menurut proses PMBOK yang relevan:
- *Control Schedule* (PMI, 2008, §6.6, hlm. 160);
- *Control Costs* (§7.3, hlm. 179);
- *Monitor and Control Risks* (§11.6, hlm. 308);
- *Perform Integrated Change Control* (§4.5, hlm. 93), yaitu proses resmi untuk menyetujui perubahan baseline.

Dua teknik pemendekan jadwal yang dipakai berasal dari PMBOK (§6.5.2.7, hlm. 156–157):
- ***crashing***: menambah sumber daya dengan tambahan biaya;
- ***fast tracking***: mengerjakan paralel pekerjaan yang semula berurutan, dengan risiko pengerjaan ulang.

<!-- tabel: Tabel 5.1 Tindakan korektif | lebar: 5,35,18,26,16 -->
| No | Tindakan | Teknik / proses | Dampak yang diharapkan | Biaya |
|---|---|---|---|---|
| 1 | Tambah 1 teknisi harian untuk perakitan unit produksi (1.6.5), sehingga Engineer IoT fokus pada uji integrasi dan perbaikan I-01/I-02 | *Crashing*; *Control Schedule* | Mengatasi I-04 dan menurunkan R-07; 1.6.5 tidak lagi menahan 1.7.4 | ±Rp 2.400.000 (6 hari × Rp 400.000) |
| 2 | Mulai pemasangan (1.8.1) begitu 3 unit pertama selesai dirakit dan lulus uji, tanpa menunggu keenam unit | *Fast tracking*; *Control Schedule* | Menghemat ±2 hari pada jalur kritis | Tidak ada; risiko pengerjaan ulang bila ada unit cacat |
| 3 | Selesaikan I-01 dan I-02 sebelum uji kegagalan (1.7.5); tambah skenario uji koneksi lebih dari 24 jam | Tindakan korektif mutu; *Monitor and Control Risks* | Menurunkan R-06 dan R-05; K-07 diharapkan ≤ 0,5/hari | Termasuk dalam 1.7.4 |
| 4 | Pertahankan cadangan waktu 5 hari; target pemulihan: M4 pada hari kerja ke-87 (4 Mei 2027) | *Control Schedule* | Proyek kembali hampir sesuai baseline | – |
| 5 | Ajukan pemakaian cadangan kontinjensi ke sponsor dan pantau CPI setiap minggu; bila EAC tetap di atas Rp 274 juta, ajukan permintaan perubahan anggaran (*change request*) | *Control Costs*; *Perform Integrated Change Control* | Baseline biaya tetap sah dan disetujui | – |
| 6 | Laporkan kondisi ini dan rencana pemulihannya ke BPBD pada rapat status minggu ke-15 (1.1.2) | Komunikasi pemangku kepentingan | Sponsor tidak terkejut di akhir proyek | – |

Tindakan 1 dan 2 memperbaiki jadwal, tetapi tindakan 1 menambah biaya sekitar Rp 2,4 juta. Inilah sebabnya tindakan 5 diperlukan: tambahan biaya itu harus masuk ke perhitungan EAC berikutnya dan disetujui sponsor, bukan dibiarkan membuat anggaran membengkak diam-diam.

## 5.3 Yang dipantau pada tanggal status berikutnya

Dashboard diperbarui setiap minggu. Pada minggu ke-15, tiga hal menjadi penentu:
- **R-06**: apakah *bug* berat masih terbuka pada hari kerja ke-73 (pemicu respons R-06);
- **K-07**: apakah frekuensi putus MQTT turun ke ≤ 0,5/hari setelah perbaikan I-01;
- **CPI**: apakah CPI berhenti turun setelah biaya R-01 selesai tercatat.

# 6. Kesimpulan

Dashboard monitoring proyek SPDC dibuat di Excel dan memuat keenam elemen yang diminta soal dalam satu halaman: Progress, KPI, EVM, Risk Status, Schedule Status, dan Budget Status, ditambah *issues* dan analisis manajer proyek. Semua angka adalah simulasi pada tanggal status 9 April 2027 yang disusun dari baseline Tugas 2, dan dihitung dengan rumus sehingga dashboard ikut berubah bila data masukannya diperbarui.

Pada tanggal status, proyek sudah selesai 75,1% dari rencana 79,5%. Proyek **sedikit terlambat** (SPI 0,945; milestone akhir diperkirakan mundur 4 hari kerja, masih di dalam cadangan waktu) dan **sedikit melebihi anggaran** (CPI 0,941; EAC Rp 277,3 juta terhadap BAC Rp 260,95 juta). Penyebab utamanya adalah risiko R-01 yang terjadi. Tanda dini terpenting datang dari data diagnosa perangkat IoT, yaitu koneksi MQTT yang putus setiap ±24 jam dan dua *bug* kritis, sehingga tindakan korektif dipusatkan pada perbaikan mutu perangkat, pemendekan jadwal dengan *crashing* dan *fast tracking*, serta pengajuan pemakaian cadangan biaya kepada sponsor.

# Glosarium

<!-- tabel: | lebar: 28,72 -->
| Istilah | Penjelasan |
|---|---|
| AC (*Actual Cost*) | Biaya yang benar-benar sudah dikeluarkan sampai tanggal status |
| BAC (*Budget at Completion*) | Total anggaran proyek menurut baseline |
| *Baseline* | Rencana resmi yang disetujui (lingkup, jadwal, biaya) sebagai pembanding |
| *Bottom-up estimating* | Memperkirakan biaya setiap pekerjaan kecil, lalu menjumlahkannya ke atas |
| *Broker* MQTT | Server penyalur pesan MQTT antara server aplikasi dan perangkat |
| *Bug* | Kesalahan pada perangkat lunak atau firmware |
| Cadangan kontinjensi (*contingency reserve*) | Dana atau waktu cadangan untuk risiko yang sudah diketahui, dipegang manajer proyek |
| *Change request* | Permintaan resmi untuk mengubah baseline |
| *Conditional formatting* | Fitur Excel yang mengubah warna sel secara otomatis mengikuti nilainya |
| CPI (*Cost Performance Index*) | EV ÷ AC; < 1 berarti boros |
| *Crashing* | Memendekkan jadwal dengan menambah sumber daya, dengan tambahan biaya |
| CV (*Cost Variance*) | EV − AC; negatif berarti melebihi anggaran |
| Dashboard | Tampilan visual terpusat yang merangkum kondisi proyek |
| EAC (*Estimate at Completion*) | Perkiraan total biaya saat proyek selesai |
| ETC (*Estimate to Complete*) | Perkiraan biaya untuk menyelesaikan sisa pekerjaan |
| EV (*Earned Value*) | Nilai anggaran dari pekerjaan yang benar-benar sudah selesai |
| EVM (*Earned Value Management*) | Metode mengukur kinerja jadwal dan biaya dalam satuan uang |
| *Fast tracking* | Memendekkan jadwal dengan mengerjakan paralel pekerjaan yang semula berurutan |
| Firmware | Program yang tertanam di mikrokontroler perangkat (di SPDC: ESP32) |
| *Float* | Kelonggaran waktu sebuah pekerjaan tanpa menunda proyek |
| *Gauge* | Diagram berbentuk setengah lingkaran seperti speedometer untuk menampilkan persentase |
| *Heartbeat* | Sinyal berkala dari perangkat yang menandakan perangkat masih hidup |
| *Heatmap* risiko | Matriks Kemungkinan × Dampak berwarna untuk memprioritaskan risiko |
| *Issue* | Masalah yang sudah terjadi dan perlu ditangani; risiko adalah yang belum terjadi |
| Jalur kritis | Rangkaian pekerjaan tanpa kelonggaran; keterlambatannya langsung menunda proyek |
| KPI (*Key Performance Indicator*) | Ukuran kuantitatif kinerja dengan target tertentu |
| Kurva S | Grafik kumulatif PV, EV, dan AC terhadap waktu |
| *Lagging indicator* | Indikator yang mengukur hasil yang sudah terjadi |
| *Leading indicator* | Indikator yang memberi tanda dini sebelum masalah membesar |
| *Level of effort* | Pekerjaan pendukung yang nilainya bertambah seiring waktu, bukan karena hasil fisik |
| Milestone | Titik pencapaian penting dalam jadwal, berdurasi nol |
| *Monitoring and Controlling* | Kelompok proses PMBOK untuk memantau kinerja dan mengendalikan proyek |
| MQTT | Protokol kirim pesan ringan untuk perangkat IoT |
| PJ | Penanggung jawab |
| PMBOK | *Project Management Body of Knowledge*, standar manajemen proyek dari PMI |
| PV (*Planned Value*) | Nilai anggaran pekerjaan yang seharusnya sudah selesai pada tanggal status |
| RAG (*red-amber-green*) | Pewarnaan status merah-kuning-hijau |
| *Reset* | Perangkat memulai ulang programnya dari awal |
| RSSI | Ukuran kekuatan sinyal Wi-Fi yang diterima perangkat (dBm; makin mendekati 0 makin kuat) |
| Sensor arus | Sensor yang mengukur arus listrik; dipakai untuk memastikan sirene atau lampu benar-benar menyala |
| SPI (*Schedule Performance Index*) | EV ÷ PV; < 1 berarti terlambat |
| *Sponsor* | Pihak yang membiayai dan memiliki proyek (di SPDC: BPBD) |
| SV (*Schedule Variance*) | EV − PV; negatif berarti terlambat |
| Tanggal status | Titik waktu saat semua angka pemantauan diukur |
| TCPI (*To-Complete Performance Index*) | Efisiensi biaya yang harus dicapai pada sisa pekerjaan agar target biaya terpenuhi |
| *Timeout* | Koneksi diputus karena batas waktu tunggu habis |
| UAT (*User Acceptance Test*) | Uji penerimaan sistem oleh pengguna atau sponsor |
| Uji integrasi | Pengujian seluruh bagian sistem yang sudah digabungkan, dari ujung ke ujung |
| Uji ketahanan (*burn-in*) | Menjalankan perangkat terus-menerus untuk menemukan kegagalan dini |
| Unit-hari | Jumlah perangkat × jumlah hari pengujian |
| VAC (*Variance at Completion*) | BAC − EAC; negatif berarti diperkirakan melebihi anggaran |
| *Watchdog* | Pengaman di mikrokontroler yang me-*reset* perangkat bila program macet |
| WBS (*Work Breakdown Structure*) | Pemecahan seluruh pekerjaan proyek secara bertingkat |
| *Work package* | Elemen terbawah WBS yang bisa ditugaskan, diestimasi, dan dipantau |

# Daftar Pustaka

Kurnia, E. P., Erlisnawati, Rejeki, S., & Yuliana, C. T. E. (2026). *Rencana proyek sistem peringatan dini cuaca publik berbasis IoT (audio-visual) terintegrasi data BMKG: Work breakdown structure, jadwal proyek, dan risk register* [Laporan tugas kelompok]. Program Studi S2 PJJ Informatika, Universitas Amikom Yogyakarta.

Project Management Institute. (2008). *A guide to the project management body of knowledge (PMBOK® Guide)* (4th ed.). Project Management Institute.

Project Management Institute. (2021). *A guide to the project management body of knowledge (PMBOK® Guide)* (7th ed.). Project Management Institute.

Syafrizal, M. (2026). *Monitoring and controlling: KPI – EVM – risk monitoring – dashboard: Pertemuan 11* [Slide perkuliahan]. Program Studi S2 PJJ Informatika, Universitas Amikom Yogyakarta.

<!-- LANDSCAPE -->

# Lampiran A. Data per Work Package

Rencana (ES/EF) diambil dari jadwal Tugas 2. ES = hari mulai (0 = awal hari kerja ke-1); EF = hari selesai. "Berjalan" berarti sedang dikerjakan pada tanggal status. EV = BAC × % selesai. Angka dalam rupiah.

<!-- tabel: Tabel A.1 Data per work package pada tanggal status | lebar: 6,27,5,6,6,11,6,7,7,9,10 -->
| Kode | Work package | PJ | ES renc. | EF renc. | BAC | ES akt. | EF akt. | % selesai | EV | AC |
|---|---|---|---|---|---|---|---|---|---|---|
| **1.1** | **Manajemen Proyek** | | | | | | | | | |
| 1.1.1 | Project charter dan rencana proyek | MP | 0 | 5 | 5.000.000 | 0 | 5 | 100% | 5.000.000 | 5.000.000 |
| 1.1.2 | Rapat dan laporan kemajuan | MP | 5 | 89 | 16.800.000 | 5 | berjalan | 65/84 = 77% | 13.000.000 | 13.000.000 |
| 1.1.3 | Pengendalian perubahan dan pemantauan risiko | MP | 5 | 89 | 8.400.000 | 5 | berjalan | 65/84 = 77% | 6.500.000 | 6.500.000 |
| 1.1.4 | Penutupan proyek dan lessons learned | MP | 89 | 92 | 3.000.000 | – | – | 0% | 0 | 0 |
| **1.2** | **Analisis Kebutuhan** | | | | | | | | | |
| 1.2.1 | Kebutuhan pemangku kepentingan | AS | 5 | 10 | 8.750.000 | 5 | 10 | 100% | 8.750.000 | 8.750.000 |
| 1.2.2 | Studi halaman peringatan dini BMKG | AS | 5 | 8 | 2.250.000 | 5 | 8 | 100% | 2.250.000 | 2.250.000 |
| 1.2.3 | Daftar wilayah sasaran dan variasi nama | AS | 10 | 13 | 2.250.000 | 10 | 13 | 100% | 2.250.000 | 2.250.000 |
| 1.2.4 | Survei lokasi pemasangan | TL | 10 | 16 | 5.500.000 | 10 | 16 | 100% | 5.500.000 | 5.700.000 |
| 1.2.5 | Spesifikasi kebutuhan sistem (SRS) | AS | 16 | 21 | 3.750.000 | 16 | 21 | 100% | 3.750.000 | 3.750.000 |
| **1.3** | **Desain Sistem** | | | | | | | | | |
| 1.3.1 | Arsitektur sistem | AS | 21 | 24 | 2.250.000 | 21 | 24 | 100% | 2.250.000 | 2.250.000 |
| 1.3.2 | Desain logika status peringatan | AS | 24 | 26 | 1.500.000 | 24 | 26 | 100% | 1.500.000 | 1.500.000 |
| 1.3.3 | Desain database wilayah dan perangkat | PS | 24 | 26 | 1.500.000 | 24 | 26 | 100% | 1.500.000 | 1.500.000 |
| 1.3.4 | Desain rangkaian perangkat keras | EI | 24 | 29 | 3.750.000 | 24 | 29 | 100% | 3.750.000 | 3.750.000 |
| 1.3.5 | Desain pesan LED dan pola audio-lampu | AS | 21 | 23 | 1.500.000 | 21 | 23 | 100% | 1.500.000 | 1.500.000 |
| 1.3.6 | Desain dasbor admin | PS | 26 | 29 | 2.250.000 | 26 | 29 | 100% | 2.250.000 | 2.250.000 |
| **1.4** | **Pengadaan** | | | | | | | | | |
| 1.4.1 | Daftar komponen (BOM) | EI | 29 | 31 | 1.500.000 | 29 | 31 | 100% | 1.500.000 | 1.500.000 |
| 1.4.2 | Pemilihan pemasok dan pembelian komponen | MP | 31 | 42 | 68.300.000 | 31 | 48 | 100% | 68.300.000 | 75.600.000 |
| 1.4.3 | Sewa server (VPS) dan domain | PS | 24 | 25 | 3.750.000 | 24 | 25 | 100% | 3.750.000 | 3.750.000 |
| 1.4.4 | Izin pemasangan | MP | 16 | 33 | 9.600.000 | 16 | 40 | 100% | 9.600.000 | 11.700.000 |
| 1.4.5 | Penyiapan alat pengembangan | PS | 5 | 7 | 4.500.000 | 5 | 7 | 100% | 4.500.000 | 4.500.000 |
| **1.5** | **Pengembangan Perangkat Lunak Server** | | | | | | | | | |
| 1.5.1 | Modul pemantau BMKG (Playwright) | PS | 29 | 34 | 3.750.000 | 29 | 34 | 100% | 3.750.000 | 3.750.000 |
| 1.5.2 | Modul pencocokan nama wilayah | PS | 34 | 38 | 3.000.000 | 34 | 38 | 100% | 3.000.000 | 3.000.000 |
| 1.5.3 | Modul pengelola status peringatan | PS | 38 | 41 | 2.250.000 | 38 | 41 | 100% | 2.250.000 | 2.250.000 |
| 1.5.4 | Layanan pengirim perintah (MQTT) | PS | 29 | 32 | 2.250.000 | 29 | 32 | 100% | 2.250.000 | 2.250.000 |
| 1.5.5 | Dasbor admin | PS | 41 | 49 | 6.000.000 | 41 | 50 | 100% | 6.000.000 | 6.750.000 |
| 1.5.6 | Pemantauan heartbeat dan notifikasi admin | PS | 32 | 35 | 2.250.000 | 32 | 36 | 100% | 2.250.000 | 3.000.000 |
| **1.6** | **Pengembangan Perangkat IoT** | | | | | | | | | |
| 1.6.1 | Perakitan prototipe | EI | 42 | 45 | 2.250.000 | 47 | 50 | 100% | 2.250.000 | 2.250.000 |
| 1.6.2 | Firmware C++ | EI | 45 | 53 | 6.000.000 | 49 | 57 | 100% | 6.000.000 | 7.200.000 |
| 1.6.3 | Fitur heartbeat dan sambung ulang otomatis | EI | 53 | 56 | 2.250.000 | 57 | 60 | 100% | 2.250.000 | 2.250.000 |
| 1.6.4 | Fitur diagnosa jarak jauh | EI | 56 | 60 | 3.000.000 | 60 | 64 | 100% | 3.000.000 | 3.000.000 |
| 1.6.5 | Perakitan unit produksi | EI | 64 | 70 | 4.500.000 | 68 | berjalan | 2/6 = 33% | 1.500.000 | 1.500.000 |
| **1.7** | **Pengujian** | | | | | | | | | |
| 1.7.1 | Uji unit perangkat lunak | QA | 49 | 52 | 1.800.000 | 49 | 52 | 100% | 1.800.000 | 1.800.000 |
| 1.7.2 | Uji pencocokan nama wilayah | QA | 38 | 40 | 1.200.000 | 38 | 40 | 100% | 1.200.000 | 1.200.000 |
| 1.7.3 | Uji perangkat keras | QA | 60 | 64 | 5.400.000 | 64 | 68 | 100% | 5.400.000 | 5.400.000 |
| 1.7.4 | Uji integrasi ujung ke ujung | QA | 64 | 71 | 14.700.000 | 68 | berjalan | 8/28 = 29% | 4.200.000 | 4.200.000 |
| 1.7.5 | Uji kegagalan | QA | 71 | 76 | 6.750.000 | – | – | 0% | 0 | 0 |
| 1.7.6 | Uji coba lapangan dan UAT | QA | 76 | 86 | 13.500.000 | – | – | 0% | 0 | 0 |
| **1.8** | **Pemasangan dan Peluncuran** | | | | | | | | | |
| 1.8.1 | Pemasangan perangkat di lokasi | TL | 70 | 75 | 9.750.000 | – | – | 0% | 0 | 0 |
| 1.8.2 | Deploy perangkat lunak server dan pengamanan dasar | PS | 52 | 54 | 1.500.000 | 52 | 54 | 100% | 1.500.000 | 1.500.000 |
| 1.8.3 | Konfigurasi wilayah dan pendaftaran perangkat | PS | 75 | 76 | 750.000 | – | – | 0% | 0 | 0 |
| 1.8.4 | Sosialisasi ke warga | MP | 75 | 78 | 6.000.000 | – | – | 0% | 0 | 0 |
| 1.8.5 | Pelatihan operator | AS | 76 | 78 | 3.000.000 | – | – | 0% | 0 | 0 |
| 1.8.6 | Serah terima dan dokumentasi | MP | 86 | 89 | 3.000.000 | – | – | 0% | 0 | 0 |
| | **Total (43 work package)** | | | | **260.950.000** | | | | **196.000.000** | **208.300.000** |

<!-- PORTRAIT -->

# Lampiran B. Data Diagnosa Perangkat Uji

Dua prototipe (P1, P2) menjalani uji ketahanan di laboratorium sejak Jumat, 26 Maret 2027 sampai tanggal status: 14 hari = 28 unit-hari. Data sensor daya dan keluaran tersedia sejak Kamis, 1 April 2027 (8 hari). Server menjumlahkan penghitung lintas *boot* (setiap kali perangkat menyala ulang), sehingga angka MQTT adalah total 14 hari.

<!-- tabel: Tabel B.1 Data diagnosa P1 dan P2 | lebar: 34,33,33 -->
| Data | P1 | P2 |
|---|---|---|
| Lama menyala sejak *boot* terakhir (*uptime*) | 8 hari 02:41:15 | 1 hari 05:48:12 |
| *Boot* ke- | 37 | 41 |
| *Reset* terakhir | *Restart* perangkat lunak (pembaruan firmware 1.6.4, 1 Apr) | ***Watchdog*** (8 Apr, saat uji integrasi) |
| Memori bebas (*heap*): saat ini (minimum; blok terbesar) | 203.104 B (165.220 B; 110.580 B) | 198.560 B (158.012 B; 98.304 B) |
| Kekuatan sinyal Wi-Fi (RSSI) | −67 dBm | −72 dBm |
| Wi-Fi putus (14 hari) | 2 kali | 4 kali |
| MQTT putus (14 hari) | 15 kali | 14 kali |
| Putus MQTT terakhir | *Timeout* (−4) setelah tersambung 23:58:10 | *Timeout* (−4) setelah tersambung 23:55:47 |
| Pesan MQTT dikirim · gagal (14 hari) | 26.874 · 0 | 26.512 · 0 |
| Tegangan aki minimum (8 hari) | 12,7 V | 12,5 V |
| Uji keluaran (8 hari) | 20/20 | 19/20 (lampu 1 kali tidak terdeteksi) |

Data ini menjadi sumber KPI K-06 sampai K-09: 26.874 + 26.512 = 53.386 pesan terkirim tanpa gagal (K-06); 15 + 14 = 29 putus dalam 28 unit-hari = 1,04/hari (K-07); kedua aki di atas 12,2 V (K-08); 39 dari 40 uji keluaran terdeteksi (K-09).

# Lampiran C. Cara Membuka dan Mencoba Dashboard

1. Buka `Tugas3_Dashboard_SPDC.xlsx` di Microsoft Excel. Lembar pertama adalah **Dashboard**, satu halaman A3 tegak.
2. Lembar lain berisi data dan perhitungan rinci (Tabel 3.1). Teks biru adalah data masukan; teks hitam adalah rumus.
3. Untuk melihat bahwa dashboard dinamis:
   - buka lembar **WBS_Anggaran**;
   - pada baris **1.7.4** (Uji integrasi), ubah kolom **% selesai** dari `=8/28` menjadi `=28/28`;
   - kembali ke **Dashboard**: progres naik dari 75,1% menjadi 79,1%, *gauge* bergerak, dan SPI, CPI, EAC, serta warna KPI ikut berubah;
   - tekan **Ctrl+Z** atau tutup tanpa menyimpan agar angka kembali ke kondisi tanggal status.
4. Untuk mencetak, lembar Dashboard sudah diatur muat satu halaman A3.
