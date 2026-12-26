"""Konstanta penelitian, palet warna metode terkalibrasi Dark Study, dan metadata Kelompok 16."""

from __future__ import annotations

from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
DATA_DIR = PROJECT_ROOT / "data"
OUTPUT_DIR = PROJECT_ROOT / "output"

PROJECT_META = {
    "brand_strong": "Semantic",
    "brand_light": "Library",
    "title": "Semantic Search Berita Nasional",
    "subtitle": "Perbandingan TF-IDF, BM25, Semantic Search (Transformer), dan Hybrid Search (RRF)",
    "course": "Temu Kembali Informasi — Tugas 3",
    "group": "Kelompok 16",
    "authors": [
        {"name": "Faris Zaki Ahnaf", "nim": "202310370311174"},
        {"name": "Paulus Leo Martin", "nim": "202310370311189"},
    ],
    "dataset_source": "ANTARA News (Tugas 1)",
    "model_primary": "intfloat/multilingual-e5-small",
    "model_secondary": "sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2",
}

METHODS = ["TF-IDF", "BM25", "Semantic", "Hybrid (RRF)"]

# Palet 4 metode terkalibrasi Dark Mode (UI/UX Pro Max >= 4.5:1 di #141210, harmonis ruang baca obsidian)
METHOD_COLORS = {
    "TF-IDF": "#A8B3BE",       # Archival Silver (~8.6:1 di #141210)
    "BM25": "#C9B68F",         # Antique Parchment Gold (~10.5:1 di #141210)
    "Semantic": "#6DA3FF",     # Dusk Window Cobalt (~7.4:1 di #141210)
    "Hybrid (RRF)": "#F09A49", # Pendant Lamp Amber (~8.8:1 di #141210)
}

METHOD_INK_COLORS = {
    "TF-IDF": "#D3DCE5",
    "BM25": "#E5D7B8",
    "Semantic": "#9EC2FF",
    "Hybrid (RRF)": "#FFC38B",
}

# Metadata buku fisik untuk Rak Metode Interaktif (terinspirasi rak buku library.jjangik.kr)
METHOD_SHELF_BOOKS = [
    {
        "index": "01",
        "method": "TF-IDF",
        "spine_bg": "#4F575E",
        "spine_ink": "#F1ECE2",
        "height_px": 154,
        "tagline": "Vektor bobot kata ltc.ltc + cosine",
        "set_a_map": 0.962,
        "set_b_map": 0.558,
    },
    {
        "index": "02",
        "method": "BM25",
        "spine_bg": "#97784B",
        "spine_ink": "#161412",
        "height_px": 172,
        "tagline": "Juara Set A · Probabilistik k1=1,2; b=0,75",
        "set_a_map": 0.973,
        "set_b_map": 0.605,
    },
    {
        "index": "03",
        "method": "Semantic",
        "spine_bg": "#3A547A",
        "spine_ink": "#F1ECE2",
        "height_px": 162,
        "tagline": "Transformer E5 · MRR@10 Set A = 1,000",
        "set_a_map": 0.836,
        "set_b_map": 0.580,
    },
    {
        "index": "04",
        "method": "Hybrid (RRF)",
        "spine_bg": "#A98A5A",
        "spine_ink": "#161412",
        "height_px": 182,
        "tagline": "Juara Set B · Fusi peringkat BM25 + E5 (k=60)",
        "set_a_map": 0.918,
        "set_b_map": 0.639,
    },
]

