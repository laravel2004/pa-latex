# Issue: Revisi Subbab 3.3.1 Use Case Diagram dan Alur Implementasi Fitur Dokter/Admin

## Ringkasan

Buat rencana implementasi yang bisa diikuti oleh junior programmer atau AI model yang lebih murah untuk memperbarui bagian `3.3.1 Use Case Diagram` pada Bab 3, sekaligus menyesuaikan gambar `3.10 Use Case Diagram` dan deskripsinya agar cocok dengan alur web yang sudah dijelaskan.

Fokus utama perencanaan ini adalah memastikan struktur sistem, alur login, pembagian menu admin, CRUD data pasien, daftar hasil ekstraksi, detail hasil ekstraksi, dan proses pembuatan hasil ekstraksi dari dashboard dokter yang terhubung ke AI melalui API FastAPI dapat diimplementasikan secara bertahap, jelas, dan minim ambiguitas.

## Konteks Fungsional yang Harus Diikuti

Gunakan alur berikut sebagai acuan kebutuhan sistem:

1. User utama adalah dokter.
2. Dokter login menggunakan email dan password.
3. Jika login berhasil, dokter masuk ke dashboard.
4. Di dalam menu admin terdapat beberapa menu:
   - Dashboard
   - Data Pasien
   - Hasil Ekstraksi
5. Menu `Data Pasien` mendukung pengelolaan data pasien.
6. Menu `Hasil Ekstraksi` terdiri dari:
   - CRUD data pasien yang terkait dengan proses ekstraksi.
   - Show dan list hasil ekstraksi.
7. Di dashboard user/dokter tersedia aksi untuk `create hasil ekstraksi`.
8. Proses create hasil ekstraksi harus dihubungkan dengan AI melalui API FastAPI.

## Target Output dari Pengerjaan Ini

Dokumen ini ditujukan agar implementasi berikut dapat dilakukan dengan runtut:

- Revisi isi `3.3.1 Use Case Diagram` agar sesuai dengan web aktual.
- Revisi gambar `3.10 Use Case Diagram` agar mencerminkan fitur yang benar.
- Revisi deskripsi naratif pada subbab `3.3.1` agar tidak lagi menjelaskan sistem lama.
- Menyusun tahapan implementasi dari sisi fitur, backend, frontend, integrasi API, dan pengujian.
- Menyediakan flowchart agar developer baru lebih mudah memahami alur kerja sistem.

## Ruang Lingkup Perubahan Dokumen

File yang kemungkinan perlu diperbarui:

- `chapters/bab3.tex`
- `figures/` atau folder aset gambar yang digunakan pada Bab 3
- `issue.md` ini sebagai acuan kerja

## Usulan Isi Revisi Subbab 3.3.1

Subbab `3.3.1 Use Case Diagram` perlu menjelaskan bahwa sistem digunakan oleh dokter untuk melakukan autentikasi, melihat dashboard, mengelola data pasien, melihat daftar hasil ekstraksi, membuka detail hasil ekstraksi, dan membuat hasil ekstraksi baru yang akan diproses melalui layanan AI FastAPI.

Deskripsi yang diperbarui sebaiknya memuat poin berikut:

- Aktor utama adalah dokter sebagai pengguna sistem.
- Dokter melakukan login dengan email dan password.
- Setelah login sukses, dokter diarahkan ke dashboard.
- Dashboard menjadi pusat navigasi untuk menu `Dashboard`, `Data Pasien`, dan `Hasil Ekstraksi`.
- Menu `Data Pasien` digunakan untuk CRUD data pasien.
- Menu `Hasil Ekstraksi` digunakan untuk melihat list hasil ekstraksi, membuka detail hasil, dan melakukan pengelolaan data hasil ekstraksi.
- Dokter dapat membuat hasil ekstraksi baru dari dashboard.
- Saat create hasil ekstraksi dilakukan, sistem mengirim data ke FastAPI untuk diproses AI.
- Hasil dari FastAPI disimpan kembali ke sistem dan dapat ditampilkan pada halaman hasil ekstraksi.

## Rencana Tahapan Implementasi

### Tahap 1 - Audit kebutuhan dan struktur Bab 3

Estimasi waktu: 30-45 menit.

Yang harus dilakukan:

1. Buka `chapters/bab3.tex`.
2. Cari bagian `\subsection{Use Case Diagram}`.
3. Identifikasi isi lama yang masih menjelaskan sistem berbeda.
4. Tandai bagian yang perlu diganti agar deskripsinya cocok dengan alur dokter, dashboard, data pasien, hasil ekstraksi, dan integrasi FastAPI.
5. Pastikan penomoran gambar `3.10` tetap konsisten setelah revisi.

Output tahap ini:

- Lokasi revisi di bab 3 sudah jelas.
- Daftar bagian lama yang harus diganti sudah diketahui.

### Tahap 2 - Perbaiki use case diagram

Estimasi waktu: 1-2 jam.

