"""Snapshot terverifikasi 100% dari output Tugas3_Semantic_Search.ipynb.

Digunakan sebagai fallback otomatis apabila berkas ekspor hasil_tugas3.zip (output/*.csv)
atau data_tugas3.zip (data/*.csv) belum ditempatkan di folder proyek, sehingga seluruh
halaman analisis penelitian tetap akurat dan dapat dijelajahi kapan saja.
"""

from __future__ import annotations

import pandas as pd

SNAPSHOT_INFO = {
    "versi": {
        "python": "3.13.18",
        "sentence-transformers": "5.7.0",
        "transformers": "5.24.1",
        "torch": "2.14.1+cpu",
        "numpy": "2.4.6",
        "pandas": "2.2.3",
        "Sastrawi": "1.0.1",
        "matplotlib": "3.10.0",
        "perangkat": "cpu",
    },
    "model": {
        "model": "intfloat/multilingual-e5-small",
        "dimensi": 384,
        "batas_token": 512,
        "rata2_token_dokumen": 570.8,
        "dokumen_terpotong": 170,
        "parameter_juta": 117.7,
        "waktu_embedding_dokumen_detik": 168.9,
        "perangkat": "cpu",
    },
    "model_2": "sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2",
    "k1": 1.2,
    "b": 0.75,
    "k_rrf": 60,
    "n_dokumen": 300,
    "kosakata": 6389,
    "avgdl": 268.7,
    "n_paragraf": 4206,
    "contoh": ["Q13", "P3", "P7"],
    "corpus_audit": {
        "jumlah_dokumen_awal": 300,
        "doc_id_ganda": 0,
        "judul_atau_isi_kosong": 0,
        "url_ganda": 0,
        "isi_ganda": 0,
        "jumlah_dokumen_dipakai": 300,
        "politik": 150,
        "hukum": 150,
        "rata_kata": 363.7,
        "median_kata": 337.5,
        "min_kata": 147,
        "maks_kata": 1127,
        "terbit_paling_awal": "2025-12-19",
        "terbit_paling_akhir": "2026-10-13",
    },
}

SNAPSHOT_THEORETICAL_MAX = pd.DataFrame(
    [
        {"set": "A", "P@5": 0.947, "P@10": 0.733, "R@5": 0.661, "R@10": 0.863},
        {"set": "B", "P@5": 0.945, "P@10": 0.736, "R@5": 0.662, "R@10": 0.880},
    ]
)

SNAPSHOT_EVAL_AVG = pd.DataFrame(
    [
        {"set": "A", "metode": "TF-IDF", "P@5": 0.933, "R@5": 0.656, "P@10": 0.713, "R@10": 0.845, "MRR@10": 0.967, "MAP@10": 0.962},
        {"set": "A", "metode": "BM25", "P@5": 0.933, "R@5": 0.656, "P@10": 0.720, "R@10": 0.852, "MRR@10": 0.967, "MAP@10": 0.973},
        {"set": "A", "metode": "Semantic", "P@5": 0.827, "R@5": 0.579, "P@10": 0.620, "R@10": 0.744, "MRR@10": 1.000, "MAP@10": 0.836},
        {"set": "A", "metode": "Hybrid (RRF)", "P@5": 0.920, "R@5": 0.644, "P@10": 0.680, "R@10": 0.809, "MRR@10": 0.967, "MAP@10": 0.918},
        {"set": "B", "metode": "TF-IDF", "P@5": 0.618, "R@5": 0.423, "P@10": 0.464, "R@10": 0.591, "MRR@10": 0.864, "MAP@10": 0.558},
        {"set": "B", "metode": "BM25", "P@5": 0.673, "R@5": 0.478, "P@10": 0.455, "R@10": 0.589, "MRR@10": 0.864, "MAP@10": 0.605},
        {"set": "B", "metode": "Semantic", "P@5": 0.636, "R@5": 0.446, "P@10": 0.509, "R@10": 0.619, "MRR@10": 0.833, "MAP@10": 0.580},
        {"set": "B", "metode": "Hybrid (RRF)", "P@5": 0.673, "R@5": 0.464, "P@10": 0.518, "R@10": 0.649, "MRR@10": 0.920, "MAP@10": 0.639},
    ]
)

