"""Builder payload data & HTML penuh untuk Ruang Baca 3D Three.js (Semantic Library).

Menyatukan seluruh data penelitian nyata dari `output/` (300 berita ANTARA News,
vektor L2-normalized `embeddings_dokumen.npy`, evaluasi Set A & B, 104 baris metrik per query,
1.018 baris Top-10, 8 konfigurasi sensitivitas, 26 irisan & skor E5, 105 dokumen pooling bias,
dan studi kasus Q13/P3/P7) ke dalam template interaktif Three.js (`src/templates/study_room.html`)
yang mengadaptasi konsep `https://library.jjangik.kr/`.
"""

from __future__ import annotations

import json
from pathlib import Path

import numpy as np
import streamlit as st

from src.config import DATA_DIR, PROJECT_META
from src.data_loader import ResearchBundle
from src.notebook_snapshot import SNAPSHOT_CASE_STUDIES
from src.text_processing import ABBREV

TEMPLATE_PATH = Path(__file__).resolve().parent / "templates" / "study_room.html"

BOOKS_CATALOG = [
    {
        "id": "search",
        "num": "01",
        "title": "Search",
        "subtitle": "Pencarian 300 Berita ANTARA News",
        "desc": "Cari langsung di 300 berita nasional memakai TF-IDF, BM25, Semantic E5, dan Hybrid RRF. Query uji penelitian tampil instan dengan transparansi token & cuplikan paragraf.",
        "metric": "300 Berita",
        "color": "#a98a5a",
        "ink": "#161412",
        "height": 1.04,
        "hint": "Ketik kata kunci atau pilih query uji · klik tombol Live E5 di kanan bawah untuk query bebas Transformer",
    },
    {
        "id": "compare",
        "num": "02",
        "title": "Compare",
        "subtitle": "Adu Peringkat BM25 vs Semantic vs Hybrid",
        "desc": "Bandingkan Top-10 tiga metode berdampingan untuk seluruh 26 query (Q1–Q15 & P1–P11), lengkap dengan lencana relevansi ground truth dan irisan dokumen.",
        "metric": "26 Query",
        "color": "#97784b",
        "ink": "#f1ece2",
        "height": 0.96,
        "hint": "Pilih query Set A (asli) atau Set B (parafrase) untuk membandingkan peringkat berdampingan",
    },
    {
        "id": "seta",
        "num": "03",
        "title": "Set A",
        "subtitle": "Evaluasi 15 Query Asli Tugas 2",
        "desc": "Pengujian utama pada 15 query kata kunci asli. BM25 memimpin dengan MAP@10 = 0,973 (cocok persis Tugas 2), sementara Semantic mencapai MRR@10 sempurna 1,000.",
        "metric": "BM25 0,973",
        "color": "#c9a679",
        "ink": "#161412",
        "height": 1.08,
        "hint": "Arahkan kursor pada batang grafik untuk detail metrik · tanda berlian menunjukkan batas atas teoretis",
    },
    {
        "id": "setb",
        "num": "04",
        "title": "Set B",
        "subtitle": "Evaluasi 11 Query Parafrase",
        "desc": "Uji lexical gap saat pengguna tidak memakai kata kunci berita. Hybrid Search (RRF k=60) keluar sebagai pemenang paling stabil dengan MAP@10 = 0,639 dan MRR@10 = 0,920.",
        "metric": "Hybrid 0,639",
        "color": "#d8c5a3",
        "ink": "#161412",
        "height": 0.93,
        "hint": "Bandingkan selisih AP@10 per query parafrase & hasil head-to-head Menang / Seri / Kalah",
    },
    {
        "id": "cases",
        "num": "05",
        "title": "Cases",
        "subtitle": "Studi Kasus Objektif Q13, P3 & P7",
        "desc": "Dipilih otomatis berdasarkan selisih AP@10 terbesar (tanpa cherry-picking): P3 menunjukkan keunggulan telak Semantic (+0,751), sedangkan Q13 dan P7 menunjukkan keunggulan BM25.",
        "metric": "Q13 · P3 · P7",
        "color": "#7b8a78",
        "ink": "#f1ece2",
        "height": 1.01,
        "hint": "Pilih tab Q13, P3, atau P7 untuk melihat mengapa suatu metode menang atau terkecoh",
    },
    {
        "id": "scores",
        "num": "06",
        "title": "Scores",
        "subtitle": "Irisan Top-10 & Sebaran Skor E5",
        "desc": "Membuktikan secara visual bahwa skor cosine model E5 selalu mengumpul di 0,70–0,91 hingga peringkat #300. Yang bermakna adalah urutannya, bukan angka skornya.",
        "metric": "0,70 – 0,91",
        "color": "#c8a352",
        "ink": "#161412",
        "height": 0.90,
        "hint": "Amati sempitnya rentang skor #1 vs #300 pada dumbbell plot — jangan pakai threshold mentah 0,80",
    },
    {
        "id": "tuning",
        "num": "07",
        "title": "Tuning",
        "subtitle": "Uji Sensitivitas 8 Konfigurasi",
        "desc": "Menguji ketahanan kesimpulan tanpa menyetel di data uji: Judul saja (anjlok ke 0,558), Per paragraf 4.206 chunk (naik ke 0,875 / 0,646), MiniLM 128 token, dan variasi k RRF.",
        "metric": "8 Konfigurasi",
        "color": "#cfc8ba",
        "ink": "#161412",
        "height": 1.06,
        "hint": "Ganti metrik (MAP@10, MRR@10, P@5, R@10) untuk mengecek ketahanan kesimpulan di 8 konfigurasi",
    },
    {
        "id": "bias",
        "num": "08",
        "title": "Bias",
        "subtitle": "Audit Pooling Bias (Belum Dinilai)",
        "desc": "Ground truth Tugas 2 dibuat lewat pooling klasik. Terdapat 57 pasangan Top-10 Semantic di luar ground truth (34 di antaranya bahkan tidak ada di Top-15 klasik).",
        "metric": "57 / 34 Kasus",
        "color": "#b47d56",
        "ink": "#f1ece2",
        "height": 0.94,
        "hint": "Filter berdasarkan metode dan query Set A untuk meninjau dokumen temuan baru Semantic",
    },
    {
        "id": "corpus",
        "num": "09",
        "title": "Corpus",
        "subtitle": "Arsip 300 Berita & Vektor 384-d",
        "desc": "Jelajahi seluruh 300 berita bersih ANTARA News (150 Politik, 150 Hukum), baca teks lengkap tanpa dateline, dan inspeksi bobot vektor L2-normalized dari embeddings_dokumen.npy.",
        "metric": "150P · 150H",
        "color": "#dcd4c4",
        "ink": "#161412",
        "height": 1.03,
        "hint": "Filter kategori atau cari judul · klik kartu berita untuk membaca isi lengkap & vektor 384-d",
    },
    {
        "id": "method",
        "num": "10",
        "title": "Method",
        "subtitle": "Pipeline Sastrawi, Rumus & Model E5",
        "desc": "Dokumentasi lengkap jalur prapemrosesan Tugas 2 vs 3, kamus 10 singkatan ABBREV, rumus TF-IDF, BM25, Cosine E5, Hybrid RRF, serta spesifikasi model intfloat/multilingual-e5-small.",
        "metric": "384d · 512 tok",
        "color": "#627387",
        "ink": "#f1ece2",
        "height": 0.97,
        "hint": "Tinjau perbandingan pipeline klasik vs neural, rumus matematis, dan daftar 26 kriteria relevansi",
    },
]


