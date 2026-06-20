# Issue: Migrasi `buku.docx` ke Template LaTeX Buku PA PENS

## Tujuan

Mengubah isi `/Users/laravel2004/dev/buku-pa-pens-latex/buku.docx` menjadi format LaTeX, memasukkannya ke template yang sudah ada, mengambil seluruh gambar dari DOCX, lalu menempatkan gambar tersebut ke dokumen LaTeX sesuai urutan dan konteks aslinya.

Target implementasi dibuat cukup rinci agar dapat dikerjakan oleh programmer junior atau AI model yang lebih murah secara bertahap.

## Kondisi Awal Repo

Struktur penting yang sudah ada:

```text
.
├── main.tex
├── buku.docx
├── references.bib
├── README.md
├── config/
│   ├── variables.tex
│   ├── packages.tex
│   └── formatting.tex
├── pages/
│   ├── cover.tex
│   ├── halaman_judul.tex
│   ├── pengesahan.tex
│   ├── orisinalitas.tex
│   ├── hak_cipta.tex
│   ├── abstrak.tex
│   ├── abstract.tex
│   ├── kata_pengantar.tex
│   └── lampiran.tex
└── chapters/
    ├── bab1.tex
    ├── bab2.tex
    ├── bab3.tex
    ├── bab4.tex
    └── bab5.tex
```

Catatan awal:

- File utama kompilasi adalah `main.tex`.
- Isi utama laporan berada di `chapters/bab1.tex` sampai `chapters/bab5.tex`.
- Halaman awal seperti abstrak, abstract, kata pengantar, dan lampiran berada di folder `pages/`.
- Data identitas dokumen berada di `config/variables.tex`.
- `buku.docx` saat ini berada di root repo.
- Pemeriksaan awal menunjukkan DOCX memiliki 120 file gambar di dalam `word/media/`.

## Prinsip Implementasi

- Jangan compile file selain `main.tex`.
- Jangan mengubah aturan format utama di `config/formatting.tex` kecuali benar-benar diperlukan.
- Jangan hardcode nama mahasiswa, NRP, judul, dosen, NIP, dan data identitas lain di file `pages/` atau `chapters/`; gunakan `config/variables.tex`.
- Jangan langsung menimpa semua file tanpa backup atau review hasil konversi.
- Gunakan hasil konversi otomatis hanya sebagai draft. Tetap lakukan pembersihan LaTeX manual.
- Setiap gambar yang dimasukkan harus memiliki `\caption{}` dan `\label{}` jika memang merupakan gambar bernomor dalam isi buku.
- Setiap gambar yang tampil di isi bab harus dirujuk dari paragraf, misalnya `Gambar~\ref{fig:nama-label}`.

## Estimasi Total

Estimasi untuk programmer junior: 16 sampai 24 jam kerja.

Estimasi untuk AI model murah dengan review bertahap: 20 sampai 32 jam kerja ekuivalen, karena perlu validasi manual lebih sering.

Estimasi dapat bertambah jika:

- Struktur heading di DOCX tidak konsisten.
- Banyak tabel kompleks.
- Banyak equation atau simbol matematika.
- Caption gambar di DOCX tidak terbaca otomatis.
- Referensi pustaka belum tersedia dalam format BibTeX.

## Tahapan Implementasi

### Tahap 1 - Pelajari Struktur File Repo

Estimasi: 45 menit sampai 1 jam.

Yang harus dilakukan:

1. Baca `README.md` untuk memahami cara pakai template.
2. Baca `main.tex` untuk melihat urutan input file.
3. Baca `config/variables.tex` untuk mengetahui data identitas yang harus diisi.
4. Baca `config/packages.tex` untuk memastikan package yang tersedia, terutama `graphicx`, `float`, `caption`, `tabularray`, `natbib`, dan `hyperref`.
5. Baca semua file di `chapters/` untuk memahami struktur bab yang disediakan template.
6. Baca file penting di `pages/`, minimal:
   - `pages/abstrak.tex`
   - `pages/abstract.tex`
   - `pages/kata_pengantar.tex`
   - `pages/lampiran.tex`