SNAPSHOT_QUERIES_A = pd.DataFrame(
    [
        {"query_id": "Q1", "query": "penanganan kebakaran hutan dan lahan", "jenis": "umum", "n_relevan": 23, "kriteria_relevansi": "Membahas karhutla: pemadaman, pencegahan, status darurat, dampak (asap, penerbangan), atau penegakan hukum terkait kebakaran hutan/lahan."},
        {"query_id": "Q2", "query": "kunjungan presiden mesir el-sisi", "jenis": "umum", "n_relevan": 20, "kriteria_relevansi": "Membahas kunjungan kenegaraan Presiden Mesir el-Sisi ke Indonesia (Oktober 2026): penyambutan, pertemuan bilateral, dan kerja sama."},
        {"query_id": "Q3", "query": "pelindungan hak cipta karya jurnalistik", "jenis": "umum", "n_relevan": 11, "kriteria_relevansi": "Membahas perlindungan hak cipta/hak ekonomi karya jurnalistik (Forum ASEAN di Bali, RUU Hak Cipta, royalti penerbit)."},
        {"query_id": "Q4", "query": "over kapasitas lapas", "jenis": "umum", "n_relevan": 9, "kriteria_relevansi": "Membahas kelebihan penghuni (over kapasitas) lapas/rutan atau upaya mengatasinya (redistribusi, asimilasi, pembenahan pemasyarakatan)."},
        {"query_id": "Q5", "query": "peredaran narkoba jenis sabu", "jenis": "umum", "n_relevan": 12, "kriteria_relevansi": "Kasus atau operasi pemberantasan peredaran narkoba yang menyebut sabu/metamfetamin (penangkapan, penyitaan, pengungkapan)."},
        {"query_id": "Q6", "query": "KPK periksa saksi kasus korupsi", "jenis": "umum", "n_relevan": 9, "kriteria_relevansi": "KPK memanggil/memeriksa saksi atau tersangka dalam penyidikan kasus korupsi (termasuk pemerasan dan suap)."},
        {"query_id": "Q7", "query": "kontak senjata TNI dengan OPM di Papua", "jenis": "umum", "n_relevan": 4, "kriteria_relevansi": "Kontak senjata atau operasi penindakan aparat TNI terhadap OPM/TPNPB di Papua."},
        {"query_id": "Q8", "query": "perlindungan pengemudi ojek online", "jenis": "umum", "n_relevan": 6, "kriteria_relevansi": "Membahas perlindungan/kesejahteraan pengemudi ojol, khususnya Perpres 27/2026 tentang transportasi berbasis aplikasi."},
        {"query_id": "Q9", "query": "insiden penyiraman juru bicara PN Pati", "jenis": "umum", "n_relevan": 4, "kriteria_relevansi": "Membahas insiden penyiraman air terhadap hakim/juru bicara PN Pati dan tanggapan MA/KY."},
        {"query_id": "Q10", "query": "rotasi dan mutasi pejabat Polri", "jenis": "umum", "n_relevan": 5, "kriteria_relevansi": "Membahas rotasi/mutasi/serah terima jabatan perwira Polri oleh Kapolri."},
        {"query_id": "Q11", "query": "prajurit TNI terlibat judi online", "jenis": "umum", "n_relevan": 4, "kriteria_relevansi": "Membahas kasus rumah dinas TNI AD yang dipakai sebagai tempat judi online dan keterlibatan/sanksi prajurit."},
        {"query_id": "Q12", "query": "karhutla", "jenis": "pendek", "n_relevan": 23, "kriteria_relevansi": "Sama dengan Q1 (kebutuhan informasi sama, query satu kata)."},
        {"query_id": "Q13", "query": "sabu", "jenis": "pendek", "n_relevan": 12, "kriteria_relevansi": "Sama dengan Q5 (kebutuhan informasi sama, query satu kata)."},
        {"query_id": "Q14", "query": "nusakambangan", "jenis": "pendek", "n_relevan": 5, "kriteria_relevansi": "Pemindahan narapidana/warga binaan ke lapas di Nusakambangan."},
        {"query_id": "Q15", "query": "ganja", "jenis": "pendek", "n_relevan": 4, "kriteria_relevansi": "Kasus peredaran, penyelundupan, penyitaan, atau budidaya ganja."},
    ]
)

SNAPSHOT_QUERIES_B = pd.DataFrame(
    [
        {"query_id": "P1", "query": "upaya memadamkan api yang melalap kawasan gambut dan menimbulkan kabut asap", "sumber": "Q1", "query_asal": "penanganan kebakaran hutan dan lahan", "n_relevan": 23},
        {"query_id": "P2", "query": "lawatan pemimpin Kairo ke Jakarta", "sumber": "Q2", "query_asal": "kunjungan presiden mesir el-sisi", "n_relevan": 20},
        {"query_id": "P3", "query": "wartawan berhak atas imbalan ketika tulisannya dipakai pihak lain", "sumber": "Q3", "query_asal": "pelindungan hak cipta karya jurnalistik", "n_relevan": 11},
        {"query_id": "P4", "query": "penjara terlalu penuh melebihi daya tampung", "sumber": "Q4", "query_asal": "over kapasitas lapas", "n_relevan": 9},
        {"query_id": "P5", "query": "penangkapan bandar metamfetamin", "sumber": "Q5", "query_asal": "peredaran narkoba jenis sabu", "n_relevan": 12},
        {"query_id": "P6", "query": "lembaga antirasuah meminta keterangan orang terkait dugaan suap", "sumber": "Q6", "query_asal": "KPK periksa saksi kasus korupsi", "n_relevan": 9},
        {"query_id": "P7", "query": "baku tembak tentara melawan kelompok separatis di wilayah timur Indonesia", "sumber": "Q7", "query_asal": "kontak senjata TNI dengan OPM di Papua", "n_relevan": 4},
        {"query_id": "P8", "query": "jaminan kesejahteraan bagi pengendara transportasi berbasis aplikasi", "sumber": "Q8", "query_asal": "perlindungan pengemudi ojek online", "n_relevan": 6},
        {"query_id": "P9", "query": "hakim diguyur air", "sumber": "Q9", "query_asal": "insiden penyiraman juru bicara PN Pati", "n_relevan": 4},
        {"query_id": "P10", "query": "pergantian jabatan perwira tinggi kepolisian", "sumber": "Q10", "query_asal": "rotasi dan mutasi pejabat Polri", "n_relevan": 5},
        {"query_id": "P11", "query": "anggota militer terlibat taruhan lewat internet di rumah dinas", "sumber": "Q11", "query_asal": "prajurit TNI terlibat judi online", "n_relevan": 4},
    ]
)