METHOD_DESCRIPTIONS = {
    "TF-IDF": {
        "short": "Pencocokan Kata Klasik (ltc.ltc + Cosine)",
        "how": "Menghitung kemiripan kata berdasarkan frekuensi kemunculan di dokumen dan kelangkaannya di seluruh korpus setelah stemming Sastrawi.",
        "strength": "Sangat akurat saat kata di query muncul persis di judul atau isi berita (Set A MAP@10 = 0,962).",
        "limit": "Gagal menemukan berita relevan bila pengguna memakai sinonim atau kalimat parafrase (Set B turun ke 0,558).",
        "score_note": "Cosine vektor bobot TF-IDF (rentang 0,0 – 1,0).",
    },
    "BM25": {
        "short": "Model Probabilistik Leksikal (k1=1,2; b=0,75)",
        "how": "Menyempurnakan TF-IDF dengan saturasi frekuensi kata dan normalisasi panjang dokumen agar berita panjang tidak mendominasi.",
        "strength": "Performa terbaik di Set A query asli (MAP@10 = 0,973) dan tajam pada query satu kata seperti 'sabu' atau 'karhutla'.",
        "limit": "Tetap bergantung pada kecocokan kata persis (lexical gap pada parafrase seperti P3 dan P4).",
        "score_note": "Skor probabilistik tidak terbatas (umumnya 0 – 25+); makin tinggi makin cocok.",
    },
    "Semantic": {
        "short": "Dense Embedding Transformer (multilingual-e5-small)",
        "how": "Mengubah query (awalan 'query: ') dan berita (awalan 'passage: ') menjadi vektor 384 dimensi, lalu mengurutkan berdasarkan cosine similarity.",
        "strength": "Menjembatani parafrase & sinonim (P3: AP@10 = 1,000) dan meraih MRR@10 = 1,000 di Set A.",
        "limit": "Kurang presisi pada query 1 kata tanpa konteks (Q13 'sabu': 0,150) dan dapat terkecoh asosiasi kata umum (P7 'timur').",
        "score_note": "Skor E5 alami mengumpul di 0,70–0,91; yang bermakna adalah URUTAN peringkat, bukan besar skornya.",
    },
    "Hybrid (RRF)": {
        "short": "Fusi Peringkat BM25 + Semantic (RRF k=60)",
        "how": "Menggabungkan urutan peringkat BM25 dan Semantic memakai Reciprocal Rank Fusion tanpa perlu menyamakan skala skor keduanya.",
        "strength": "Paling stabil dan juara di Set B parafrase (MAP@10 = 0,639, MRR@10 = 0,920) sambil tetap tinggi di Set A (0,918).",
        "limit": "Sedikit di bawah BM25 murni ketika seluruh query memakai kata kunci eksak seperti Set A.",
        "score_note": "Akumulasi 1/(k + rank) dari BM25 & Semantic (maksimal ~0,0328 saat k=60).",
    },
}

DEFAULT_PARAMS = {
    "k1": 1.2,
    "b": 0.75,
    "k_rrf": 60,
    "max_seq_length": 512,
    "top_k": 5,
}

METRIC_COLUMNS = ["P@5", "R@5", "P@10", "R@10", "MRR@10", "MAP@10"]

METRIC_EXPLANATIONS = {
    "P@5": {
        "label": "Precision@5",
        "formula": r"\text{P@5} = \frac{\text{relevan di Top-5}}{5}",
        "plain": "Dari 5 berita teratas yang tampil di layar pertama, berapa proporsi yang benar-benar relevan?",
    },
    "R@5": {
        "label": "Recall@5",
        "formula": r"\text{R@5} = \frac{\text{relevan di Top-5}}{\text{total dokumen relevan}}",
        "plain": "Berapa persen dari seluruh berita relevan di korpus yang berhasil tertangkap di 5 besar?",
    },
    "P@10": {
        "label": "Precision@10",
        "formula": r"\text{P@10} = \frac{\text{relevan di Top-10}}{10}",
        "plain": "Ketepatan pada 10 berita teratas. Dibatasi oleh jumlah dokumen relevan yang tersedia per query.",
    },
    "R@10": {
        "label": "Recall@10",
        "formula": r"\text{R@10} = \frac{\text{relevan di Top-10}}{\text{total dokumen relevan}}",
        "plain": "Cakupan dokumen relevan dalam 10 besar — menunjukkan seberapa sedikit berita relevan yang terlewat.",
    },
    "MRR@10": {
        "label": "Mean Reciprocal Rank@10",
        "formula": r"\text{MRR@10} = \frac{1}{|Q|}\sum_{q \in Q}\frac{1}{\text{rank}_1(q)}",
        "plain": "Seberapa cepat pengguna menemukan berita relevan PERTAMA (1,000 berarti berita relevan selalu di peringkat #1).",
    },
    "MAP@10": {
        "label": "Mean Average Precision@10",
        "formula": r"\text{AP@10} = \frac{1}{\min(|R|, 10)}\sum_{i=1}^{10} \text{P@}i \cdot \text{rel}(i)",
        "plain": "Metrik kualitas peringkat menyeluruh: bernilai tinggi bila seluruh dokumen relevan berkumpul rapat di urutan atas.",
    },
}

REQUIRED_DATA_FILES = [
    "dataset_berita_nasional.csv",
    "queries.csv",
    "queries_parafrase.csv",
]

OPTIONAL_DATA_FILES = ["stem_cache.json", "dataset_preprocessed.csv"]

OUTPUT_FILES_EXPECTED = [
    "embeddings_dokumen.npy",
    "lexical_index.json.gz",
    "metadata_dokumen.csv",
    "evaluasi_rata2.csv",
    "evaluasi_per_query.csv",
    "sensitivitas.csv",
    "menang_kalah.csv",
    "irisan_skor.csv",
    "dokumen_perlu_diperiksa.csv",
    "top10_semua_metode.csv",
    "info.json",
]