Output tahap ini:

- Catatan struktur file yang akan diedit.
- Daftar file target yang akan menerima konten dari DOCX.
- Keputusan awal apakah gambar akan disimpan di root, `figures/`, atau `assets/`.

Rekomendasi keputusan:

- Buat folder baru `figures/docx/` untuk gambar hasil ekstraksi.
- Gunakan path eksplisit di LaTeX, misalnya:

```latex
\includegraphics[width=0.8\textwidth]{figures/docx/bab3-gambar-01-desain-sistem.png}
```

Dengan cara ini tidak perlu mengubah `\graphicspath`.

### Tahap 2 - Pelajari Isi `buku.docx`

Estimasi: 2 sampai 4 jam.

Yang harus dilakukan:

1. Buka atau ekstrak struktur DOCX untuk memahami isi dokumen.
2. Buat daftar bagian utama:
   - halaman judul atau cover
   - abstrak Bahasa Indonesia
   - abstract Bahasa Inggris
   - kata pengantar
   - daftar isi
   - Bab 1 sampai Bab 5
   - daftar pustaka
   - lampiran
3. Identifikasi heading DOCX dan cocokkan dengan struktur template:
   - `BAB 1 PENDAHULUAN` -> `chapters/bab1.tex`
   - `BAB 2 KAJIAN PUSTAKA` -> `chapters/bab2.tex`
   - `BAB 3 DESAIN SISTEM` -> `chapters/bab3.tex`
   - `BAB 4 EKSPERIMEN DAN ANALISIS` -> `chapters/bab4.tex`
   - `BAB 5 PENUTUP` -> `chapters/bab5.tex`
4. Identifikasi semua elemen khusus:
   - gambar
   - tabel
   - equation
   - daftar bernomor
   - bullet list
   - footnote jika ada
   - hyperlink jika ada
   - sitasi dan daftar pustaka
5. Buat mapping kasar dari DOCX ke file LaTeX.

Perintah bantu yang dapat dipakai:

```bash
unzip -l buku.docx
unzip -l buku.docx "word/media/*"
```

Jika `pandoc` tersedia, buat draft teks untuk dianalisis:

```bash
mkdir -p build/docx-analysis
pandoc buku.docx -t markdown --extract-media=build/docx-analysis/media -o build/docx-analysis/buku.md
```

Output tahap ini:

- File kerja sementara `build/docx-analysis/buku.md` jika memakai Pandoc.
- Catatan mapping konten DOCX ke file template.
- Daftar gambar dan posisi kemunculannya.
- Daftar tabel dan posisi kemunculannya.
- Daftar referensi yang perlu dipindahkan ke `references.bib`.

### Tahap 3 - Ekstrak Semua Gambar dari DOCX

Estimasi: 1 sampai 2 jam.

Yang harus dilakukan:

1. Buat folder penyimpanan gambar:

```bash
mkdir -p figures/docx
```

2. Ekstrak semua gambar dari DOCX:

```bash
unzip -j buku.docx "word/media/*" -d figures/docx
```

3. Hitung jumlah gambar hasil ekstraksi dan cocokkan dengan jumlah gambar di DOCX.
4. Buka beberapa gambar secara acak untuk memastikan file tidak rusak.
5. Buat file inventaris gambar, misalnya `figures/docx/image-map.md` atau `build/docx-analysis/image-map.csv`.

Isi minimal inventaris gambar:

```text
No, File Asli, File Baru, Bab, Section, Caption, Label, Status
1, image1.png, bab1-gambar-01-nama-singkat.png, Bab 1, LATAR BELAKANG, ..., fig:bab1-nama-singkat, mapped
```

Rekomendasi penamaan:

