# Folder `output/`

Letakkan isi `hasil_tugas3.zip` (ekspor Bagian 10 `Tugas3_Semantic_Search.ipynb`) di folder ini:
- `embeddings_dokumen.npy` — vektor embedding 300 dokumen (`300 × 384`, float32) dari `intfloat/multilingual-e5-small`
- `metadata_dokumen.csv` — metadata & teks bersih (`isi_bersih`) 300 berita ANTARA News
- `evaluasi_rata2.csv` — rata-rata metrik Set A & Set B
- `evaluasi_per_query.csv` — metrik per query (26 query × 4 metode)
- `sensitivitas.csv` — hasil uji sensitivitas 8 konfigurasi
- `menang_kalah.csv` — perbandingan head-to-head Menang/Seri/Kalah
- `irisan_skor.csv` — irisan Top-10 BM25–Semantic dan rentang skor cosine E5
- `dokumen_perlu_diperiksa.csv` — daftar dokumen Top-10 Semantic/Hybrid di luar ground truth (audit pooling bias)
- `top10_semua_metode.csv` — peringkat Top-10 semua metode untuk 26 query
- `info.json` — metadata eksperimen, versi pustaka, dan contoh studi kasus otomatis

Anda bisa mengekstrak otomatis dengan menjalankan:
```bash
python scripts/unpack_zips.py hasil_tugas3.zip
```
atau mengunggah langsung melalui aplikasi web.