SNAPSHOT_AP_PER_QUERY = pd.DataFrame(
    [
        {"set": "A", "query_id": "Q1", "query": "penanganan kebakaran hutan dan lahan", "TF-IDF": 1.000, "BM25": 1.000, "Semantic": 1.000, "Hybrid (RRF)": 1.000},
        {"set": "A", "query_id": "Q2", "query": "kunjungan presiden mesir el-sisi", "TF-IDF": 1.000, "BM25": 1.000, "Semantic": 1.000, "Hybrid (RRF)": 1.000},
        {"set": "A", "query_id": "Q3", "query": "pelindungan hak cipta karya jurnalistik", "TF-IDF": 1.000, "BM25": 1.000, "Semantic": 1.000, "Hybrid (RRF)": 1.000},
        {"set": "A", "query_id": "Q4", "query": "over kapasitas lapas", "TF-IDF": 0.989, "BM25": 0.989, "Semantic": 0.581, "Hybrid (RRF)": 0.748},
        {"set": "A", "query_id": "Q5", "query": "peredaran narkoba jenis sabu", "TF-IDF": 0.890, "BM25": 0.900, "Semantic": 0.558, "Hybrid (RRF)": 0.762},
        {"set": "A", "query_id": "Q6", "query": "KPK periksa saksi kasus korupsi", "TF-IDF": 0.842, "BM25": 1.000, "Semantic": 0.963, "Hybrid (RRF)": 1.000},
        {"set": "A", "query_id": "Q7", "query": "kontak senjata TNI dengan OPM di Papua", "TF-IDF": 1.000, "BM25": 1.000, "Semantic": 1.000, "Hybrid (RRF)": 1.000},
        {"set": "A", "query_id": "Q8", "query": "perlindungan pengemudi ojek online", "TF-IDF": 1.000, "BM25": 1.000, "Semantic": 0.611, "Hybrid (RRF)": 0.786},
        {"set": "A", "query_id": "Q9", "query": "insiden penyiraman juru bicara PN Pati", "TF-IDF": 1.000, "BM25": 1.000, "Semantic": 1.000, "Hybrid (RRF)": 1.000},
        {"set": "A", "query_id": "Q10", "query": "rotasi dan mutasi pejabat Polri", "TF-IDF": 1.000, "BM25": 1.000, "Semantic": 1.000, "Hybrid (RRF)": 1.000},
        {"set": "A", "query_id": "Q11", "query": "prajurit TNI terlibat judi online", "TF-IDF": 1.000, "BM25": 1.000, "Semantic": 1.000, "Hybrid (RRF)": 1.000},
        {"set": "A", "query_id": "Q12", "query": "karhutla", "TF-IDF": 1.000, "BM25": 1.000, "Semantic": 1.000, "Hybrid (RRF)": 1.000},
        {"set": "A", "query_id": "Q13", "query": "sabu", "TF-IDF": 0.707, "BM25": 0.707, "Semantic": 0.150, "Hybrid (RRF)": 0.471},
        {"set": "A", "query_id": "Q14", "query": "nusakambangan", "TF-IDF": 1.000, "BM25": 1.000, "Semantic": 0.760, "Hybrid (RRF)": 1.000},
        {"set": "A", "query_id": "Q15", "query": "ganja", "TF-IDF": 1.000, "BM25": 1.000, "Semantic": 0.917, "Hybrid (RRF)": 1.000},
        {"set": "B", "query_id": "P1", "query": "upaya memadamkan api yang melalap kawasan gambut dan menimbulkan kabut asap", "TF-IDF": 1.000, "BM25": 1.000, "Semantic": 0.496, "Hybrid (RRF)": 0.879},
        {"set": "B", "query_id": "P2", "query": "lawatan pemimpin Kairo ke Jakarta", "TF-IDF": 0.789, "BM25": 0.700, "Semantic": 0.890, "Hybrid (RRF)": 0.890},
        {"set": "B", "query_id": "P3", "query": "wartawan berhak atas imbalan ketika tulisannya dipakai pihak lain", "TF-IDF": 0.277, "BM25": 0.249, "Semantic": 1.000, "Hybrid (RRF)": 0.700},
        {"set": "B", "query_id": "P4", "query": "penjara terlalu penuh melebihi daya tampung", "TF-IDF": 0.148, "BM25": 0.193, "Semantic": 0.433, "Hybrid (RRF)": 0.313},
        {"set": "B", "query_id": "P5", "query": "penangkapan bandar metamfetamin", "TF-IDF": 0.688, "BM25": 0.586, "Semantic": 0.416, "Hybrid (RRF)": 0.546},
        {"set": "B", "query_id": "P6", "query": "lembaga antirasuah meminta keterangan orang terkait dugaan suap", "TF-IDF": 0.000, "BM25": 0.000, "Semantic": 0.081, "Hybrid (RRF)": 0.039},
        {"set": "B", "query_id": "P7", "query": "baku tembak tentara melawan kelompok separatis di wilayah timur Indonesia", "TF-IDF": 0.775, "BM25": 0.888, "Semantic": 0.290, "Hybrid (RRF)": 0.625},
        {"set": "B", "query_id": "P8", "query": "jaminan kesejahteraan bagi pengendara transportasi berbasis aplikasi", "TF-IDF": 0.312, "BM25": 0.361, "Semantic": 0.167, "Hybrid (RRF)": 0.264},
        {"set": "B", "query_id": "P9", "query": "hakim diguyur air", "TF-IDF": 0.679, "BM25": 0.888, "Semantic": 0.888, "Hybrid (RRF)": 0.950},
        {"set": "B", "query_id": "P10", "query": "pergantian jabatan perwira tinggi kepolisian", "TF-IDF": 0.871, "BM25": 0.871, "Semantic": 0.714, "Hybrid (RRF)": 0.825},
        {"set": "B", "query_id": "P11", "query": "anggota militer terlibat taruhan lewat internet di rumah dinas", "TF-IDF": 0.600, "BM25": 0.917, "Semantic": 1.000, "Hybrid (RRF)": 1.000},
    ]
)

SNAPSHOT_WIN_LOSS = pd.DataFrame(
    [
        {"set": "A", "pasangan": "Semantic vs BM25", "menang": 0, "seri": 8, "kalah": 7},
        {"set": "A", "pasangan": "Hybrid (RRF) vs BM25", "menang": 0, "seri": 11, "kalah": 4},
        {"set": "A", "pasangan": "Hybrid (RRF) vs Semantic", "menang": 7, "seri": 8, "kalah": 0},
        {"set": "B", "pasangan": "Semantic vs BM25", "menang": 5, "seri": 1, "kalah": 5},
        {"set": "B", "pasangan": "Hybrid (RRF) vs BM25", "menang": 6, "seri": 0, "kalah": 5},
        {"set": "B", "pasangan": "Hybrid (RRF) vs Semantic", "menang": 6, "seri": 2, "kalah": 3},
    ]
)