def _build_research_payload(bundle: ResearchBundle) -> dict:
    """Rakit payload JSON ringkas namun utuh dari seluruh berkas hasil_tugas3.zip."""
    # 1. Dokumen korpus (300 berita + cuplikan & pratinjau 8 dimensi embedding)
    docs_list: list[dict] = []
    if bundle.is_live_corpus and bundle.docs_df is not None:
        emb = bundle.embeddings
        for idx, row in enumerate(bundle.docs_df.itertuples(index=False)):
            body = str(getattr(row, "isi_bersih", "") or getattr(row, "content", ""))
            paras = [p.strip() for p in body.split("\n") if len(p.split()) >= 5]
            lead = paras[0] if paras else body[:320]
            if len(lead) > 300:
                lead = lead[:300].rsplit(" ", 1)[0] + " …"

            vec_preview = []
            vec_norm = 1.0
            if emb is not None and idx < len(emb):
                v = emb[idx]
                vec_preview = [round(float(x), 4) for x in v[:8]]
                vec_norm = round(float(np.linalg.norm(v)), 6)

            # Teks indeks kompak (judul + ~900 karakter isi bersih) untuk BM25/TF-IDF instan di browser
            docs_list.append(
                {
                    "id": str(getattr(row, "doc_id")),
                    "title": str(getattr(row, "title")),
                    "cat": str(getattr(row, "category", "")),
                    "date": str(getattr(row, "publish_date", ""))[:10],
                    "url": str(getattr(row, "url", "")),
                    "lead": lead,
                    "body": body[:2400],
                    "vec8": vec_preview,
                    "norm": vec_norm,
                }
            )

    # 2. Top-10 semua metode terkelompok per query_id -> metode -> list
    top10_map: dict[str, dict[str, list[dict]]] = {}
    if bundle.top10_all is not None and not bundle.top10_all.empty:
        for r in bundle.top10_all.itertuples(index=False):
            qid = str(r.query_id)
            m = str(r.metode)
            top10_map.setdefault(qid, {}).setdefault(m, []).append(
                {
                    "r": int(r.peringkat),
                    "id": str(r.doc_id),
                    "s": round(float(r.skor), 4),
                    "rel": bool(r.relevan),
                    "t": str(r.judul),
                }
            )

    # 3. Evaluasi rata-rata & per query
    eval_avg = []
    for r in bundle.eval_avg.itertuples(index=False):
        eval_avg.append(
            {
                "set": str(r.set),
                "metode": str(r.metode),
                "P@5": round(float(getattr(r, "_2", getattr(r, "P@5", 0.0))), 3)
                if not hasattr(r, "P@5")
                else round(float(getattr(r, "P@5")), 3),
            }
        )
    # Gunakan to_dict('records') agar nama kolom dengan '@' tidak berubah di itertuples
    eval_avg_records = [
        {
            "set": str(rec["set"]),
            "metode": str(rec["metode"]),
            "P@5": round(float(rec["P@5"]), 3),
            "R@5": round(float(rec["R@5"]), 3),
            "P@10": round(float(rec["P@10"]), 3),
            "R@10": round(float(rec["R@10"]), 3),
            "MRR@10": round(float(rec["MRR@10"]), 3),
            "MAP@10": round(float(rec["MAP@10"]), 3),
        }
        for rec in bundle.eval_avg.to_dict(orient="records")
    ]

    eval_pq_records = []
    if bundle.eval_per_query is not None:
        for rec in bundle.eval_per_query.to_dict(orient="records"):
            eval_pq_records.append(
                {
                    "set": str(rec["set"]),
                    "q": str(rec["query_id"]),
                    "m": str(rec["metode"]),
                    "P@5": round(float(rec["P@5"]), 3),
                    "R@5": round(float(rec["R@5"]), 3),
                    "P@10": round(float(rec["P@10"]), 3),
                    "R@10": round(float(rec["R@10"]), 3),
                    "MRR@10": round(float(rec["MRR@10"]), 3),
                    "MAP@10": round(float(rec["MAP@10"]), 3),
                }
            )

    ap_records = [
        {
            "set": str(rec["set"]),
            "q": str(rec["query_id"]),
            "text": str(rec["query"]),
            "TF-IDF": round(float(rec["TF-IDF"]), 3),
            "BM25": round(float(rec["BM25"]), 3),
            "Semantic": round(float(rec["Semantic"]), 3),
            "Hybrid (RRF)": round(float(rec["Hybrid (RRF)"]), 3),
        }
        for rec in bundle.ap_per_query.to_dict(orient="records")
    ]

    sens_records = [
        {
            "set": str(rec["set"]),
            "cfg": str(rec["konfigurasi"]),
            "P@5": round(float(rec["P@5"]), 3),
            "R@5": round(float(rec["R@5"]), 3),
            "P@10": round(float(rec["P@10"]), 3),
            "R@10": round(float(rec["R@10"]), 3),
            "MRR@10": round(float(rec["MRR@10"]), 3),
            "MAP@10": round(float(rec["MAP@10"]), 3),
        }
        for rec in bundle.sensitivity.to_dict(orient="records")
    ]

    win_loss_records = [
        {
            "set": str(rec["set"]),
            "pair": str(rec["pasangan"]),
            "w": int(rec["menang"]),
            "t": int(rec["seri"]),
            "l": int(rec["kalah"]),
        }
        for rec in bundle.win_loss.to_dict(orient="records")
    ]

    overlap_records = [
        {
            "set": str(rec["set"]),
            "q": str(rec["query_id"]),
            "ov": int(rec["irisan_top10"]),
            "s1": round(float(rec["skor_semantic_1"]), 3),
            "s10": round(float(rec["skor_semantic_10"]), 3),
            "smin": round(float(rec["skor_semantic_terendah"]), 3),
        }
        for rec in bundle.overlap_scores.to_dict(orient="records")
    ]

    unjudged_records = []
    for rec in bundle.unjudged_docs.to_dict(orient="records"):
        unjudged_records.append(
            {
                "q": str(rec["query_id"]),
                "qt": str(rec["query"]),
                "id": str(rec["doc_id"]),
                "t": str(rec["judul"]),
                "m": str(rec.get("metode", "Semantic")),
                "r": int(rec["peringkat"]),
                "c15": str(rec.get("di_top15_klasik", "tidak")),
            }
        )

    queries_a = [
        {
            "q": str(rec["query_id"]),
            "text": str(rec["query"]),
            "jenis": str(rec.get("jenis", "umum")),
            "n_rel": int(rec.get("n_relevan", 0)),
            "kriteria": str(rec.get("kriteria_relevansi", "")),
        }
        for rec in bundle.queries_a.to_dict(orient="records")
    ]
    queries_b = [
        {
            "q": str(rec["query_id"]),
            "text": str(rec["query"]),
            "sumber": str(rec.get("sumber", "")),
            "asal": str(rec.get("query_asal", "")),
            "n_rel": int(rec.get("n_relevan", 0)),
        }
        for rec in bundle.queries_b.to_dict(orient="records")
    ]

    tmax_records = [
        {
            "set": str(rec["set"]),
            "P@5": round(float(rec["P@5"]), 3),
            "P@10": round(float(rec["P@10"]), 3),
            "R@5": round(float(rec["R@5"]), 3),
            "R@10": round(float(rec["R@10"]), 3),
        }
        for rec in bundle.theoretical_max.to_dict(orient="records")
    ]

    stem_cache_compact: dict[str, str] = {}
    sc_path = DATA_DIR / "stem_cache.json"
    if sc_path.exists():
        try:
            raw_sc = json.loads(sc_path.read_text(encoding="utf-8"))
            stem_cache_compact = {str(k): str(v) for k, v in raw_sc.items() if k != v}
        except Exception:
            stem_cache_compact = {}

    return {
        "meta": PROJECT_META,
        "info": bundle.info,
        "books": BOOKS_CATALOG,
        "docs": docs_list,
        "queriesA": queries_a,
        "queriesB": queries_b,
        "evalAvg": eval_avg_records,
        "evalPerQuery": eval_pq_records,
        "ap": ap_records,
        "tmax": tmax_records,
        "winLoss": win_loss_records,
        "sens": sens_records,
        "overlap": overlap_records,
        "unjudged": unjudged_records,
        "top10": top10_map,
        "cases": SNAPSHOT_CASE_STUDIES,
        "abbrev": ABBREV,
        "stemCache": stem_cache_compact,
    }


@st.cache_data(show_spinner=False)
def render_study_room_html(_signature: str) -> str:
    """Bangun HTML mandiri Ruang Baca 3D dengan data penelitian nyata ter-embed."""
    from src.data_loader import load_research_bundle

    bundle = load_research_bundle()
    payload = _build_research_payload(bundle)
    # Hindari urutan </script> mentah di dalam JSON agar HTML selalu valid
    json_str = json.dumps(payload, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
    template = TEMPLATE_PATH.read_text(encoding="utf-8")
    return template.replace("__RESEARCH_DATA_JSON__", json_str)
