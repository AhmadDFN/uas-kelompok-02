# Mini Search Engine

Proyek UAS Kecerdasan Buatan Dasar, **Topik 6 — Pengembangan Mini Search Engine**. Studi kasusnya adalah pencarian informasi PPDBM MIN 1 Kota Madiun menggunakan kueri berbahasa Indonesia. Aplikasi ini mengimplementasikan preprocessing, TF-IDF, Vector Space Model, Cosine Similarity, ranking, dan evaluasi retrieval.

## Identitas kelompok

**KELOMPOK 2 · Kelas 5A**

| No. | Nama Anggota | NIM |
| --- | --- | --- |
| 1 | Ahmad Dany FN | 2605101063L |
| 2 | Anjar Priyo Tri Jatmiko | 2605101065L |
| 3 | Yehoshua Yohan Ary Anando | 2605101068L |

## Studi kasus

**Latar belakang.** Informasi tentang pendaftaran, pilihan program, berkas, dan layanan bantuan tersebar di sejumlah topik. Wali murid perlu mencari informasi dengan redaksi yang beragam.

**Masalah.** Pencarian kata kunci sederhana dapat memunculkan dokumen yang berbagi kata, tetapi tidak menjawab kebutuhan wali murid. Jadwal dan ketentuan juga perlu diberi status agar sistem tidak menyajikan informasi yang belum diputuskan sebagai kepastian.

**Tujuan dan manfaat.** Proyek ini membangun mini search engine Python yang menerima kueri berbahasa Indonesia, mengurutkan FAQ PPDBM berdasarkan kemiripan, dan menampilkan skor serta jalur penelusuran TF-IDF. Sistem menjadi prototipe lokal untuk membantu menemukan informasi dan memperlihatkan penerapan materi Information Retrieval.

TF-IDF memberi bobot lebih tinggi pada kata yang membantu membedakan dokumen. Cosine Similarity membandingkan arah vektor pertanyaan dan dokumen. Kedua metode bisa ditelusuri dari token hingga peringkat, sehingga sesuai untuk pengujian dan perhitungan manual dalam UAS.

**Batasan.** Prototipe ini hanya mencakup informasi PPDBM MIN 1 Kota Madiun dan berjalan lokal. Korpus memuat informasi publik, panduan, serta konfirmasi pengelola khusus target PPDBM Tahun Ajaran 2027/2028. Setiap hasil menampilkan periode dan status sumber. Beberapa ketentuan periode baru berbeda dari manual project saat ini; perbedaan itu dicatat di README dataset. Pencarian leksikal dapat melewatkan sinonim atau pertanyaan yang jauh berbeda redaksinya, dan jawaban tetap dibatasi oleh isi korpus.

## Tampilan aplikasi

