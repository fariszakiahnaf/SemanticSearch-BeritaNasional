"""Membangun indeks leksikal precomputed (TF-IDF ltc.ltc + BM25) dari data Tugas 2.

Menggunakan `data/dataset_preprocessed.csv` (bila identik dengan Tugas 3) atau
`data/dataset_berita_nasional.csv` + `data/stem_cache.json` sehingga server web
Streamlit dapat memuat seluruh bobot indeks TF-IDF & BM25 dalam < 0,03 detik tanpa
menjalankan Sastrawi saat startup.

Hasil disimpan ke `output/lexical_index.json.gz`.
"""

from __future__ import annotations

import gzip
import json
import math
import sys
from collections import Counter
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from src.text_processing import ClassicPreprocessor  # noqa: E402

DATA_DIR = ROOT / "data"
OUTPUT_DIR = ROOT / "output"


def build_from_tokens(tokens_by_doc: dict[str, list[str]]) -> dict:
    n_docs = len(tokens_by_doc)
    doc_len = {d: len(ts) for d, ts in tokens_by_doc.items()}
    avgdl = sum(doc_len.values()) / max(n_docs, 1)

    inv: dict[str, dict[str, int]] = {}
    for d, ts in tokens_by_doc.items():
        for t, tf in Counter(ts).items():
            inv.setdefault(t, {})[d] = tf

    idf_tfidf = {t: math.log10(n_docs / len(p)) for t, p in inv.items()}
    norm_sq: Counter[str] = Counter()
    for t, p in inv.items():
        idf = idf_tfidf[t]
        for d, tf in p.items():
            w = (1.0 + math.log10(tf)) * idf
            norm_sq[d] += w * w
    doc_norms = {d: math.sqrt(v) for d, v in norm_sq.items()}

    idf_bm25 = {
        t: math.log(1.0 + (n_docs - len(p) + 0.5) / (len(p) + 0.5))
        for t, p in inv.items()
    }

    return {
        "n_docs": n_docs,
        "kosakata": len(inv),
        "avgdl": avgdl,
        "doc_len": doc_len,
        "doc_norms": doc_norms,
        "idf_tfidf": idf_tfidf,
        "idf_bm25": idf_bm25,
        "inv": inv,
    }


def main() -> None:
    prep_path = DATA_DIR / "dataset_preprocessed.csv"
    raw_path = DATA_DIR / "dataset_berita_nasional.csv"
    stem_cache_path = DATA_DIR / "stem_cache.json"
    top10_path = OUTPUT_DIR / "top10_semua_metode.csv"
    info_path = OUTPUT_DIR / "info.json"

    target_info = json.loads(info_path.read_text(encoding="utf-8")) if info_path.exists() else {}
    target_vocab = target_info.get("kosakata", 6389)
    target_avgdl = target_info.get("avgdl", 268.6933)

    # Prioritas 1: tokenisasi persis dari dataset_berita_nasional.csv + stem_cache.json (Cell 12)
    # Prioritas 2: dataset_preprocessed.csv (jika persis cocok dengan target_vocab/avgdl)
    chosen_source = ""
    chosen_index = None

    if prep_path.exists():
        dfp = pd.read_csv(prep_path)
        toks_prep = {str(r.doc_id): str(r.tokens).split() for r in dfp.itertuples(index=False)}
        idx_prep = build_from_tokens(toks_prep)
        print(f"[A] dataset_preprocessed.csv -> vocab={idx_prep['kosakata']:,}, avgdl={idx_prep['avgdl']:.4f}")
        if abs(idx_prep["avgdl"] - target_avgdl) < 1.0 and abs(idx_prep["kosakata"] - target_vocab) < 50:
            chosen_index = idx_prep
            chosen_source = "dataset_preprocessed.csv"

    if chosen_index is None and raw_path.exists():
        df_raw = pd.read_csv(raw_path)
        prep = ClassicPreprocessor(stem_cache_path=stem_cache_path)
        toks_raw = {
            str(r.doc_id): prep.preprocess(f"{r.title}. {r.content}")
            for r in df_raw.itertuples(index=False)
        }
        idx_raw = build_from_tokens(toks_raw)
        print(f"[B] dataset_berita_nasional + stem_cache -> vocab={idx_raw['kosakata']:,}, avgdl={idx_raw['avgdl']:.4f}")
        chosen_index = idx_raw
        chosen_source = "dataset_berita_nasional.csv + stem_cache.json"

    assert chosen_index is not None, "Dataset untuk membangun indeks leksikal tidak ditemukan!"
    chosen_index["source"] = chosen_source

    # Verifikasi kecocokan skor BM25 & TF-IDF terhadap top10_semua_metode.csv (Q1)
    if top10_path.exists():
        top10 = pd.read_csv(top10_path)
        q1_bm = top10[(top10["query_id"] == "Q1") & (top10["metode"] == "BM25")].sort_values("peringkat")
        q1_tf = top10[(top10["query_id"] == "Q1") & (top10["metode"] == "TF-IDF")].sort_values("peringkat")
        prep_q = ClassicPreprocessor(stem_cache_path=stem_cache_path)
        q_terms = list(dict.fromkeys(prep_q.preprocess("penanganan kebakaran hutan dan lahan")))
        inv = chosen_index["inv"]
        idf_b = chosen_index["idf_bm25"]
        doc_len = chosen_index["doc_len"]
        avgdl = chosen_index["avgdl"]
        s = Counter()
        for t in q_terms:
            for d, tf in inv.get(t, {}).items():
                s[d] += idf_b[t] * tf * 2.2 / (tf + 1.2 * (0.25 + 0.75 * doc_len[d] / avgdl))
        top5_calc = [d for d, _ in sorted(s.items(), key=lambda x: (-x[1], int(x[0][1:])))[:5]]
        top5_ref = q1_bm["doc_id"].tolist()[:5]
        print(f"[VERIFY Q1 BM25] calc={top5_calc} vs ref={top5_ref}")
        print(f"[VERIFY Q1 TF-IDF ref top1] {q1_tf.iloc[0]['doc_id']} ({q1_tf.iloc[0]['skor']:.4f})")

    out_path = OUTPUT_DIR / "lexical_index.json.gz"
    with gzip.open(out_path, "wt", encoding="utf-8") as gz:
        json.dump(chosen_index, gz, ensure_ascii=False, separators=(",", ":"))

    size_kb = out_path.stat().st_size / 1024
    print(f"[OK] Saved {out_path} ({size_kb:.1f} KB) from {chosen_source}")


if __name__ == "__main__":
    main()
