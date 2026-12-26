# Semantic Search Berita Nasional — Tugas 3 Temu Kembali Informasi

Aplikasi web interaktif berbasis **Streamlit** yang mengimplementasikan secara utuh penelitian **Tugas 3 – Temu Kembali Informasi (Kelompok 16)**:
- **Peneliti:** Faris Zaki Ahnaf (`202310370311174`) & Paulus Leo Martin (`202310370311189`)
- **Korpus:** 300 berita nasional ANTARA News (150 Politik, 150 Hukum)
- **Metode:** `TF-IDF (ltc.ltc)`, `BM25 (k1=1,2; b=0,75)`, `Semantic Search (intfloat/multilingual-e5-small)`, dan `Hybrid Search (RRF k=60)`

---

## Fitur Utama Aplikasi

1. **Ringkasan Penelitian (Ramah Pengguna Awam & Akademis):**
   Menjelaskan masalah *lexical gap* vs *semantic drift*, perbandingan 4 metode, temuan Set A vs Set B, serta catatan jujur mengenai rentang skor cosine model E5 (`0,70–0,91`).
2. **Pencarian & Komparasi Interaktif:**
   - Pencarian tunggal atau **Adu Metode Side-by-Side** (2–4 metode berdampingan).
   - **Transparansi Di Balik Layar:** menampilkan token hasil prapemrosesan Sastrawi + ekspansi singkatan (`ABBREV`) dan input asimetris E5 (`query: ...`).
   - **Cuplikan Paragraf Terbaik (Cell 31):** memilih otomatis paragraf berita dengan cosine similarity tertinggi terhadap query.
   - Panel eksperimen parameter (`k` RRF, `k1`, `b` BM25) dan filter kategori (`Politik` / `Hukum`).
3. **Evaluasi Kuantitatif (Set A vs Set B Terpisah):**
   Grafik interaktif P@5, R@5, P@10, R@10, MRR@10, MAP@10 beserta **Batas Atas Teoretis**, verifikasi kesesuaian Tugas 2 (`MAP@10 BM25 = 0,973`), perbandingan *Head-to-Head* Menang/Seri/Kalah, diverging delta chart, dan heatmap AP@10 seluruh 26 query.
4. **Analisis Mendalam & Uji Sensitivitas:**
   - Studi kasus terpilih otomatis (`Q13`, `P3`, `P7`) tanpa *cherry-picking*.
   - Grafik irisan Top-10 BM25 ∩ Semantic dan dumbbell plot rentang skor cosine E5 (#1 vs #10 vs #300).
   - Uji sensitivitas 8 konfigurasi (Judul saja, Per paragraf 4.206 chunk, MiniLM 128 token, Hybrid RRF `k = 10, 30, 60, 100`).
   - Audit *pooling bias* (57 dokumen Top-10 Semantic di luar ground truth, 34 di luar Top-15 klasik).
5. **Metodologi, Korpus & Pengelola ZIP:**
   Pipeline prapemrosesan, rumus matematis LaTeX, daftar lengkap 26 query + kriteria relevansi, serta fitur unggah `hasil_tugas3.zip` & `data_tugas3.zip`.

---

## Struktur Folder Proyek

```text
project_webSystemInfor/
├── app.py                     # Entrypoint utama Streamlit
├── requirements.txt           # Dependensi ringan (PyTorch CPU wheel) siap Streamlit Cloud
├── .streamlit/config.toml     # Konfigurasi tema & server Streamlit
├── data/                      # Isi data_tugas3.zip (dataset, queries, stem_cache.json)
├── output/                    # Isi hasil_tugas3.zip (embeddings_dokumen.npy, CSV evaluasi, info.json)
├── scripts/unpack_zips.py     # Skrip CLI otomatis untuk mengekstrak file ZIP ke data/ & output/
├── design-system/             # Spesifikasi UI/UX Pro Max (MASTER.md & tokens.css)
└── src/
    ├── config.py              # Konstanta metode, warna, parameter penelitian
    ├── styles.py              # CSS design system & ikon SVG Lucide-style
    ├── text_processing.py     # Prapemrosesan klasik Tugas 2 (Sastrawi) & ringan Tugas 3
    ├── metrics.py             # P@K, R@K, MRR@10, MAP@10 & batas atas teoretis
    ├── search_engine.py       # TF-IDF, BM25, Semantic E5, Hybrid RRF & cuplikan paragraf
    ├── notebook_snapshot.py   # Snapshot terverifikasi output notebook (fallback)
    ├── data_loader.py         # Loader cerdas (live corpus + ZIP uploader + snapshot fallback)
    ├── charts.py              # Grafik Plotly interaktif & aksesibel
    ├── ui_helpers.py          # Komponen UI lintas versi Streamlit
    └── views/                 # 5 halaman modular aplikasi
```

---

## Status Data Penelitian

Seluruh artefak ekspor dari `hasil_tugas3.zip` (Bagian 10 `Tugas3_Semantic_Search.ipynb`) **sudah terpasang di folder `output/`** (~1,56 MB):
- `output/embeddings_dokumen.npy` — bobot vektor L2-normalized 300 berita (`300 × 384` float32) dari `intfloat/multilingual-e5-small`
- `output/metadata_dokumen.csv` — 300 berita ANTARA News bersih (150 Politik, 150 Hukum)
- `output/evaluasi_rata2.csv`, `output/evaluasi_per_query.csv`, `output/sensitivitas.csv`, `output/menang_kalah.csv`, `output/irisan_skor.csv`, `output/dokumen_perlu_diperiksa.csv`, `output/top10_semua_metode.csv`, `output/fig_evaluasi.png`, `output/info.json`

*(Opsional)* Jika Anda juga memiliki `data_tugas3.zip` (berisi `queries.csv` lengkap dan `stem_cache.json` Tugas 2 untuk mempercepat stemming Sastrawi), ekstrak ke folder `data/` dengan:
```bash
python scripts/unpack_zips.py path/ke/data_tugas3.zip
```
atau unggah langsung dari browser pada halaman **Metodologi & Data**.

---

## Menjalankan Secara Lokal

```bash
pip install -r requirements.txt
streamlit run app.py
```

---

## Deploy ke Streamlit Community Cloud

1. Pastikan hasil ekstrak `output/` dan `data/` sudah ada di dalam folder proyek (total ukuran hanya ~2–3 MB karena `embeddings_dokumen.npy` hanya ~460 KB, sehingga ringan untuk GitHub).
2. Inisialisasi git dan push seluruh isi folder proyek ini ke repositori GitHub Anda.
3. Buka [share.streamlit.io](https://share.streamlit.io/) → **Create app** → pilih repositori GitHub Anda:
   - **Branch:** `main`
   - **Main file path:** `app.py`
   - **Python version:** `3.11` (disarankan di *Advanced settings* agar kompatibel penuh dengan `torch` CPU & `sentence-transformers`)
4. Klik **Deploy!** — `requirements.txt` sudah dikonfigurasi memakai `--extra-index-url https://download.pytorch.org/whl/cpu` agar instalasi cepat dan hemat RAM di Streamlit Cloud.