```text
figures/docx/bab1-gambar-01-nama-singkat.png
figures/docx/bab2-gambar-01-nama-singkat.png
figures/docx/bab3-gambar-01-nama-singkat.png
```

Aturan penamaan:

- Gunakan huruf kecil.
- Gunakan tanda hubung.
- Jangan gunakan spasi.
- Jangan gunakan karakter khusus.
- Nama harus menjelaskan isi gambar secara singkat.

Output tahap ini:

- Semua gambar DOCX tersimpan di `figures/docx/`.
- Daftar mapping gambar tersedia.
- Jumlah gambar hasil ekstraksi sudah cocok dengan DOCX.

### Tahap 4 - Konversi DOCX ke Draft LaTeX

Estimasi: 2 sampai 4 jam.

Yang harus dilakukan:

1. Jalankan konversi awal dari DOCX ke LaTeX jika `pandoc` tersedia:

```bash
mkdir -p build/docx-convert
pandoc buku.docx -t latex --extract-media=build/docx-convert/media -o build/docx-convert/buku_raw.tex
```

2. Jangan langsung mengganti file template dengan hasil `buku_raw.tex`.
3. Baca `build/docx-convert/buku_raw.tex` dan bersihkan hal berikut:
   - heading yang tidak sesuai format template
   - style Word yang ikut terbawa
   - path gambar otomatis yang berantakan
   - caption gambar yang tidak sesuai
   - tabel yang terlalu kompleks
   - karakter khusus LaTeX yang belum escape
   - sitasi yang belum menjadi `\cite{}`
4. Jika Pandoc tidak tersedia, lakukan konversi manual:
   - salin teks per bagian dari DOCX
   - ubah heading menjadi `\chapter{}`, `\section{}`, dan `\subsection{}`
   - ubah list menjadi `enumerate` atau `itemize`
   - ubah tabel menjadi `tblr`
   - ubah gambar menjadi environment `figure`

Output tahap ini:

- Draft LaTeX mentah tersedia.
- Semua bagian utama DOCX sudah bisa dipetakan ke file template.
- Daftar masalah konversi dicatat sebelum integrasi.

### Tahap 5 - Masukkan Konten ke Template

Estimasi: 4 sampai 7 jam.

Yang harus dilakukan:

1. Update `config/variables.tex` berdasarkan data identitas dari DOCX:
   - nama mahasiswa
   - NRP
   - judul PA
   - nama pembimbing
   - nama penguji jika ada
   - program studi
   - tahun kelulusan
   - tanggal sidang jika tersedia
2. Masukkan abstrak Bahasa Indonesia ke `pages/abstrak.tex`.
3. Masukkan abstract Bahasa Inggris ke `pages/abstract.tex`.
4. Masukkan kata pengantar ke `pages/kata_pengantar.tex`.
5. Masukkan isi Bab 1 ke `chapters/bab1.tex`.
6. Masukkan isi Bab 2 ke `chapters/bab2.tex`.
7. Masukkan isi Bab 3 ke `chapters/bab3.tex`.
8. Masukkan isi Bab 4 ke `chapters/bab4.tex`.
9. Masukkan isi Bab 5 ke `chapters/bab5.tex`.
10. Masukkan lampiran ke `pages/lampiran.tex` jika DOCX memiliki lampiran.
11. Masukkan daftar pustaka ke `references.bib`.

Aturan teknis saat memasukkan konten:

- Pertahankan `\chapter{}` bawaan tiap file bab.
- Gunakan `\section{}` untuk subbab utama.
- Gunakan `\subsection{}` dan `\subsubsection{}` sesuai kebutuhan.
- Untuk istilah asing, gunakan `\textit{}` jika memang diperlukan.
- Untuk kutipan tidak langsung, gunakan `\cite{key}`.
- Untuk kutipan langsung panjang, gunakan environment `kutipanpanjang` yang sudah tersedia.
- Untuk tabel, prioritaskan `tblr` dari package `tabularray`.