Yang harus dilakukan:

1. Gambar ulang use case agar sesuai alur sistem saat ini.
2. Gunakan satu aktor utama: dokter.
3. Tambahkan use case minimal berikut:
   - Login
   - Akses dashboard
   - Kelola data pasien
   - Lihat list hasil ekstraksi
   - Lihat detail hasil ekstraksi
   - Create hasil ekstraksi
   - Kirim data ke FastAPI
   - Terima hasil AI
4. Hubungkan relasi antar use case dengan benar.
5. Pastikan diagram tidak mencampur komponen internal seperti database sebagai aktor jika memang bukan aktor eksternal.
6. Simpan gambar baru dengan nama yang mudah dikenali.
7. Pastikan resolusi cukup jelas untuk dimasukkan ke laporan.

Catatan desain diagram:

- `Login` harus menjadi pintu masuk sebelum dashboard.
- `Dashboard` menjadi halaman utama setelah autentikasi sukses.
- `Create hasil ekstraksi` idealnya terhubung ke proses `Kirim data ke FastAPI` dan `Terima hasil AI`.
- `Kelola data pasien` dapat dipecah menjadi create, read, update, delete jika gambar ingin lebih detail.
- Jika diagram terlalu penuh, gunakan use case utama saja di gambar dan jelaskan detailnya di deskripsi subbab.

Output tahap ini:

- Gambar use case diagram versi baru tersedia.
- Diagram sudah sesuai dengan fitur web yang akan dibangun.

### Tahap 3 - Revisi deskripsi 3.3.1

Estimasi waktu: 45-60 menit.

Yang harus dilakukan:

1. Tulis ulang paragraf pembuka agar menjelaskan tujuan use case diagram untuk sistem dokter.
2. Jelaskan tiap use case dengan bahasa akademik tetapi tetap mudah dipahami.
3. Pastikan penjelasan menegaskan bahwa sistem berpusat pada login dokter dan pengelolaan data pasien serta hasil ekstraksi.
4. Jangan lagi menyebut service lama, model lama, atau alur yang tidak relevan.
5. Jelaskan bahwa hasil ekstraksi dibuat melalui integrasi API FastAPI.

Struktur narasi yang disarankan:

- Pengantar tentang fungsi use case diagram.
- Penjelasan aktor utama.
- Penjelasan login dan dashboard.
- Penjelasan menu admin.
- Penjelasan data pasien.
- Penjelasan hasil ekstraksi.
- Penjelasan integrasi AI FastAPI pada pembuatan hasil ekstraksi.

Output tahap ini:

- Subbab `3.3.1` memiliki deskripsi baru yang sesuai sistem.
- Penjelasan gambar dan fitur saling konsisten.

### Tahap 4 - Rancang alur implementasi backend

Estimasi waktu: 1-2 jam.

Yang harus dilakukan:

1. Tentukan endpoint autentikasi untuk login email dan password.
2. Tentukan endpoint dashboard yang mengambil ringkasan data yang dibutuhkan tampilan awal.
3. Tentukan endpoint CRUD untuk data pasien.
4. Tentukan endpoint list dan detail hasil ekstraksi.
5. Tentukan endpoint create hasil ekstraksi yang akan memanggil FastAPI.
6. Tentukan format request dan response antara web backend dan FastAPI.
7. Pastikan ada mekanisme penyimpanan hasil dari AI ke database aplikasi utama.
8. Tentukan validasi input dasar agar data yang dikirim ke FastAPI konsisten.

Detail yang perlu disiapkan:

- Skema payload login.
- Skema payload data pasien.
- Skema payload create hasil ekstraksi.
- Skema response dari FastAPI.
- Status sukses/gagal yang jelas untuk frontend.

Output tahap ini:

- Kontrak API backend sudah jelas.
- Integrasi dengan FastAPI tidak ambigu.

### Tahap 5 - Rancang alur implementasi frontend

Estimasi waktu: 1-2 jam.

Yang harus dilakukan:

1. Buat halaman login dokter.
2. Buat redirect ke dashboard setelah login berhasil.
3. Siapkan menu navigasi untuk `Dashboard`, `Data Pasien`, dan `Hasil Ekstraksi`.
4. Buat halaman CRUD data pasien.
5. Buat halaman list hasil ekstraksi.
6. Buat halaman detail/show hasil ekstraksi.
7. Buat tombol atau form untuk `create hasil ekstraksi` dari dashboard.
8. Tampilkan loading state saat request ke FastAPI sedang berjalan.
9. Tampilkan pesan error yang mudah dipahami jika proses AI gagal.

Output tahap ini:

- Struktur UI sudah mendukung alur fitur.
- Pengguna bisa memahami navigasi sistem dengan mudah.

### Tahap 6 - Implementasi integrasi FastAPI

Estimasi waktu: 1-2 jam.

Yang harus dilakukan:

