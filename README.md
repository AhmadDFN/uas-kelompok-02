# Mini Search Engine Informasi PPDBM Minsatama

Proyek UAS Kecerdasan Buatan Dasar, **Topik 6 — Pengembangan Mini Search Engine**. Aplikasi membantu wali murid menemukan informasi PPDBM MIN 1 Kota Madiun dengan memasukkan pertanyaan berbahasa Indonesia.

## Identitas kelompok

**KELOMPOK 2 · Kelas 5A**

| No. | Nama Anggota | NIM |
| --- | --- | --- |
| 1 | Ahmad Dany FN | 2605101063L |
| 2 | Anjar Priyo Tri Jatmiko | 2605101065L |
| 3 | Yehoshua Yohan Ary Anando | 2605101068L |

## Studi kasus

Informasi tentang pendaftaran, pilihan program, berkas, dan layanan bantuan tersebar di sejumlah topik. Wali murid bisa mencoba mencari dengan kata-katanya sendiri, misalnya “syarat KK akta”, lalu melihat informasi berperingkat dengan sumber yang dapat diperiksa.

TF-IDF memberi bobot lebih tinggi pada kata yang membantu membedakan dokumen. Cosine Similarity membandingkan arah vektor pertanyaan dan dokumen. Kedua metode bisa ditelusuri dari token hingga peringkat, sehingga sesuai untuk pengujian dan perhitungan manual dalam UAS.

Prototipe mencakup pencarian informasi untuk wali murid. Korpus mencampur ringkasan publik dan contoh latihan yang diberi label simulasi. Hasil menampilkan periode dan status sumber. Kebijakan penerimaan mengikuti pengumuman resmi madrasah.

## Dataset

Terdapat **20 dokumen**, **15 kueri uji** dan **12 pasangan kueri–dokumen relevan**. Dokumen D011, misalnya, membahas penggunaan KK dan akta dalam skenario latihan. Kategori mencakup pendaftaran, program, berkas, akun, dan bantuan. Setiap dokumen memiliki ID, judul, isi, kategori, sumber, periode, dan status. [Sumber, skema, dan penyusunan dataset](dataset/README.md)

## Metode

1. Gabungkan judul dan isi dokumen. Ubah huruf menjadi kecil, pecah teks menjadi token huruf atau angka, dan buang kata umum dalam daftar tetap. Pertahankan kata negasi seperti “tidak” dan “belum”.
2. Bentuk vocabulary dan hitung DF, yaitu jumlah dokumen yang memuat suatu token. TF adalah jumlah kemunculan token pada teks. Untuk `N` dokumen, gunakan `IDF(t) = ln((1 + N) / (1 + DF(t))) + 1` dan bobot `TF(t, d) × IDF(t)`. Normalisasikan vektor dengan norma L2.
3. Transformasikan kueri memakai tokenizer, vocabulary, dan IDF korpus yang sama. Cosine Similarity adalah hasil kali titik dua vektor dibagi hasil kali norma L2 masing-masing. Bila keduanya sudah dinormalisasi, pakai hasil kali titiknya.
4. Kandidat memerlukan skor positif. Urutkan dari skor tertinggi dengan ID menaik sebagai penentu urutan untuk skor yang sama. Tampilkan hingga lima hasil. Kueri yang tidak memiliki token dalam vocabulary menghasilkan daftar kosong.

Tokenisasi memakai bentuk kata asli tanpa stemming pada baseline ini. Variasi imbuhan dan sinonim dapat mengurangi kecocokan, terutama pada parafrasa.

```mermaid
flowchart LR
    A[Korpus CSV] --> B[Preprocessing dokumen]
    B --> C[Fit TF-IDF korpus]
    Q[Kueri wali murid] --> D[Transformasi dengan vocabulary dan IDF korpus]
    C --> D
    C --> E[Cosine Similarity]
    D --> E
    E --> F[Ranking Top-5]
    F --> G[Streamlit]
    F --> H[Evaluasi]
    I[Penilaian relevansi CSV] --> H
    H --> J[CSV dan grafik]
```

```text
index ← FIT_TFIDF(gabung judul dan isi tiap dokumen)
vektor_kueri ← TRANSFORM_TFIDF(index, kueri)
jika vektor_kueri kosong, kembalikan daftar kosong
skor ← COSINE(vektor_kueri, tiap vektor dokumen)
kandidat ← hasil dengan skor positif
urutkan kandidat berdasarkan skor menurun dan ID menaik
kembalikan maksimal lima hasil
```

### Contoh hitung manual

Gunakan korpus mini D001 **unggah berkas**, D002 **unggah**, D003 **jadwal**, dan kueri **unggah**. Tokenisasi mempertahankan semua kata. Vocabulary contoh adalah `[unggah, berkas, jadwal]`, dengan `N = 3`. TF setiap kata yang muncul adalah 1.

| Token | DF | IDF |
| --- | ---: | ---: |
| unggah | 2 | 1,287682 |
| berkas | 1 | 1,693147 |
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

Buka alamat lokal yang ditampilkan, misalnya `http://127.0.0.1:8501`. Masukkan **syarat KK akta** dan klik **Cari**. Hasil yang diharapkan pada korpus ini adalah **Persiapan Kartu Keluarga dan akta**, dengan skor sekitar **0,4395** dan status **Simulasi**.

Panel **Lihat proses pencarian** menampilkan token setelah preprocessing dan bobot TF-IDF kueri setelah normalisasi. Skor Cosine Similarity ditampilkan pada setiap hasil.