SNAPSHOT_SENSITIVITY = pd.DataFrame(
    [
        {"set": "A", "konfigurasi": "Utama: judul + isi (512 token)", "P@5": 0.827, "R@5": 0.579, "P@10": 0.620, "R@10": 0.744, "MRR@10": 1.000, "MAP@10": 0.836},
        {"set": "A", "konfigurasi": "Judul saja", "P@5": 0.627, "R@5": 0.388, "P@10": 0.460, "R@10": 0.532, "MRR@10": 0.867, "MAP@10": 0.558},
        {"set": "A", "konfigurasi": "Per paragraf (skor maksimum)", "P@5": 0.880, "R@5": 0.613, "P@10": 0.647, "R@10": 0.778, "MRR@10": 1.000, "MAP@10": 0.875},
        {"set": "A", "konfigurasi": "MiniLM multilingual (128 token)", "P@5": 0.547, "R@5": 0.346, "P@10": 0.440, "R@10": 0.505, "MRR@10": 0.737, "MAP@10": 0.518},
        {"set": "A", "konfigurasi": "Hybrid RRF k=10", "P@5": 0.920, "R@5": 0.644, "P@10": 0.687, "R@10": 0.820, "MRR@10": 0.967, "MAP@10": 0.928},
        {"set": "A", "konfigurasi": "Hybrid RRF k=30", "P@5": 0.920, "R@5": 0.644, "P@10": 0.680, "R@10": 0.809, "MRR@10": 0.967, "MAP@10": 0.920},
        {"set": "A", "konfigurasi": "Hybrid RRF k=60", "P@5": 0.920, "R@5": 0.644, "P@10": 0.680, "R@10": 0.809, "MRR@10": 0.967, "MAP@10": 0.918},
        {"set": "A", "konfigurasi": "Hybrid RRF k=100", "P@5": 0.920, "R@5": 0.644, "P@10": 0.680, "R@10": 0.809, "MRR@10": 0.967, "MAP@10": 0.918},
        {"set": "B", "konfigurasi": "Utama: judul + isi (512 token)", "P@5": 0.636, "R@5": 0.446, "P@10": 0.509, "R@10": 0.619, "MRR@10": 0.833, "MAP@10": 0.580},
        {"set": "B", "konfigurasi": "Judul saja", "P@5": 0.382, "R@5": 0.221, "P@10": 0.327, "R@10": 0.399, "MRR@10": 0.708, "MAP@10": 0.292},
        {"set": "B", "konfigurasi": "Per paragraf (skor maksimum)", "P@5": 0.709, "R@5": 0.509, "P@10": 0.482, "R@10": 0.617, "MRR@10": 1.000, "MAP@10": 0.646},
        {"set": "B", "konfigurasi": "MiniLM multilingual (128 token)", "P@5": 0.618, "R@5": 0.372, "P@10": 0.491, "R@10": 0.523, "MRR@10": 0.848, "MAP@10": 0.525},
        {"set": "B", "konfigurasi": "Hybrid RRF k=10", "P@5": 0.655, "R@5": 0.441, "P@10": 0.527, "R@10": 0.658, "MRR@10": 0.924, "MAP@10": 0.645},
        {"set": "B", "konfigurasi": "Hybrid RRF k=30", "P@5": 0.655, "R@5": 0.441, "P@10": 0.518, "R@10": 0.649, "MRR@10": 0.924, "MAP@10": 0.638},
        {"set": "B", "konfigurasi": "Hybrid RRF k=60", "P@5": 0.673, "R@5": 0.464, "P@10": 0.518, "R@10": 0.649, "MRR@10": 0.920, "MAP@10": 0.639},
        {"set": "B", "konfigurasi": "Hybrid RRF k=100", "P@5": 0.673, "R@5": 0.464, "P@10": 0.509, "R@10": 0.645, "MRR@10": 0.920, "MAP@10": 0.632},
    ]
)

SNAPSHOT_OVERLAP_SCORES = pd.DataFrame(
    [
        {"set": "A", "query_id": "Q1", "irisan_top10": 6, "skor_semantic_1": 0.867, "skor_semantic_10": 0.848, "skor_semantic_terendah": 0.755},
        {"set": "A", "query_id": "Q2", "irisan_top10": 8, "skor_semantic_1": 0.888, "skor_semantic_10": 0.868, "skor_semantic_terendah": 0.746},
        {"set": "A", "query_id": "Q3", "irisan_top10": 9, "skor_semantic_1": 0.907, "skor_semantic_10": 0.871, "skor_semantic_terendah": 0.760},
        {"set": "A", "query_id": "Q4", "irisan_top10": 6, "skor_semantic_1": 0.873, "skor_semantic_10": 0.832, "skor_semantic_terendah": 0.765},
        {"set": "A", "query_id": "Q5", "irisan_top10": 8, "skor_semantic_1": 0.861, "skor_semantic_10": 0.837, "skor_semantic_terendah": 0.743},
        {"set": "A", "query_id": "Q6", "irisan_top10": 9, "skor_semantic_1": 0.868, "skor_semantic_10": 0.850, "skor_semantic_terendah": 0.755},
        {"set": "A", "query_id": "Q7", "irisan_top10": 8, "skor_semantic_1": 0.889, "skor_semantic_10": 0.828, "skor_semantic_terendah": 0.752},
        {"set": "A", "query_id": "Q8", "irisan_top10": 6, "skor_semantic_1": 0.842, "skor_semantic_10": 0.816, "skor_semantic_terendah": 0.759},
        {"set": "A", "query_id": "Q9", "irisan_top10": 4, "skor_semantic_1": 0.872, "skor_semantic_10": 0.831, "skor_semantic_terendah": 0.764},
        {"set": "A", "query_id": "Q10", "irisan_top10": 6, "skor_semantic_1": 0.875, "skor_semantic_10": 0.834, "skor_semantic_terendah": 0.771},
        {"set": "A", "query_id": "Q11", "irisan_top10": 6, "skor_semantic_1": 0.882, "skor_semantic_10": 0.823, "skor_semantic_terendah": 0.747},
        {"set": "A", "query_id": "Q12", "irisan_top10": 4, "skor_semantic_1": 0.845, "skor_semantic_10": 0.822, "skor_semantic_terendah": 0.738},
        {"set": "A", "query_id": "Q13", "irisan_top10": 3, "skor_semantic_1": 0.815, "skor_semantic_10": 0.799, "skor_semantic_terendah": 0.745},
        {"set": "A", "query_id": "Q14", "irisan_top10": 4, "skor_semantic_1": 0.840, "skor_semantic_10": 0.817, "skor_semantic_terendah": 0.763},
        {"set": "A", "query_id": "Q15", "irisan_top10": 4, "skor_semantic_1": 0.833, "skor_semantic_10": 0.775, "skor_semantic_terendah": 0.701},
        {"set": "B", "query_id": "P1", "irisan_top10": 4, "skor_semantic_1": 0.835, "skor_semantic_10": 0.811, "skor_semantic_terendah": 0.735},
        {"set": "B", "query_id": "P2", "irisan_top10": 6, "skor_semantic_1": 0.849, "skor_semantic_10": 0.827, "skor_semantic_terendah": 0.744},
        {"set": "B", "query_id": "P3", "irisan_top10": 4, "skor_semantic_1": 0.849, "skor_semantic_10": 0.834, "skor_semantic_terendah": 0.754},
        {"set": "B", "query_id": "P4", "irisan_top10": 4, "skor_semantic_1": 0.828, "skor_semantic_10": 0.809, "skor_semantic_terendah": 0.744},
        {"set": "B", "query_id": "P5", "irisan_top10": 4, "skor_semantic_1": 0.854, "skor_semantic_10": 0.836, "skor_semantic_terendah": 0.751},
        {"set": "B", "query_id": "P6", "irisan_top10": 3, "skor_semantic_1": 0.842, "skor_semantic_10": 0.828, "skor_semantic_terendah": 0.750},
        {"set": "B", "query_id": "P7", "irisan_top10": 6, "skor_semantic_1": 0.837, "skor_semantic_10": 0.829, "skor_semantic_terendah": 0.756},
        {"set": "B", "query_id": "P8", "irisan_top10": 3, "skor_semantic_1": 0.855, "skor_semantic_10": 0.812, "skor_semantic_terendah": 0.746},
        {"set": "B", "query_id": "P9", "irisan_top10": 5, "skor_semantic_1": 0.847, "skor_semantic_10": 0.821, "skor_semantic_terendah": 0.753},
        {"set": "B", "query_id": "P10", "irisan_top10": 8, "skor_semantic_1": 0.876, "skor_semantic_10": 0.843, "skor_semantic_terendah": 0.766},
        {"set": "B", "query_id": "P11", "irisan_top10": 4, "skor_semantic_1": 0.872, "skor_semantic_10": 0.814, "skor_semantic_terendah": 0.745},
    ]
)