1. Tentukan endpoint FastAPI yang menerima data hasil ekstraksi.
2. Tentukan format komunikasi antara backend utama dan FastAPI.
3. Pastikan data pasien atau data teks yang dikirim sudah bersih dan valid.
4. Simpan hasil AI secara sinkron atau asinkron sesuai desain sistem.
5. Tambahkan mekanisme retry atau fallback sederhana jika API gagal.
6. Dokumentasikan response field yang dihasilkan FastAPI agar mudah dipakai ulang.

Hal yang wajib dipastikan:

- Sistem tahu kapan data sedang diproses AI.
- Sistem tahu kapan hasil AI berhasil disimpan.
- Sistem tahu bagaimana menampilkan hasil jika FastAPI gagal merespons.

Output tahap ini:

- Integrasi AI siap dipakai dari aplikasi utama.

### Tahap 7 - Buat pengujian fitur

Estimasi waktu: 1-1.5 jam.

Yang harus dilakukan:

1. Uji login dengan email dan password valid.
2. Uji login gagal.
3. Uji akses dashboard setelah login sukses.
4. Uji CRUD data pasien.
5. Uji list hasil ekstraksi.
6. Uji detail hasil ekstraksi.
7. Uji create hasil ekstraksi ke FastAPI.
8. Uji skenario FastAPI berhasil.
9. Uji skenario FastAPI gagal.
10. Uji konsistensi data yang disimpan setelah response AI diterima.

Output tahap ini:

- Fitur utama tervalidasi.
- Risiko bug integrasi lebih kecil.

### Tahap 8 - Finalisasi dokumentasi dan gambar

Estimasi waktu: 30-45 menit.

Yang harus dilakukan:

1. Pastikan gambar use case diagram sudah masuk ke dokumen.
2. Periksa caption gambar agar sesuai dengan isi diagram.
3. Pastikan nomor gambar `3.10` konsisten.
4. Rapikan narasi agar tidak berulang.
5. Pastikan istilah yang dipakai konsisten: dokter, dashboard, data pasien, hasil ekstraksi, FastAPI.

Output tahap ini:

- Bab 3 siap direview ulang.
- Dokumen lebih mudah dipahami junior programmer atau AI model murah.

## Estimasi Total Waktu

Estimasi total pengerjaan: **6-10 jam** tergantung apakah diagram dan implementasi backend/frontend dikerjakan sekaligus atau bertahap.

Rincian kasar:

- Audit kebutuhan dan struktur: 30-45 menit
- Perbaikan diagram: 1-2 jam
- Revisi deskripsi: 45-60 menit
- Desain backend: 1-2 jam
- Desain frontend: 1-2 jam
- Integrasi FastAPI: 1-2 jam
- Pengujian: 1-1.5 jam
- Finalisasi dokumen: 30-45 menit

## Flowchart Implementasi

Gunakan alur berikut sebagai panduan pemahaman implementasi.

```mermaid
flowchart TD
    A[Mulai] --> B[Audit Bab 3 dan kebutuhan fitur]
    B --> C[Perbarui Use Case Diagram]
    C --> D[Revisi deskripsi 3.3.1]
    D --> E[Siapkan endpoint backend]
    E --> F[Bangun halaman login]
    F --> G[Bangun dashboard dan navigasi]
    G --> H[Implementasi CRUD data pasien]
    H --> I[Implementasi list dan detail hasil ekstraksi]
    I --> J[Implementasi create hasil ekstraksi]
    J --> K[Integrasi backend ke FastAPI]
    K --> L[Simpan dan tampilkan hasil AI]
    L --> M[Uji login, CRUD, dan integrasi]
    M --> N[Finalisasi dokumen dan gambar]
    N --> O[Selesai]
```

## Checklist Implementasi untuk Junior Programmer / AI Model Murah

- [ ] Update isi `3.3.1 Use Case Diagram` agar sesuai sistem dokter.
- [ ] Gambar ulang `3.10 Use Case Diagram` dengan aktor dokter.
- [ ] Pastikan login email dan password menjadi alur awal.
- [ ] Pastikan dashboard menjadi halaman utama setelah login.
- [ ] Pastikan menu admin mencakup dashboard, data pasien, dan hasil ekstraksi.
- [ ] Pastikan hasil ekstraksi mendukung CRUD data pasien.
- [ ] Pastikan hasil ekstraksi dapat di-list dan di-show.
- [ ] Pastikan create hasil ekstraksi terhubung ke FastAPI.
- [ ] Pastikan hasil AI dapat disimpan dan ditampilkan kembali.
- [ ] Pastikan seluruh narasi dokumen konsisten dengan implementasi web.

## Catatan Penting

- Jangan biarkan use case diagram menjelaskan sistem lama yang tidak sesuai.
- Jangan memasukkan komponen internal sebagai aktor jika bukan pihak eksternal.
- Jangan memisahkan gambar dan narasi; keduanya harus saling mendukung.
- Jika diagram terlalu kompleks, utamakan kejelasan alur utama daripada detail berlebihan.