Antarmuka berfokus pada proyek UAS **Mini Search Engine**: judul/metode, ukuran korpus dan set uji, masukan kueri, ranking hasil, panel preprocessing/TF-IDF, serta metrik dan visualisasi evaluasi. Gaya visual mengambil palet kertas hangat, hijau tua, dan emas dari [referensi desain Minsatama](https://desain2.ahmaddanyfn.biz.id/), sementara materi halaman menonjolkan metode UAS. Identitas KELOMPOK 2, kelas 5A, dan nama/NIM anggota ditampilkan pada halaman. Catatan sumber tetap ada di dataset, tetapi sumber internal tidak dirender sebagai teks mentah di kartu hasil.

## Dataset

Terdapat **48 dokumen**, **65 kueri uji**, dan **63 pasangan kueri–dokumen relevan**. Korpus mencakup periode 2027/2028, jalur, kapasitas, dokumen, ukuran unggah, alur akun, jadwal yang belum ditentukan, dan bukti pendaftaran. Sumber dan perbedaan terhadap manual project dicatat di README dataset. Setiap dokumen memiliki ID, judul, isi, kategori, sumber, periode, status, dan padanan pertanyaan jika tersedia.

Contoh dokumen dari korpus: `M01` — “Satu akun per anak dan nomor wali untuk saudara kandung” (kategori Akun; status Panduan periode persiapan). [Sumber, skema, dan penyusunan dataset](dataset/README.md)

## Metode

1. Gabungkan judul dan isi dokumen. Ubah huruf menjadi kecil, pecah teks menjadi token huruf atau angka, dan buang kata umum dalam daftar tetap. Pertahankan kata negasi seperti “tidak” dan “belum”.
2. Bentuk vocabulary dan hitung DF, yaitu jumlah dokumen yang memuat suatu token. TF adalah jumlah kemunculan token pada teks. Untuk `N` dokumen, gunakan `IDF(t) = ln((1 + N) / (1 + DF(t))) + 1` dan bobot `TF(t, d) × IDF(t)`. Normalisasikan vektor dengan norma L2.
3. Transformasikan kueri memakai tokenizer, vocabulary, dan IDF korpus yang sama. Cosine Similarity adalah hasil kali titik dua vektor dibagi hasil kali norma L2 masing-masing. Bila keduanya sudah dinormalisasi, pakai hasil kali titiknya.
4. Jika token unik kueri sama dengan salah satu padanan FAQ yang dicatat di dataset, tampilkan panduan tersebut secara langsung dan sertakan skor Cosine Similarity aktualnya. Untuk pertanyaan lain, kandidat memerlukan skor minimal 0,18 dan kecocokan setidaknya separuh token unik kueri dalam dokumen. Urutkan dari skor tertinggi dengan ID menaik untuk skor yang sama dan tampilkan hingga lima hasil. Topik yang memang belum tersedia dan kueri jenjang sekolah lain langsung memakai arahan bantuan. Ketentuan kapasitas kelas dan tidak adanya zonasi mengikuti konfirmasi pengelola periode 2027/2028.

Tokenisasi menyamakan sejumlah bentuk umum, seperti `WA` menjadi `whatsapp` dan `berkas` menjadi `dokumen`. Jika tidak ada kandidat yang melewati filter, Streamlit menampilkan situs resmi madrasah dan tautan WhatsApp PTSP. Filter ini memperkirakan kecocokan teks. Variasi pertanyaan lain masih bisa menghasilkan kecocokan yang keliru atau melewatkan dokumen relevan.

```mermaid
flowchart LR
    A[Korpus CSV] --> B[Preprocessing dokumen]
    B --> C[Fit TF-IDF korpus]
    Q[Kueri wali murid] --> D[Transformasi dengan vocabulary dan IDF korpus]
    C --> D
    C --> E[Cosine Similarity]
    D --> E
    E --> F[Panduan FAQ atau ranking Top-5]
    F --> G[Streamlit]
    F --> H[Evaluasi]
    I[Penilaian relevansi CSV] --> H
    H --> J[CSV dan grafik]
```

```text
index ← FIT_TFIDF(gabung judul dan isi tiap dokumen)
vektor_kueri ← TRANSFORM_TFIDF(index, kueri)
jika kueri memuat penanda topik yang belum dicakup:
    arahkan ke website resmi atau WhatsApp PTSP
skor ← COSINE(vektor_kueri, tiap vektor dokumen)
jika token kueri cocok dengan padanan FAQ:
    kembalikan panduan FAQ dengan skornya
kandidat ← hasil dengan skor ≥ 0,18 dan cakupan token ≥ 0,50
jika kandidat kosong, arahkan ke website resmi atau WhatsApp PTSP
urutkan kandidat berdasarkan skor menurun dan ID menaik
kembalikan maksimal lima hasil
```

### Contoh hitung manual

Gunakan korpus mini D001 **unggah berkas**, D002 **unggah**, D003 **jadwal**, dan kueri **unggah**. Preprocessing menormalkan `berkas` menjadi `dokumen`. Vocabulary contoh adalah `[unggah, dokumen, jadwal]`, dengan `N = 3`. TF setiap kata yang muncul adalah 1.

| Token | DF | IDF |
| --- | ---: | ---: |
| unggah | 2 | 1,287682 |
| dokumen | 1 | 1,693147 |
| jadwal | 1 | 1,693147 |

| Teks | TF dalam urutan vocabulary | TF-IDF setelah normalisasi L2 | Cosine dengan kueri |
| --- | --- | --- | ---: |
| D001 | (1, 1, 0) | (0,605349; 0,795961; 0) | 0,605349 |
| D002 | (1, 0, 0) | (1; 0; 0) | 1 |
| D003 | (0, 0, 1) | (0; 0; 1) | 0 |
| Kueri | (1, 0, 0) | (1; 0; 0) | — |

Sebagai contoh, komponen pertama D001 adalah `1,287682 / √(1,287682² + 1,693147²) ≈ 0,605349`. Hasil kali titik dengan kueri menghasilkan skor yang sama. Ranking akhirnya D002 lalu D001. Tes `test_manual_example` memakai rumus yang sama dengan toleransi `10⁻⁹`.

## Instalasi dan cara menjalankan

Python **3.12.2** digunakan untuk verifikasi. Dependensi utama adalah Streamlit 1.69.0, scikit-learn 1.10.0, dan Matplotlib 3.11.2.

Jalankan dari akar repositori pada PowerShell.

```powershell
python -m venv .venv
& .\.venv\Scripts\python.exe -m pip install -r requirements.txt
& .\.venv\Scripts\python.exe -m streamlit run src/main.py --server.address 127.0.0.1
```

Buka alamat lokal yang ditampilkan, misalnya `http://127.0.0.1:8501`. Masukkan **KK akta kelahiran wajib** dan klik **Jalankan pencarian**. Kueri kapasitas, batas ukuran berkas, dan ketentuan usia kini menampilkan panduan dari konfirmasi pengelola TA 2027/2028. Pertanyaan **Pendaftaran kapan dibuka?** menampilkan bahwa tanggal belum ditentukan serta portal PPDBM yang akan diumumkan setelah rilis.

Panel **Lihat preprocessing dan bobot TF-IDF** menampilkan token setelah preprocessing dan bobot kueri setelah normalisasi. Skor Cosine Similarity ditampilkan pada setiap hasil.

Jalankan pemeriksaan dan buat ulang hasil evaluasi dengan perintah berikut.

```powershell
& .\.venv\Scripts\python.exe -m unittest discover -s tests -v
& .\.venv\Scripts\python.exe -m src.evaluation --dataset-dir dataset --output-dir results
```

Pada macOS atau Linux, gunakan `.venv/bin/python` sebagai pengganti path Python di atas.

## Hasil dan pengujian

Penilaian relevansi dibuat dari isi dokumen sebelum menjalankan ranking tanpa membatasi jumlah pasangan relevan per kueri. Untuk setiap kueri berlabel, `Precision@5 = TP/5`, `Recall@5 = TP/jumlah dokumen relevan`, dan `F1@5 = 2PR/(P+R)` atau nol jika P dan R sama-sama nol. Posisi kosong tetap masuk penyebut Precision@5. Rata-rata makro memberi bobot yang sama untuk tiap kueri berlabel. Tiga kueri luar cakupan diperiksa sebagai skenario arahan bantuan dan dikeluarkan dari rata-rata metrik relevansi. Pertanyaan jadwal atau aturan yang belum diputuskan tetap memiliki jawaban berstatus belum ditentukan.

| Skenario | Jumlah kueri | Precision@5 | Recall@5 | F1@5 | Arahan bantuan |
| --- | ---: | ---: | ---: | ---: | ---: |
| Kata kunci | 10 | 0,200 | 1,000 | 0,333 | — |
| Parafrasa | 52 | 0,200 | 0,990 | 0,332 | — |
| Luar cakupan | 3 | — | — | — | 3 dari 3 |
| Informasi PPDBM belum tersedia | 0 | — | — | — | — |
| Keseluruhan | 65 | 0,200 | 0,992 | 0,333 | 3 dari 3 kueri luar cakupan |

- **Kata kunci.** Q03 menempatkan M30, dokumen relevan tentang berkas pendaftaran, di urutan kedua. M45 tentang pendaftar luar kota menempati urutan pertama karena juga menyebut KK dan akta kelahiran. Precision@5 untuk Q03 adalah 0,20.
- **Parafrasa.** Q08 menampilkan panduan M06, tetapi dokumen kontak M27 tidak muncul sebagai hasil tersendiri sehingga Recall@5 Q08 adalah 0,50. Q12 diarahkan ke penjelasan bahwa persetujuan pendaftaran bukan pengumuman kelulusan. Q25–Q65 menguji alur daftar, jadwal, akun/OTP, dokumen, kapasitas, wawancara, ukuran berkas, dan bukti persetujuan. Tiga pertanyaan terdahulu tentang kuota, ukuran KK, dan batas usia kini memiliki jawaban bersumber dari konfirmasi pengelola.
- **Luar cakupan.** Q14 tentang pendaftaran SMP diarahkan ke bantuan tanpa menampilkan informasi penerimaan MIN sebagai jawaban.
- **Informasi periode yang belum final.** Q22 dan Q26 mendapat panduan status jadwal: tanggal belum ditentukan dan wali diarahkan ke portal PPDBM yang akan dirilis. Pertanyaan Q23 tentang kapasitas, Q24 tentang ukuran KK, dan Q39 tentang usia kini dijawab dari konfirmasi pengelola. Persetujuan admin terhadap pendaftaran tidak dinyatakan sebagai kelulusan seleksi.

[Hasil per kueri](results/hasil-pengujian.csv) · [Ranking dokumen](results/hasil-prediksi.csv) · [Confusion matrix](results/confusion-matrix.csv)

Confusion matrix menghitung keputusan pada setiap pasangan kueri dan dokumen korpus. Dokumen yang muncul di hasil Top-5 dihitung sebagai prediksi relevan. TP dan FP adalah hasil yang relevan dan tidak relevan. FN dan TN adalah dokumen relevan dan tidak relevan yang tidak muncul. Posisi kosong tidak dihitung di matriks karena tidak mewakili dokumen. Baris TOTAL menjumlahkan 3.120 pasangan dari 65 kueri dan 48 dokumen.

![Skor ranking dan metrik evaluasi pencarian](results/visualisasi.png)

### Bukti eksekusi Streamlit

Tiga skenario berbeda dijalankan di browser lokal: pertanyaan dengan dokumen relevan, pertanyaan jadwal yang belum ditentukan, dan kueri di luar cakupan. Unit test memeriksa preprocessing, ranking, label relevansi, hasil hitung manual, dan metrik evaluasi. Tangkapan layar berikut diambil dari aplikasi Streamlit lokal setelah redesign.

| Skenario | Kueri | Bukti |
| --- | --- | --- |
| Pertanyaan berjawab | KK akta kelahiran wajib | [Eksekusi 1](screenshots/eksekusi-1.png) |
| Status jadwal | Pendaftaran kapan dibuka? | [Eksekusi 2](screenshots/eksekusi-2.png) |
| Di luar cakupan | resep rendang | [Eksekusi 3](screenshots/eksekusi-3.png) |

## Struktur proyek

| Lokasi | Isi |
| --- | --- |
| `README.md` | Dokumentasi proyek, metode, cara menjalankan program, dan analisis hasil. |
| `requirements.txt` | Daftar dependensi Python beserta versi yang digunakan. |
| `.streamlit/config.toml` | Tema kertas hangat dan warna aplikasi lokal. |
| `dataset/` | Korpus, kueri uji, label relevansi, dan catatan sumber. |
| `src/` | Preprocessing, model pencarian, evaluasi, dan aplikasi Streamlit. |
| `results/` | CSV peringkat, pengujian, dan confusion matrix serta satu grafik gabungan. |
| `screenshots/` | Tiga tangkapan layar eksekusi aplikasi lokal. |
| `tests/` | Pemeriksaan data, ranking, dan metrik. |
| `docs/` | Rancangan dan rencana kerja lokal, dikecualikan melalui `.gitignore`. |

## Kesimpulan

Pada set uji ini, pencarian menemukan sedikitnya satu dokumen relevan pada setiap kueri berlabel. Recall@5 makro sebesar 0,992 dengan Precision@5 sebesar 0,200. Ketiga kueri luar cakupan memunculkan arahan bantuan. Kueri yang berasal dari padanan FAQ terutama menguji fungsi pengalihan ke panduan. Uji berikutnya sebaiknya memakai pertanyaan independen dari wali murid yang telah dianonimkan untuk menilai variasi redaksi di luar padanan tersebut.