SNAPSHOT_CASE_STUDIES = {
    "Q13": {
        "set": "A",
        "query": "sabu",
        "bm25_terms": ["sabu"],
        "headline": "Query 1 Kata (Set A): BM25 jauh lebih tajam dibanding Semantic",
        "delta_ap": -0.557,
        "ap_bm25": 0.707,
        "ap_semantic": 0.150,
        "ap_hybrid": 0.471,
        "insight": (
            "Pada query satu kata tanpa konteks kalimat ('sabu'), vektor embedding Transformer kehilangan "
            "jangkar semantik spesifik sehingga dokumen acak seperti antrean haji (D233) dan rotasi KSAU (D91) "
            "masuk Top-5. Sebaliknya, BM25 langsung menargetkan berita yang eksplisit menyebut kata 'sabu'. "
            "Hybrid RRF menyelamatkan 4 dari 5 posisi teratas meski tetap terpengaruh ranking Semantic."
        ),
        "rows": {
            "BM25": [
                {"peringkat": 1, "doc_id": "D195", "skor": 5.626, "relevan": False, "judul": "Ditjenpas Jabar pindahkan 120 WBP Rutan Depok ke Nusakambangan"},
                {"peringkat": 2, "doc_id": "D300", "skor": 5.418, "relevan": True, "judul": "Operasi gabungan di Karang Bagu sita 51,58 gram sabu dan Rp2..."},
                {"peringkat": 3, "doc_id": "D135", "skor": 5.403, "relevan": True, "judul": "Polda Banten gagalkan peredaran 11 kg ganja dan sabu modus ekspedisi"},
                {"peringkat": 4, "doc_id": "D117", "skor": 5.326, "relevan": True, "judul": "BNNP NTB amankan empat orang dan 58,77 gram sabu di Sumbawa"},
                {"peringkat": 5, "doc_id": "D197", "skor": 5.216, "relevan": True, "judul": "Satgas Pamtas gagalkan penyelundupan 5,2 kilogram sabu"},
            ],
            "Semantic": [
                {"peringkat": 1, "doc_id": "D146", "skor": 0.815, "relevan": True, "judul": "Polisi telusuri jaringan narkoba internasional di Pasar Gaung Padang"},
                {"peringkat": 2, "doc_id": "D195", "skor": 0.814, "relevan": False, "judul": "Ditjenpas Jabar pindahkan 120 WBP Rutan Depok ke Nusakambangan"},
                {"peringkat": 3, "doc_id": "D233", "skor": 0.810, "relevan": False, "judul": "Cegah kecurangan antrean haji, pemerintah perkuat verifikasi data"},
                {"peringkat": 4, "doc_id": "D300", "skor": 0.806, "relevan": True, "judul": "Operasi gabungan di Karang Bagu sita 51,58 gram sabu dan Rp2..."},
                {"peringkat": 5, "doc_id": "D91", "skor": 0.806, "relevan": False, "judul": "KSAU rombak jajaran pejabat, empat posisi asisten berganti"},
            ],
            "Hybrid (RRF)": [
                {"peringkat": 1, "doc_id": "D195", "skor": 0.033, "relevan": False, "judul": "Ditjenpas Jabar pindahkan 120 WBP Rutan Depok ke Nusakambangan"},
                {"peringkat": 2, "doc_id": "D300", "skor": 0.032, "relevan": True, "judul": "Operasi gabungan di Karang Bagu sita 51,58 gram sabu dan Rp2..."},
                {"peringkat": 3, "doc_id": "D146", "skor": 0.032, "relevan": True, "judul": "Polisi telusuri jaringan narkoba internasional di Pasar Gaung Padang"},
                {"peringkat": 4, "doc_id": "D197", "skor": 0.027, "relevan": True, "judul": "Satgas Pamtas gagalkan penyelundupan 5,2 kilogram sabu"},
                {"peringkat": 5, "doc_id": "D70", "skor": 0.025, "relevan": True, "judul": "Polri gencarkan pemberantasan narkoba lewat operasi terpadu"},
            ],
        },
    },
    "P3": {
        "set": "B",
        "query": "wartawan berhak atas imbalan ketika tulisannya dipakai pihak lain",
        "bm25_terms": ["wartawan", "hak", "atas", "imbal", "tulis", "pakai"],
        "headline": "Query Parafrase (Set B): Semantic sempurna (1,000), BM25 jatuh ke 0,249",
        "delta_ap": +0.751,
        "ap_bm25": 0.249,
        "ap_semantic": 1.000,
        "ap_hybrid": 0.700,
        "insight": (
            "Query parafrase ini tidak memakai kata 'hak cipta' maupun 'jurnalistik', melainkan 'wartawan', "
            "'imbalan', dan 'tulisan'. BM25 tertipu oleh kata umum 'hak' (misalnya 'pencabutan hak politik' "
            "di D98 dan 'sertifikat elektronik' di D294). Semantic Search berhasil memetakan kedekatan makna "
            "antara 'wartawan + imbalan' dengan 'karya jurnalis + hak ekonomi + hak cipta' hingga 5/5 relevan."
        ),
        "rows": {
            "BM25": [
                {"peringkat": 1, "doc_id": "D294", "skor": 11.247, "relevan": False, "judul": "Akademisi: Sertifikat elektronik perlu ditopang kepastian hukum"},
                {"peringkat": 2, "doc_id": "D230", "skor": 9.437, "relevan": True, "judul": "Menkum dorong ASEAN satukan langkah lindungi karya jurnalistik"},
                {"peringkat": 3, "doc_id": "D245", "skor": 9.072, "relevan": True, "judul": "Menkum soroti hak cipta sebagai penopang jurnalisme digital"},
                {"peringkat": 4, "doc_id": "D248", "skor": 8.015, "relevan": True, "judul": "Menkum: Karya jurnalis penuhi syarat pelindungan hukum harus..."},
                {"peringkat": 5, "doc_id": "D98", "skor": 8.002, "relevan": False, "judul": "Bupati Rejang Lebong dituntut 5 tahun dan pencabutan hak politik"},
            ],
            "Semantic": [
                {"peringkat": 1, "doc_id": "D248", "skor": 0.849, "relevan": True, "judul": "Menkum: Karya jurnalis penuhi syarat pelindungan hukum harus..."},
                {"peringkat": 2, "doc_id": "D230", "skor": 0.849, "relevan": True, "judul": "Menkum dorong ASEAN satukan langkah lindungi karya jurnalistik"},
                {"peringkat": 3, "doc_id": "D226", "skor": 0.845, "relevan": True, "judul": "ANTARA apresiasi pemerintah perjuangkan hak cipta karya jurnalistik"},
                {"peringkat": 4, "doc_id": "D245", "skor": 0.845, "relevan": True, "judul": "Menkum soroti hak cipta sebagai penopang jurnalisme digital"},
                {"peringkat": 5, "doc_id": "D228", "skor": 0.844, "relevan": True, "judul": "Menkum: Karya jurnalis miliki hak ekonomi jika masuk rezim hak cipta"},
            ],
            "Hybrid (RRF)": [
                {"peringkat": 1, "doc_id": "D230", "skor": 0.032, "relevan": True, "judul": "Menkum dorong ASEAN satukan langkah lindungi karya jurnalistik"},
                {"peringkat": 2, "doc_id": "D248", "skor": 0.032, "relevan": True, "judul": "Menkum: Karya jurnalis penuhi syarat pelindungan hukum harus..."},
                {"peringkat": 3, "doc_id": "D245", "skor": 0.031, "relevan": True, "judul": "Menkum soroti hak cipta sebagai penopang jurnalisme digital"},
                {"peringkat": 4, "doc_id": "D228", "skor": 0.030, "relevan": True, "judul": "Menkum: Karya jurnalis miliki hak ekonomi jika masuk rezim hak cipta"},
                {"peringkat": 5, "doc_id": "D226", "skor": 0.028, "relevan": True, "judul": "ANTARA apresiasi pemerintah perjuangkan hak cipta karya jurnalistik"},
            ],
        },
    },
    "P7": {
        "set": "B",
        "query": "baku tembak tentara melawan kelompok separatis di wilayah timur Indonesia",
        "bm25_terms": ["baku", "tembak", "tentara", "lawan", "kelompok", "separatis", "wilayah", "timur", "indonesia"],
        "headline": "Query Parafrase (Set B): Semantic terkecoh asosiasi 'Timur Tengah' & militer umum",
        "delta_ap": -0.598,
        "ap_bm25": 0.888,
        "ap_semantic": 0.290,
        "ap_hybrid": 0.625,
        "insight": (
            "Meskipun ini query parafrase, Semantic Search terkecoh oleh kata 'timur' dan konteks konflik bersenjata "
            "sehingga menaikkan berita 'konflik di Timur Tengah' (D154) ke peringkat #1 dan 'kesiapan tempur di "
            "Perbatasan Kalbar' (D260) ke peringkat #2. BM25 tetap kuat (0,888) karena term 'tembak', 'kelompok', "
            "dan 'separatis' cocok kuat dengan berita kontak senjata TNI–OPM di Papua."
        ),
        "rows": {
            "BM25": [
                {"peringkat": 1, "doc_id": "D257", "skor": 16.393, "relevan": True, "judul": "Tiga anggota OPM tewas saat kontak senjata dengan TNI di Maybrat"},
                {"peringkat": 2, "doc_id": "D45", "skor": 15.075, "relevan": True, "judul": "KSAL apresiasi prajurit Marinir yang berhasil tumpas OPM"},
                {"peringkat": 3, "doc_id": "D12", "skor": 13.490, "relevan": False, "judul": "Profil 3 pegawai Dinas Pertanian Jayawijaya yang tewas ditembak"},
                {"peringkat": 4, "doc_id": "D237", "skor": 12.785, "relevan": True, "judul": "TNI: Komandan operasi OPM dan dua anggota tewas di Maybrat"},
                {"peringkat": 5, "doc_id": "D206", "skor": 10.877, "relevan": True, "judul": "Pangkogabwilhan III sebut intelijen dukung operasi keamanan"},
            ],
            "Semantic": [
                {"peringkat": 1, "doc_id": "D154", "skor": 0.837, "relevan": False, "judul": "Prabowo-El-Sisi anjurkan deeskalasi konflik di Timur Tengah"},
                {"peringkat": 2, "doc_id": "D260", "skor": 0.836, "relevan": False, "judul": "Menhan tekankan kesiapan tempur prajurit di Perbatasan Kalbar"},
                {"peringkat": 3, "doc_id": "D257", "skor": 0.836, "relevan": True, "judul": "Tiga anggota OPM tewas saat kontak senjata dengan TNI di Maybrat"},
                {"peringkat": 4, "doc_id": "D12", "skor": 0.835, "relevan": False, "judul": "Profil 3 pegawai Dinas Pertanian Jayawijaya yang tewas ditembak"},
                {"peringkat": 5, "doc_id": "D206", "skor": 0.834, "relevan": True, "judul": "Pangkogabwilhan III sebut intelijen dukung operasi keamanan"},
            ],
            "Hybrid (RRF)": [
                {"peringkat": 1, "doc_id": "D257", "skor": 0.032, "relevan": True, "judul": "Tiga anggota OPM tewas saat kontak senjata dengan TNI di Maybrat"},
                {"peringkat": 2, "doc_id": "D12", "skor": 0.031, "relevan": False, "judul": "Profil 3 pegawai Dinas Pertanian Jayawijaya yang tewas ditembak"},
                {"peringkat": 3, "doc_id": "D260", "skor": 0.031, "relevan": False, "judul": "Menhan tekankan kesiapan tempur prajurit di Perbatasan Kalbar"},
                {"peringkat": 4, "doc_id": "D206", "skor": 0.031, "relevan": True, "judul": "Pangkogabwilhan III sebut intelijen dukung operasi keamanan"},
                {"peringkat": 5, "doc_id": "D237", "skor": 0.031, "relevan": True, "judul": "TNI: Komandan operasi OPM dan dua anggota tewas di Maybrat"},
            ],
        },
    },
}