Contoh tabel:

```latex
\begin{table}[H]
  \centering
  \caption{Judul tabel}
  \label{tab:judul-tabel}
  \begin{tblr}{colspec={c c c}}
    Kolom 1 & Kolom 2 & Kolom 3 \\
    Data 1  & Data 2  & Data 3  \\
  \end{tblr}
\end{table}
```

Output tahap ini:

- Konten DOCX sudah masuk ke file template.
- Placeholder bawaan template sudah diganti dengan isi sebenarnya.
- Struktur bab tetap mengikuti template PENS.

### Tahap 6 - Masukkan dan Rapikan Gambar

Estimasi: 3 sampai 5 jam.

Yang harus dilakukan:

1. Gunakan inventaris gambar dari Tahap 3.
2. Cocokkan setiap gambar dengan posisi kemunculannya di DOCX.
3. Rename gambar agar mudah dipahami.
4. Masukkan gambar ke file bab yang sesuai.
5. Tambahkan caption dan label.
6. Tambahkan sumber gambar jika gambar berasal dari sumber eksternal.
7. Pastikan setiap gambar yang penting dirujuk dalam paragraf.
8. Gunakan ukuran gambar yang wajar:
   - diagram lebar: `width=0.9\textwidth`
   - gambar sedang: `width=0.75\textwidth`
   - gambar kecil: `width=0.5\textwidth`
9. Setelah semua gambar masuk, cari semua `\includegraphics` dan pastikan file gambar benar-benar ada.

Contoh format gambar:

```latex
\begin{figure}[H]
  \centering
  \includegraphics[width=0.8\textwidth]{figures/docx/bab3-gambar-01-desain-sistem.png}
  \caption{Desain sistem yang diusulkan}
  \label{fig:bab3-desain-sistem}
\end{figure}
```

Jika ada sumber:

```latex
\begin{figure}[H]
  \centering
  \includegraphics[width=0.8\textwidth]{figures/docx/bab2-gambar-01-arsitektur.png}

  \vspace{4pt}
  {\fontsize{12}{15}\selectfont\itshape Sumber: Nama sumber atau URL\par}

  \caption{Arsitektur sistem}
  \label{fig:bab2-arsitektur-sistem}
\end{figure}
```

Output tahap ini:

- Semua gambar dari DOCX sudah diekstrak.
- Gambar yang relevan sudah dimasukkan ke template.
- Caption, label, dan rujukan gambar sudah rapi.
- Tidak ada path gambar yang rusak.

### Tahap 7 - Rapikan Referensi, Sitasi, Tabel, dan Equation

Estimasi: 2 sampai 4 jam.

Yang harus dilakukan:

1. Pindahkan daftar pustaka dari DOCX ke `references.bib`.
2. Buat citation key yang konsisten, misalnya:

```text
namaBelakangTahunTopik
```

Contoh:

```bibtex
@article{saadah2024deteksi,
  author  = {Saadah, Umi and Karlita, Tita},
  title   = {Judul Artikel},
  journal = {Nama Jurnal},
  year    = {2024}
}
```

3. Ganti sitasi manual seperti `[1]` atau `(Nama, 2024)` menjadi `\cite{key}` jika memungkinkan.
4. Rapikan tabel agar memakai `tblr`.
5. Rapikan equation agar memakai environment `equation` jika perlu diberi nomor.
6. Beri `\label{}` pada equation yang dirujuk.
7. Pastikan daftar gambar dan daftar tabel otomatis terisi dari caption.

Output tahap ini:

- `references.bib` berisi referensi yang dibutuhkan.
- Sitasi di teks memakai `\cite{}`.
- Tabel dan equation valid di LaTeX.

### Tahap 8 - Compile dan Perbaiki Error

Estimasi: 1.5 sampai 3 jam.

