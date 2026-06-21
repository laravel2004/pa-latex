# Issue: Penyusunan Struktur Bab 5 ke Template LaTeX PENS

## Tujuan

Menyusun rencana implementasi untuk memindahkan struktur Bab 5 dari PDF acuan `3122500001_Ade Hafis Rabbani_Buku PA.pdf` ke template LaTeX yang sudah ada di repo ini. Yang diambil hanya strukturnya, sedangkan isi tetap menggunakan konteks yang sudah ada di template dan tidak menyalin isi PDF secara mentah.

Target dokumen ini adalah menjadi panduan kerja yang cukup rinci agar bisa dikerjakan oleh programmer junior atau AI model yang lebih murah secara bertahap, aman, dan mudah diverifikasi.

## Referensi Utama

1. PDF acuan: `3122500001_Ade Hafis Rabbani_Buku PA.pdf`
2. File target utama: `chapters/bab5.tex`
3. Template PENS yang sudah ada di repo: file-file pada `main.tex`, `config/`, `pages/`, dan `chapters/`

## Struktur Bab 5 dari PDF Acuan

Berdasarkan Bab 5 pada PDF acuan, struktur yang perlu ditiru adalah:

- `BAB 5 PENUTUP`
- `5.1 KESIMPULAN`
- `5.2 SARAN`

Catatan penting:

- Yang diambil adalah susunan bab dan subbabnya, bukan isi narasi PDF.
- Isi tetap harus disesuaikan dengan konteks laporan yang sudah ada di template.
- Jika ada perbedaan gaya penulisan, gunakan gaya template yang konsisten.

## Ruang Lingkup Implementasi

Yang harus dikerjakan:

- Menyesuaikan struktur `chapters/bab5.tex` agar mengikuti pola Bab 5 dari PDF acuan.
- Menyusun isi `5.1 Kesimpulan` dan `5.2 Saran` dengan konteks yang sudah ada di dokumen template.
- Menjaga format LaTeX tetap sesuai aturan template PENS.
- Memastikan hasil kompilasi tetap bersih dan konsisten dengan bab lain.

Yang tidak boleh dikerjakan:

- Jangan menyalin isi Bab 5 PDF mentah-mentah.
- Jangan mengubah struktur besar template di luar kebutuhan Bab 5.
- Jangan memindahkan isi ke bab lain jika tidak diperlukan.
- Jangan menambahkan format yang berbeda dari gaya bab lain.

## Tahapan Implementasi

### Tahap 1 - Pahami konteks dokumen yang sudah ada

Estimasi waktu: 30 menit sampai 1 jam.

Langkah yang harus dilakukan:

1. Baca `main.tex` untuk memahami urutan file yang di-include.
2. Baca `chapters/bab1.tex` sampai `chapters/bab4.tex` untuk memahami gaya penulisan, panjang subbab, dan pola struktur yang sudah konsisten.
3. Baca `chapters/bab5.tex` untuk melihat placeholder atau isi sementara yang sudah ada.
4. Identifikasi apakah Bab 5 saat ini hanya berisi draft awal, placeholder, atau isi yang perlu dirapikan.
5. Catat bagian mana yang harus dipertahankan, bagian mana yang harus diganti, dan bagian mana yang hanya perlu dirapikan.

Output tahap ini:

- Ringkasan struktur bab yang sudah ada.
- Daftar bagian Bab 5 yang harus diubah.
- Keputusan format akhir untuk `chapters/bab5.tex`.

### Tahap 2 - Ambil struktur Bab 5 dari PDF acuan

Estimasi waktu: 30 menit sampai 1 jam.

Langkah yang harus dilakukan:

1. Buka PDF acuan dan fokus pada Bab 5.
2. Catat heading utama Bab 5 dan subbagiannya.
3. Verifikasi bahwa struktur yang diambil memang hanya:
   - `5.1 Kesimpulan`
   - `5.2 Saran`
4. Pastikan tidak ada subbab tambahan yang perlu dipindahkan ke template.
5. Susun mapping langsung antara struktur PDF dan file target `chapters/bab5.tex`.

Output tahap ini:

- Daftar struktur Bab 5 final.
- Mapping struktur ke file LaTeX target.
- Catatan jika ada bagian yang perlu disederhanakan atau digabung.

### Tahap 3 - Rancang isi Bab 5 dengan konteks yang sudah ada

Estimasi waktu: 1 sampai 2 jam.

Langkah yang harus dilakukan:

1. Tinjau konteks laporan yang sudah ada di bab sebelumnya agar kesimpulan tidak bertabrakan dengan isi bab lain.
2. Tulis poin kesimpulan yang merangkum hasil utama dari laporan yang sudah ada di template.
3. Tulis poin saran yang relevan dengan pengembangan lanjutan dari konteks laporan tersebut.
4. Pastikan kesimpulan dan saran disusun sebagai isi asli baru, bukan salinan dari PDF.
5. Jika diperlukan, buat daftar poin singkat terlebih dahulu sebelum dituangkan ke paragraf final.

Output tahap ini:

- Draft isi `5.1 Kesimpulan`.
- Draft isi `5.2 Saran`.
- Catatan perbandingan terhadap konteks bab sebelumnya.

### Tahap 4 - Implementasi ke `chapters/bab5.tex`

Estimasi waktu: 1 sampai 1.5 jam.

Langkah yang harus dilakukan:

1. Rapikan `\\chapter{}` agar sesuai dengan pola bab penutup yang dipakai template.
2. Pastikan `5.1` dan `5.2` ditulis memakai struktur `\section{}` atau format yang sudah dipakai di repo.
3. Tulis isi kesimpulan dan saran sesuai draft konteks yang sudah disiapkan.
4. Gunakan bahasa yang konsisten dengan bab lain.
5. Hindari kalimat yang terlalu umum atau terlalu mirip dengan PDF acuan.
6. Cek kembali apakah ada typo, spasi ganda, atau karakter yang perlu di-escape.

Output tahap ini:

- `chapters/bab5.tex` sudah berisi struktur final.
- Tidak ada placeholder yang tersisa di Bab 5.

### Tahap 5 - Validasi struktur dan konsistensi template

Estimasi waktu: 1 sampai 2 jam.

Langkah yang harus dilakukan:

1. Baca ulang `chapters/bab5.tex` untuk memastikan heading sudah benar.
2. Pastikan Bab 5 tidak merusak urutan isi template.
3. Compile `main.tex` untuk memeriksa error LaTeX.
4. Periksa output PDF untuk memastikan Bab 5 tampil rapi.
5. Bandingkan struktur Bab 5 di PDF hasil compile dengan struktur Bab 5 pada PDF acuan.
6. Jika ada perbedaan format yang tidak diinginkan, perbaiki pada file target.

Output tahap ini:

- Hasil compile berhasil.
- Bab 5 tampil sesuai struktur yang diinginkan.
- Daftar perbaikan jika masih ada perbedaan visual.

## Rincian Pekerjaan yang Harus Dilakukan

Agar bisa dikerjakan oleh programmer junior atau AI model murah, implementasi sebaiknya dibagi menjadi tugas kecil seperti berikut:

1. **Audit struktur awal**
   - Baca file yang relevan.
   - Catat pola penulisan yang dipakai bab lain.
   - Identifikasi isi Bab 5 yang akan diganti.

2. **Ekstraksi struktur PDF**
   - Ambil hanya heading Bab 5 dari PDF.
   - Simpan hasil struktur dalam catatan kerja.
   - Jangan salin teks PDF secara utuh.

3. **Penyusunan konten baru**
   - Buat kesimpulan yang sesuai konteks laporan.
   - Buat saran yang realistis dan relevan.
   - Jaga agar isi tetap ringkas, formal, dan konsisten.

4. **Penulisan LaTeX**
   - Masukkan konten ke `chapters/bab5.tex`.
   - Ikuti gaya heading bab lain.
   - Rapikan paragraf dan tanda baca.

5. **Validasi dan perbaikan**
   - Compile dokumen.
   - Cek error, warning, dan tampilan output.
   - Perbaiki jika ada masalah format atau struktur.

## Estimasi Waktu Total

Estimasi untuk 1 programmer junior:

- Total waktu: 4 sampai 7 jam

Estimasi untuk 1 AI model yang lebih murah dengan review bertahap:

- Total waktu ekuivalen: 5 sampai 9 jam

Faktor yang dapat menambah waktu:

- Konteks bab sebelumnya belum konsisten.
- Ada perbedaan gaya penulisan antar bab.
- Struktur template ternyata berbeda dari yang diperkirakan.
- Ada error LaTeX saat compile.

## Flowchart Implementasi

```mermaid
flowchart TD
    A[Mulai] --> B[Baca template dan bab lain]
    B --> C[Baca bab 5 pada PDF acuan]
    C --> D[Ambil struktur: 5.1 dan 5.2]
    D --> E[Susun mapping ke chapters/bab5.tex]
    E --> F[Rancang isi baru sesuai konteks template]
    F --> G[Tulis isi ke bab5.tex]
    G --> H[Periksa format LaTeX dan konsistensi]
    H --> I[Compile main.tex]
    I --> J{Ada error atau layout rusak?}
    J -- Ya --> K[Perbaiki bab5.tex]
    K --> I
    J -- Tidak --> L[Review PDF hasil compile]
    L --> M{Struktur dan isi sudah sesuai?}
    M -- Belum --> N[Revisi teks atau format]
    N --> I
    M -- Sudah --> O[Selesai]
```

## Checklist Implementasi

- [ ] Struktur Bab 5 dari PDF acuan sudah diidentifikasi.
- [ ] Struktur final `5.1 Kesimpulan` dan `5.2 Saran` sudah dipetakan.
- [ ] Isi Bab 5 sudah disusun dengan konteks yang sudah ada.
- [ ] `chapters/bab5.tex` sudah diperbarui.
- [ ] Tidak ada teks yang menyalin PDF secara mentah.
- [ ] Kompilasi `main.tex` berhasil.
- [ ] Tampilan Bab 5 sudah sesuai template.
- [ ] Tidak ada placeholder yang tertinggal.

## Kriteria Selesai

Implementasi dianggap selesai jika:

- Struktur Bab 5 di `chapters/bab5.tex` mengikuti PDF acuan.
- Isi tetap memakai konteks laporan yang sudah ada.
- Format LaTeX tetap konsisten dengan template PENS.
- Dokumen berhasil dikompilasi tanpa error.
- Bab 5 terlihat rapi dan mudah dipahami saat dibaca di PDF hasil akhir.

## Catatan untuk Implementer

- Kerjakan satu subbab per langkah agar mudah direview.
- Jika ragu terhadap isi, prioritaskan konsistensi dengan bab sebelumnya.
- Jika ada kalimat yang terasa terlalu mirip dengan PDF, tulis ulang dengan kata-kata baru.
- Simpan perubahan kecil dan lakukan compile setelah Bab 5 selesai agar error cepat ditemukan.