SNAPSHOT_UNJUDGED_SEMANTIC_OUTSIDE_CLASSIC = pd.DataFrame(
    [
        {"query_id": "Q5", "query": "peredaran narkoba jenis sabu", "doc_id": "D75", "judul": "Hukum kemarin, Sarang narkoba digerebek hingga pembubaran ibadah", "peringkat": 10},
        {"query_id": "Q7", "query": "kontak senjata TNI dengan OPM di Papua", "doc_id": "D271", "judul": 'Hukum kemarin, prajurit TNI terlibat "judol" hingga Plt Dirjenpas', "peringkat": 9},
        {"query_id": "Q7", "query": "kontak senjata TNI dengan OPM di Papua", "doc_id": "D207", "judul": "Politik kemarin, kasus Jeju hingga perlindungan ojol", "peringkat": 10},
        {"query_id": "Q8", "query": "perlindungan pengemudi ojek online", "doc_id": "D78", "judul": "Bareskrim gerak cepat tangkap komplotan curanmor usai terima aduan", "peringkat": 5},
        {"query_id": "Q8", "query": "perlindungan pengemudi ojek online", "doc_id": "D69", "judul": "Komnas HAM periksa dasar hukum penghapusan 486 konten usai demo", "peringkat": 7},
        {"query_id": "Q8", "query": "perlindungan pengemudi ojek online", "doc_id": "D297", "judul": "Polrestabes Bandung gencarkan patroli media sosial saat Operasi Antik", "peringkat": 9},
        {"query_id": "Q9", "query": "insiden penyiraman juru bicara PN Pati", "doc_id": "D271", "judul": 'Hukum kemarin, prajurit TNI terlibat "judol" hingga Plt Dirjenpas', "peringkat": 5},
        {"query_id": "Q9", "query": "insiden penyiraman juru bicara PN Pati", "doc_id": "D195", "judul": "Ditjenpas Jabar pindahkan 120 WBP Rutan Depok ke Nusakambangan", "peringkat": 6},
        {"query_id": "Q9", "query": "insiden penyiraman juru bicara PN Pati", "doc_id": "D55", "judul": "Zulhas tunjuk Mendag Budi Santoso pimpin PAN NTB", "peringkat": 7},
        {"query_id": "Q9", "query": "insiden penyiraman juru bicara PN Pati", "doc_id": "D71", "judul": "Hakim MNH disanksi nonpalu 1 tahun karena menikah siri tanpa izin", "peringkat": 8},
        {"query_id": "Q9", "query": "insiden penyiraman juru bicara PN Pati", "doc_id": "D136", "judul": "Eks Bupati Bengkulu Utara dituntut 4,5 tahun terkait izin tambang", "peringkat": 10},
        {"query_id": "Q10", "query": "rotasi dan mutasi pejabat Polri", "doc_id": "D223", "judul": 'Membaca transformasi Polri dalam visi "Polisi Bersama Masyarakat"', "peringkat": 7},
        {"query_id": "Q10", "query": "rotasi dan mutasi pejabat Polri", "doc_id": "D252", "judul": "Kejagung serahkan tersangka pengadaan motor listrik di BGN ke JPU", "peringkat": 9},
        {"query_id": "Q10", "query": "rotasi dan mutasi pejabat Polri", "doc_id": "D85", "judul": "Kapolda Jabar janji penegakan hukum adil dan transparan", "peringkat": 10},
        {"query_id": "Q11", "query": "prajurit TNI terlibat judi online", "doc_id": "D224", "judul": "KY: Insiden PN Pati jadi pengingat perlindungan terhadap hakim", "peringkat": 9},
        {"query_id": "Q13", "query": "sabu", "doc_id": "D233", "judul": "Cegah kecurangan antrean haji, pemerintah perkuat verifikasi data", "peringkat": 3},
        {"query_id": "Q13", "query": "sabu", "doc_id": "D91", "judul": "KSAU rombak jajaran pejabat, empat posisi asisten berganti", "peringkat": 5},
        {"query_id": "Q13", "query": "sabu", "doc_id": "D42", "judul": "Bursa Panglima TNI: Giliran matra atau kebutuhan strategis?", "peringkat": 6},
        {"query_id": "Q13", "query": "sabu", "doc_id": "D18", "judul": "Mengenal Sayuti Melik, sosok di balik pengetik teks Proklamasi", "peringkat": 7},
        {"query_id": "Q13", "query": "sabu", "doc_id": "D230", "judul": "Menkum dorong ASEAN satukan langkah lindungi karya jurnalistik", "peringkat": 8},
        {"query_id": "Q13", "query": "sabu", "doc_id": "D82", "judul": "DPRD Situbondo pertimbangkan tes urine jadi kegiatan rutin", "peringkat": 9},
        {"query_id": "Q13", "query": "sabu", "doc_id": "D265", "judul": "Wamenlu Anis Matta perkuat kemitraan strategis Indonesia-Bangladesh", "peringkat": 10},
        {"query_id": "Q14", "query": "nusakambangan", "doc_id": "D16", "judul": "Formasi 17-8-45 Paskibraka: Sejarah dan makna di baliknya", "peringkat": 4},
        {"query_id": "Q14", "query": "nusakambangan", "doc_id": "D218", "judul": "Hukum sepekan, MK soal ijazah Gibran hingga Satgas PKH serahkan uang", "peringkat": 6},
        {"query_id": "Q14", "query": "nusakambangan", "doc_id": "D212", "judul": "Dari RS Haji hingga Nias, Bobby bawa lima prioritas ke Bappenas", "peringkat": 7},
        {"query_id": "Q14", "query": "nusakambangan", "doc_id": "D76", "judul": "Menhut siapkan sanksi bagi 5-6 perusahaan lagi terkait karhutla", "peringkat": 8},
        {"query_id": "Q14", "query": "nusakambangan", "doc_id": "D289", "judul": "DPR RI dorong penegakan hukum terhadap pelaku karhutla di Sumsel", "peringkat": 9},
        {"query_id": "Q14", "query": "nusakambangan", "doc_id": "D260", "judul": "Menhan tekankan kesiapan tempur prajurit di Perbatasan Kalbar", "peringkat": 10},
        {"query_id": "Q15", "query": "ganja", "doc_id": "D172", "judul": "GANNAS: Penguatan rehabilitasi SAE cegah pengulangan pidana narkoba", "peringkat": 4},
        {"query_id": "Q15", "query": "ganja", "doc_id": "D146", "judul": "Polisi telusuri jaringan narkoba internasional di Pasar Gaung Padang", "peringkat": 5},
        {"query_id": "Q15", "query": "ganja", "doc_id": "D246", "judul": "Legislator dorong Polri tindak polisi gadungan catut nama polres-BNN", "peringkat": 7},
        {"query_id": "Q15", "query": "ganja", "doc_id": "D199", "judul": "Jutaan obat keras disita, Kapolda Jatim: Jawa Timur harus bersih", "peringkat": 8},
        {"query_id": "Q15", "query": "ganja", "doc_id": "D190", "judul": "Polisi usut jaringan penyelundupan 3,6 kg kokain cair di Bali", "peringkat": 9},
        {"query_id": "Q15", "query": "ganja", "doc_id": "D75", "judul": "Hukum kemarin, Sarang narkoba digerebek hingga pembubaran ibadah", "peringkat": 10},
    ]
)