Yang harus dilakukan:

1. Jalankan kompilasi sesuai urutan template:

```bash
pdflatex main.tex
bibtex main
pdflatex main.tex
pdflatex main.tex
```

2. Jika gagal, baca error pertama di log, perbaiki, lalu ulangi.
3. Tangani masalah umum:
   - karakter khusus belum di-escape: `&`, `%`, `$`, `_`, `#`
   - gambar tidak ditemukan
   - label duplikat
   - citation key tidak ditemukan
   - environment belum ditutup
   - tabel terlalu lebar
4. Setelah berhasil compile, cek warning penting:
   - `undefined references`
   - `citation undefined`
   - `overfull hbox`
   - `file not found`

Output tahap ini:

- `main.pdf` berhasil dibuat.
- Tidak ada error kompilasi.
- Warning penting sudah diperbaiki atau dicatat jika tidak kritis.

### Tahap 9 - QA Visual dan Perbandingan dengan DOCX

Estimasi: 2 sampai 4 jam.

Yang harus dilakukan:

1. Bandingkan hasil `main.pdf` dengan `buku.docx`.
2. Cek urutan konten:
   - halaman awal
   - daftar isi
   - daftar gambar
   - daftar tabel
   - Bab 1 sampai Bab 5
   - daftar pustaka
   - lampiran
3. Cek semua gambar:
   - gambar muncul
   - ukuran tidak terlalu kecil atau terlalu besar
   - caption sesuai
   - nomor gambar sesuai bab
   - gambar berada dekat dengan pembahasan
4. Cek tabel:
   - tidak melewati margin
   - caption benar
   - nomor tabel sesuai bab
5. Cek sitasi dan daftar pustaka:
   - semua `\cite{}` muncul di daftar pustaka
   - tidak ada tanda tanya `?`
6. Cek aturan template:
   - margin
   - font
   - spasi
   - penomoran halaman
   - urutan halaman prelim

Output tahap ini:

- PDF final sudah sesuai konten DOCX.
- Daftar perbedaan yang masih perlu keputusan manual sudah dicatat.

## Flowchart Implementasi

```mermaid
flowchart TD
    A[Mulai] --> B[Pelajari struktur repo]
    B --> C[Pelajari main.tex, config, pages, chapters]
    C --> D[Analisis isi buku.docx]
    D --> E[Identifikasi bab, halaman awal, tabel, referensi, gambar]
    E --> F[Ekstrak semua gambar dari DOCX]
    F --> G[Buat inventaris dan mapping gambar]
    G --> H[Konversi DOCX ke draft LaTeX]
    H --> I[Bersihkan hasil konversi]
    I --> J[Masukkan konten ke template]
    J --> K[Masukkan gambar ke bab yang sesuai]
    K --> L[Rapikan caption, label, sitasi, tabel, equation]
    L --> M[Compile main.tex]
    M --> N{Ada error atau warning penting?}
    N -- Ya --> O[Perbaiki file terkait]
    O --> M
    N -- Tidak --> P[QA visual PDF vs DOCX]
    P --> Q{Konten sudah sesuai?}
    Q -- Belum --> R[Catat dan perbaiki selisih]
    R --> M
    Q -- Sudah --> S[Selesai]
```

## Checklist Implementasi

