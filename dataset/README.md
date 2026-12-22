# Dataset pencarian PPDBM Minsatama

Dataset lokal ini memuat **48 entri FAQ/jawaban**, **65 kueri uji**, dan **63 pasangan relevansi**. Kueri terdiri dari 10 kata kunci, 52 parafrasa, dan 3 pertanyaan luar cakupan. Semua 62 kueri dalam cakupan memiliki label jawaban; tiga kueri luar cakupan diuji untuk memastikan sistem memberi rujukan bantuan.

- `data.csv`: ID, judul, isi jawaban, kategori, sumber, periode, status informasi, dan padanan redaksi kueri.
- `queries.csv`: pertanyaan uji wali murid, termasuk pertanyaan yang disusun dari 25 topik klarifikasi pengelola.
- `relevance-judgments.csv`: pasangan kueri dan jawaban relevan; lebih dari satu dokumen boleh relevan untuk satu kueri.
- Berkas CSV memakai UTF-8.

## Sumber dan status

Entri dengan status **Konfirmasi pengelola — target periode** bersumber dari klarifikasi pengelola PPDBM dalam sesi kerja ini dan berlaku untuk target **Tahun Ajaran 2027/2028**. Informasi jadwal yang belum diputuskan tetap dinyatakan belum ditentukan. Tautan website sekolah adalah [min1kotamadiun.sch.id](https://min1kotamadiun.sch.id/); portal PPDBM yang akan diumumkan adalah [ppdbm.min1kotamadiun.sch.id](https://ppdbm.min1kotamadiun.sch.id/) setelah resmi dirilis.

**Perbedaan sumber yang perlu dicatat:** manual project PPDBM yang tersedia saat ini menyebut lima dokumen wajib dan satu dokumen opsional serta contoh batas 5 MB. Klarifikasi pengelola untuk TA 2027/2028 menyebut KK, akta kelahiran, KTP/KTM, dan batas 5 MB/25 MB menurut kategori. Dataset UAS mengikuti klarifikasi periode 2027/2028, bukan menganggap manual implementasi lama sudah diperbarui. Pastikan manual dan aplikasi PPDBM diselaraskan sebelum portal dirilis.

Korpus tidak memuat identitas calon murid, dokumen pribadi, kredensial, OTP, atau tautan undangan individual. Kueri merupakan contoh pengujian, bukan percakapan wali murid yang diklaim telah dikumpulkan.
