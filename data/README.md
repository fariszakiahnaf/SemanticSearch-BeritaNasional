# Folder `data/`

Letakkan isi `data_tugas3.zip` di folder ini:
- `dataset_berita_nasional.csv` — 300 berita ANTARA News (150 Politik, 150 Hukum)
- `queries.csv` — 15 query Set A + ground truth + kriteria relevansi
- `queries_parafrase.csv` — 11 query parafrase Set B
- `stem_cache.json` — cache stemming Sastrawi dari Tugas 2 (mempercepat startup TF-IDF/BM25 menjadi < 0,1 detik)

Anda bisa mengekstrak otomatis dengan menjalankan:
```bash
python scripts/unpack_zips.py data_tugas3.zip
```
atau mengunggah langsung melalui halaman **Metodologi & Data** di aplikasi web.