- [ ] Struktur repo sudah dipahami.
- [ ] `buku.docx` sudah dianalisis.
- [ ] Mapping DOCX ke file template sudah dibuat.
- [ ] Semua gambar sudah diekstrak.
- [ ] Inventaris gambar sudah dibuat.
- [ ] Draft LaTeX hasil konversi sudah dibuat atau konten sudah disalin manual.
- [ ] `config/variables.tex` sudah diperbarui.
- [ ] `pages/abstrak.tex` sudah diisi.
- [ ] `pages/abstract.tex` sudah diisi.
- [ ] `pages/kata_pengantar.tex` sudah diisi.
- [ ] `chapters/bab1.tex` sudah diisi.
- [ ] `chapters/bab2.tex` sudah diisi.
- [ ] `chapters/bab3.tex` sudah diisi.
- [ ] `chapters/bab4.tex` sudah diisi.
- [ ] `chapters/bab5.tex` sudah diisi.
- [ ] `pages/lampiran.tex` sudah diisi jika diperlukan.
- [ ] `references.bib` sudah diperbarui.
- [ ] Semua gambar yang dibutuhkan sudah masuk ke LaTeX.
- [ ] Semua gambar memiliki caption dan label.
- [ ] Semua gambar penting sudah dirujuk dari paragraf.
- [ ] Semua tabel sudah rapi.
- [ ] Semua equation sudah valid.
- [ ] `pdflatex main.tex` berhasil.
- [ ] `bibtex main` berhasil.
- [ ] Kompilasi final berhasil.
- [ ] `main.pdf` sudah dibandingkan dengan `buku.docx`.

## Kriteria Selesai

Implementasi dianggap selesai jika:

- `main.pdf` berhasil dibuat dari `main.tex`.
- Konten utama dari `buku.docx` sudah masuk ke template.
- Gambar dari `buku.docx` sudah diekstrak dan gambar yang relevan sudah ditempatkan di posisi yang benar.
- Daftar isi, daftar gambar, daftar tabel, sitasi, dan daftar pustaka muncul dengan benar.
- Tidak ada error LaTeX.
- Tidak ada gambar yang hilang.
- Tidak ada placeholder template yang tertinggal di bagian yang seharusnya diganti.
- Struktur template PENS tetap dipertahankan.

## Risiko dan Mitigasi

| Risiko | Dampak | Mitigasi |
| --- | --- | --- |
| Heading DOCX tidak konsisten | Konten masuk ke bab yang salah | Buat mapping manual sebelum integrasi |
| Gambar tidak punya caption jelas | Sulit membuat label dan daftar gambar | Cocokkan posisi gambar dengan paragraf sekitar |
| Jumlah gambar banyak | Proses mapping lama | Buat inventaris gambar dan kerjakan per bab |
| Tabel dari Word kompleks | LaTeX error atau tabel melewati margin | Konversi ulang tabel menjadi `tblr` sederhana |
| Sitasi masih manual | Daftar pustaka tidak otomatis | Pindahkan referensi ke `references.bib` dan pakai `\cite{}` |
| Karakter khusus LaTeX belum aman | Kompilasi gagal | Escape karakter `&`, `%`, `$`, `_`, `#` |
| Hasil Pandoc terlalu kotor | Banyak syntax tidak sesuai template | Gunakan Pandoc hanya sebagai draft, bukan hasil final |

## Rekomendasi Urutan Commit

Jika implementasi dilakukan dengan Git, gunakan commit kecil:

1. `docs: add docx migration planning`
2. `chore: extract docx images`
3. `chore: add image mapping inventory`
4. `feat: migrate front matter from docx`
5. `feat: migrate chapters from docx`
6. `feat: add migrated figures`
7. `feat: migrate references`
8. `fix: resolve latex compile issues`
9. `docs: finalize migration qa notes`

## Catatan untuk Implementer

- Kerjakan per bab, jangan semua sekaligus.
- Setelah satu bab selesai dimasukkan, compile untuk menangkap error lebih cepat.
- Jangan menghapus contoh template sebelum konten pengganti sudah siap.
- Jika ada bagian DOCX yang ambigu, tulis catatan di komentar LaTeX seperti:

```latex
% TODO: Caption gambar ini perlu diverifikasi dengan dokumen asli.
```

- Jika ada gambar yang diekstrak tetapi tidak ditemukan posisinya di teks, jangan langsung dibuang. Simpan di folder `figures/docx/unused/` atau tandai statusnya sebagai `unmapped` di inventaris gambar.