Jalankan pemeriksaan dan buat ulang hasil evaluasi dengan perintah berikut.

```powershell
& .\.venv\Scripts\python.exe -m unittest discover -s tests -v
& .\.venv\Scripts\python.exe -m src.evaluation --dataset-dir dataset --output-dir results
```

Pada macOS atau Linux, gunakan `.venv/bin/python` sebagai pengganti path Python di atas.

## Hasil dan pengujian

Penilaian relevansi dibuat sebelum menjalankan ranking. Untuk setiap kueri yang berlabel, `Precision@5 = TP/5`, `Recall@5 = TP/jumlah dokumen relevan`, dan `F1@5 = 2PR/(P+R)` atau nol jika P dan R sama-sama nol. Posisi kosong tetap masuk penyebut Precision@5. Rata-rata makro memberi bobot yang sama untuk tiap kueri berlabel. Lima kueri luar cakupan diperiksa berdasarkan munculnya hasil dan dikeluarkan dari rata-rata metrik relevansi.

| Skenario | Jumlah kueri | Precision@5 | Recall@5 | F1@5 | Hasil di luar cakupan |
| --- | ---: | ---: | ---: | ---: | ---: |
| Kata kunci | 5 | 0,240 | 1,000 | 0,381 | — |
| Parafrasa | 5 | 0,200 | 0,900 | 0,324 | — |
| Luar cakupan | 5 | — | — | — | 2 dari 5 |
| Keseluruhan | 15 | 0,220 | 0,950 | 0,352 | 2 dari 5 |

- **Kata kunci.** Q03 menemukan dokumen yang relevan pada urutan pertama dan hanya mengembalikan satu hasil. Precision@5 tetap 0,20 karena lima posisi menjadi penyebut.
- **Parafrasa.** Q06 menemukan D001 tentang pendaftar dari luar Kota Madiun dalam Top-5, sementara peringkat pertama mengangkat dokumen D007 tentang pindah program. Q10 menemukan informasi alur pendaftaran tetapi melewatkan halaman layanan PTSP, sehingga Recall@5 untuk Q10 sebesar 0,50.
- **Luar cakupan.** Q11 tentang resep rendang menghasilkan daftar kosong. Q13 tentang jadwal pertandingan dan Q15 tentang pendaftaran lomba tetap memunculkan hasil karena berbagi kata dengan korpus. Skor positif menunjukkan kemiripan kata, sehingga frasa di luar cakupan juga bisa mendapat skor.

[Hasil per kueri](results/hasil-pengujian.csv) · [Ranking dokumen](results/hasil-prediksi.csv) · [Confusion matrix](results/confusion-matrix.csv)

Confusion matrix menghitung keputusan pada setiap pasangan kueri dan dokumen korpus. Dokumen yang muncul di hasil Top-5 dihitung sebagai prediksi relevan. TP dan FP adalah hasil yang relevan dan tidak relevan. FN dan TN adalah dokumen relevan dan tidak relevan yang tidak muncul. Posisi kosong tidak dihitung di matriks karena tidak mewakili dokumen. Baris TOTAL menjumlahkan seluruh pasangan dari 15 kueri dan 20 dokumen.

![Skor ranking dan metrik evaluasi pencarian](results/visualisasi.png)

### Bukti eksekusi Streamlit

Pada livetest lokal di Chrome, urutan dan skor yang tampil untuk seluruh 15 kueri cocok dengan CSV hasil prediksi. Masukan kosong juga menampilkan pesan untuk mengisi kueri. Tangkapan layar di bawah mewakili tiga skenario pengujian.

| Skenario | Kueri | Bukti |
| --- | --- | --- |
| Kata kunci | syarat KK akta | [Eksekusi 1](screenshots/eksekusi-1.png) |
| Parafrasa | Ponsel lama hilang dan nomor WA sudah mati | [Eksekusi 2](screenshots/eksekusi-2.png) |
| Di luar cakupan | resep rendang | [Eksekusi 3](screenshots/eksekusi-3.png) |

## Struktur proyek

| Lokasi | Isi |
| --- | --- |
| `README.md` | Dokumentasi proyek, metode, cara menjalankan program, dan analisis hasil. |
| `requirements.txt` | Daftar dependensi Python beserta versi yang digunakan. |
| `dataset/` | Korpus, kueri uji, label relevansi, dan catatan sumber. |
| `src/` | Preprocessing, model pencarian, evaluasi, dan aplikasi Streamlit. |
| `results/` | CSV peringkat, pengujian, dan confusion matrix serta satu grafik gabungan. |
| `screenshots/` | Tiga tangkapan layar eksekusi aplikasi lokal. |
| `tests/` | Pemeriksaan data, ranking, dan metrik. |
| `docs/` | Rancangan dan rencana kerja lokal, dikecualikan melalui `.gitignore`. |

## Kesimpulan

Prototipe dapat mengurutkan informasi PPDBM dari pertanyaan wali murid dan menghasilkan evaluasi yang bisa dijalankan ulang. Recall@5 makro 0,95 menunjukkan sebagian besar dokumen yang dinilai relevan masuk Top-5 pada kueri berlabel ini. Precision@5 sebesar 0,22 dan dua kueri luar cakupan yang masih mendapat hasil menunjukkan ruang untuk memperbaiki ketepatan. Hasil berlaku untuk korpus latihan dan set kueri ini. Pengembangan berikutnya dapat menambah kueri uji independen dan mengevaluasi kamus sinonim atau ambang skor pada data terpisah.