SNAPSHOT_SAMPLE_INTERACTIVE = {
    "query": "penjara terlalu penuh",
    "metode": "Semantic",
    "hits": [
        {
            "rank": 1,
            "doc_id": "D174",
            "score": 0.8330,
            "title": "Hukum kemarin, dari mutasi Polri hingga perundungan di Telkom University",
            "category": "hukum",
            "url": "https://www.antaranews.com/berita/5781352/hukum-kemarin-dari-mutasi-polri-hingga-perundungan-di-telkom-university",
            "snippet": "Anggota Komisi XIII DPR RI Rieke Diah Pitaloka mendorong penerbitan peraturan presiden (perpres) tentang tata kelola pemasyarakatan terintegrasi sebagai salah satu upaya membenahi sistem pemasyarakatan.",
        },
        {
            "rank": 2,
            "doc_id": "D288",
            "score": 0.8259,
            "title": "Ditjenpas Jatim: Redistribusi warga binaan atasi over kapasitas lapas",
            "category": "hukum",
            "url": "https://www.antaranews.com/berita/5779054/ditjenpas-jatim-redistribusi-warga-binaan-atasi-over-kapasitas-lapas",
            "snippet": '"Kami tentu redistribusi, pemindahan dari satu unit pelaksana teknis atau UPT (Pemasyarakatan) dengan tingkat kepadatan tinggi ke UPT yang masih memungkinkan menerima (warga binaan)," kata Kepala Kanwil Ditjenpas Jawa Timur Kusnali di Lapas Kelas I Malang, Kota Malang, Jawa Timur, Jumat.',
        },
        {
            "rank": 3,
            "doc_id": "D296",
            "score": 0.8243,
            "title": "Yusril: Pembenahan Pemasyarakatan jadi perhatian serius",
            "category": "hukum",
            "url": "https://www.antaranews.com/berita/5778881/yusril-pembenahan-pemasyarakatan-jadi-perhatian-serius",
            "snippet": "Menteri Koordinator Hukum, HAM, Imigrasi dan Pemasyarakatan (Menko Kumham Imipas) Yusril Ihza Mahendra mengatakan pembenahan bidang Pemasyarakatan baik itu lapas dan rutan seluruh Indonesia menjadi perhatian serius pemerintah. Menko Kumham Imipas bersama kementerian dan lembaga terkait membahas ...",
        },
        {
            "rank": 4,
            "doc_id": "D272",
            "score": 0.8218,
            "title": "Yusril manfaatkan pulau kosong untuk rehabilitasi penyalahguna narkoba",
            "category": "hukum",
            "url": "https://www.antaranews.com/berita/5779468/yusril-manfaatkan-pulau-kosong-untuk-rehabilitasi-penyalahguna-narkoba",
            "snippet": "Menteri Koordinator Bidang Hukum, HAM, Imigrasi dan Pemasyarakatan (Menko Kumham Imipas) Yusril Ihza Mahendra berencana memanfaatkan keberadaan pulau-pulau kosong di Indonesia, menjadi tempat rehabilitasi bagi narapidana kasus penyalahgunaan dan peredaran gelap narkoba.",
        },
        {
            "rank": 5,
            "doc_id": "D135",
            "score": 0.8212,
            "title": "Polda Banten gagalkan peredaran 11 kg ganja dan sabu modus ekspedisi",
            "category": "hukum",
            "url": "https://www.antaranews.com/berita/5782378/polda-banten-gagalkan-peredaran-11-kg-ganja-dan-sabu-modus-ekspedisi",
            "snippet": "Atas perbuatannya, kedua tersangka dijerat Pasal 114 ayat (2) jo Pasal 111 ayat (2) jo Pasal 132 ayat (1) UU Nomor 35 Tahun 2009 tentang Narkotika dengan ancaman maksimal hukuman mati atau penjara seumur hidup.",
        },
    ],
}
