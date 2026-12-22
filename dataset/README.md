# Dataset pencarian PPDBM Minsatama

Korpus berisi **20 entri** dalam bahasa Indonesia dengan tiga entri yang diringkas dari sumber publik dan 17 entri berlabel simulasi. Setiap entri membahas satu kebutuhan informasi wali murid. Contoh D015 membahas kode OTP yang belum masuk pada skenario latihan.

- **data.csv** memuat ID unik, judul, isi, kategori, sumber, periode, dan status publik atau simulasi.
- **queries.csv** memuat 15 kueri sintetis. Kelompok kata kunci, parafrasa, dan luar cakupan masing-masing berisi lima kueri.
- **relevance-judgments.csv** memuat satu baris untuk tiap pasangan kueri dan dokumen yang langsung memenuhi kebutuhan informasi. Label ditentukan dengan membaca korpus sebelum baseline dijalankan. Kueri luar cakupan tidak diberi pasangan relevan.
- Seluruh berkas CSV menggunakan UTF-8 dan disiapkan untuk dibaca program lokal.

## Sumber

- Ketujuh tema FAQ berasal dari kode halaman publik proyek PPDBM. Tautan portal dicatat sebagai rujukan asal. Ringkasan FAQ berstatus simulasi karena kesiapan publikasi dan aturan periode aktif belum dikonfirmasi. [Portal PPDBM](https://ppdb.min1kotamadiun.sch.id/#faq)
- Informasi lokasi, pengumuman, dan layanan diringkas dari situs resmi. [Situs madrasah](https://min1kotamadiun.sch.id/) · [Halaman PTSP](https://min1kotamadiun.sch.id/fasilitas/ptsp-min-1-kota-madiun/)
- Pengumuman 2025/2026 dipakai untuk mengenali tema alur dan berkas. Tanggal dan persyaratan historis tidak dimasukkan sebagai ketentuan periode aktif. [Arsip pengumuman 2025/2026](https://min1kotamadiun.sch.id/pengumuman/penerimaan-peserta-didik-baru-tahun-pelajaran-2025-2026/)
- Contoh OTP, revisi berkas, dan pemulihan akun dibuat untuk demo. Dataset tidak menggunakan data siswa, percakapan WhatsApp, alamat pribadi, atau dokumen pendaftar.
