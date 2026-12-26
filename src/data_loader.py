"""Data loader terpadu: memuat artefak output/ & data/ lokal, mendukung upload ZIP,
memakai bobot embedding & parameter resmi penelitian (hasil_tugas3.zip), dan fallback
aman ke snapshot terverifikasi apabila berkas belum tersedia.
"""

from __future__ import annotations

import io
import json
import zipfile
from dataclasses import dataclass
from pathlib import Path

import numpy as np
import pandas as pd
import streamlit as st

from src.config import (
    DATA_DIR,
    METHODS,
    OPTIONAL_DATA_FILES,
    OUTPUT_DIR,
    OUTPUT_FILES_EXPECTED,
    REQUIRED_DATA_FILES,
)
from src.notebook_snapshot import (
    SNAPSHOT_AP_PER_QUERY,
    SNAPSHOT_EVAL_AVG,
    SNAPSHOT_INFO,
    SNAPSHOT_OVERLAP_SCORES,
    SNAPSHOT_QUERIES_A,
    SNAPSHOT_QUERIES_B,
    SNAPSHOT_SENSITIVITY,
    SNAPSHOT_THEORETICAL_MAX,
    SNAPSHOT_UNJUDGED_SEMANTIC_OUTSIDE_CLASSIC,
    SNAPSHOT_WIN_LOSS,
)
from src.search_engine import RetrievalEngine, load_e5_model_object
from src.text_processing import ClassicPreprocessor


@dataclass
class ResearchBundle:
    is_live_corpus: bool
    has_embeddings: bool
    has_ground_truth: bool
    ground_truth_source: str  # "queries_csv" | "top10_csv" | "none"
    source_mode: str  # "live" | "partial" | "snapshot"
    info: dict
    docs_df: pd.DataFrame | None
    embeddings: np.ndarray | None
    queries_a: pd.DataFrame
    queries_b: pd.DataFrame
    relevance_map: dict[str, set[str]]
    known_judged_map: dict[str, dict[str, bool]]
    query_text_map: dict[str, str]
    eval_avg: pd.DataFrame
    eval_per_query: pd.DataFrame | None
    ap_per_query: pd.DataFrame
    win_loss: pd.DataFrame
    sensitivity: pd.DataFrame
    overlap_scores: pd.DataFrame
    unjudged_docs: pd.DataFrame
    top10_all: pd.DataFrame | None
    theoretical_max: pd.DataFrame
    fig_evaluasi_path: Path | None
    file_status: dict[str, dict[str, bool]]


def inspect_workspace_files() -> dict[str, dict[str, bool]]:
    data_status = {
        fname: (DATA_DIR / fname).exists()
        for fname in (REQUIRED_DATA_FILES + OPTIONAL_DATA_FILES)
    }
    output_status = {
        fname: (OUTPUT_DIR / fname).exists() for fname in OUTPUT_FILES_EXPECTED
    }
    return {"data": data_status, "output": output_status}


def extract_uploaded_zip(uploaded_bytes: bytes) -> list[str]:
    """Ekstrak hasil_tugas3.zip atau data_tugas3.zip dari upload UI ke folder data/ & output/."""
    DATA_DIR.mkdir(exist_ok=True)
    OUTPUT_DIR.mkdir(exist_ok=True)
    known_data = set(REQUIRED_DATA_FILES + OPTIONAL_DATA_FILES)
    known_out = set(OUTPUT_FILES_EXPECTED + ["fig_evaluasi.png"])
    extracted: list[str] = []

    with zipfile.ZipFile(io.BytesIO(uploaded_bytes), "r") as zf:
        for member in zf.infolist():
            if member.is_dir():
                continue
            name = Path(member.filename).name
            if not name or name.startswith("."):
                continue
            if name in known_out or member.filename.startswith("output/"):
                target = OUTPUT_DIR / name
            elif name in known_data or member.filename.startswith("data/"):
                target = DATA_DIR / name
            else:
                continue
            with zf.open(member) as src, open(target, "wb") as dst:
                dst.write(src.read())
            extracted.append(f"{target.parent.name}/{target.name}")

    return extracted


@st.cache_data(show_spinner=False)
def load_research_bundle() -> ResearchBundle:
    file_status = inspect_workspace_files()

    # 1. Info JSON (parameter resmi penelitian: model, k1, b, k_rrf, dsb.)
    info_path = OUTPUT_DIR / "info.json"
    info = dict(SNAPSHOT_INFO)
    if info_path.exists():
        try:
            loaded_info = json.loads(info_path.read_text(encoding="utf-8"))
            info.update(loaded_info)
        except Exception:
            pass

    # 2. Dokumen korpus (300 berita ANTARA News)
    docs_df = None
    meta_path = OUTPUT_DIR / "metadata_dokumen.csv"
    raw_ds_path = DATA_DIR / "dataset_berita_nasional.csv"
    if meta_path.exists():
        docs_df = pd.read_csv(meta_path)
    elif raw_ds_path.exists():
        docs_df = pd.read_csv(raw_ds_path)

    # Perbarui statistik korpus secara langsung dari metadata_dokumen.csv jika ada
    if docs_df is not None and not docs_df.empty:
        body_col = "isi_bersih" if "isi_bersih" in docs_df.columns else "content"
        word_counts = docs_df[body_col].fillna("").astype(str).str.split().str.len()
        cats = docs_df["category"].fillna("").astype(str).str.lower().value_counts().to_dict()
        dates = docs_df["publish_date"].fillna("").astype(str)
        audit = dict(info.get("corpus_audit", SNAPSHOT_INFO["corpus_audit"]))
        audit.update(
            {
                "jumlah_dokumen_dipakai": int(len(docs_df)),
                "politik": int(cats.get("politik", audit.get("politik", 150))),
                "hukum": int(cats.get("hukum", audit.get("hukum", 150))),
                "rata_kata": round(float(word_counts.mean()), 1),
                "median_kata": round(float(word_counts.median()), 1),
                "min_kata": int(word_counts.min()),
                "maks_kata": int(word_counts.max()),
                "terbit_paling_awal": str(dates.min())[:10] if len(dates) else audit.get("terbit_paling_awal", ""),
                "terbit_paling_akhir": str(dates.max())[:10] if len(dates) else audit.get("terbit_paling_akhir", ""),
            }
        )
        info["corpus_audit"] = audit

    # 3. Bobot embedding dokumen hasil penelitian (300 x 384 float32 L2-normalized)
    emb_path = OUTPUT_DIR / "embeddings_dokumen.npy"
    embeddings = np.load(emb_path).astype(np.float32) if emb_path.exists() else None

    # 4. Top-10 semua metode (juga memuat label relevansi ground truth per doc_id!)
    top10_path = OUTPUT_DIR / "top10_semua_metode.csv"
    top10_all = pd.read_csv(top10_path) if top10_path.exists() else None

    # 5. Queries & Ground Truth
    qa_path = DATA_DIR / "queries.csv"
    qb_path = DATA_DIR / "queries_parafrase.csv"
    relevance_map: dict[str, set[str]] = {}
    known_judged_map: dict[str, dict[str, bool]] = {}
    has_ground_truth = False
    ground_truth_source = "none"

    if qa_path.exists():
        qa = pd.read_csv(qa_path)
        if "relevant_docs" in qa.columns:
            for r in qa.itertuples(index=False):
                relevance_map[str(r.query_id)] = set(str(r.relevant_docs).split())
            qa["n_relevan"] = qa["query_id"].map(lambda q: len(relevance_map.get(str(q), set())))
            has_ground_truth = True
            ground_truth_source = "queries_csv"
    else:
        qa = SNAPSHOT_QUERIES_A.copy()

    if qb_path.exists():
        qb = pd.read_csv(qb_path)
        qa_map = dict(zip(qa["query_id"], qa["query"]))
        qb["query_asal"] = qb["sumber"].map(qa_map)
        if ground_truth_source == "queries_csv":
            for r in qb.itertuples(index=False):
                relevance_map[str(r.query_id)] = relevance_map.get(str(r.sumber), set())
            qb["n_relevan"] = qb["query_id"].map(lambda q: len(relevance_map.get(str(q), set())))
        elif "n_relevan" not in qb.columns:
            qb["n_relevan"] = qb["sumber"].map(dict(zip(qa["query_id"], qa["n_relevan"])))
    else:
        qb = SNAPSHOT_QUERIES_B.copy()

    # Jika queries.csv belum ada namun top10_semua_metode.csv tersedia, ekstrak label GT yang diketahui
    if top10_all is not None and {"query_id", "doc_id", "relevan"}.issubset(top10_all.columns):
        for r in top10_all.itertuples(index=False):
            qid = str(r.query_id)
            did = str(r.doc_id)
            rel_val = bool(r.relevan)
            known_judged_map.setdefault(qid, {})[did] = rel_val
            if ground_truth_source != "queries_csv" and rel_val:
                relevance_map.setdefault(qid, set()).add(did)
        if ground_truth_source != "queries_csv" and relevance_map:
            has_ground_truth = True
            ground_truth_source = "top10_csv"

    query_text_map = dict(zip(qa["query_id"], qa["query"])) | dict(zip(qb["query_id"], qb["query"]))

    # 6. Evaluasi rata-rata
    avg_path = OUTPUT_DIR / "evaluasi_rata2.csv"
    if avg_path.exists():
        eval_avg = pd.read_csv(avg_path)
        if "metode" not in eval_avg.columns:
            eval_avg = eval_avg.rename(columns={eval_avg.columns[0]: "metode"})
    else:
        eval_avg = SNAPSHOT_EVAL_AVG.copy()

    # 7. Evaluasi per query + AP@10 pivot
    ev_path = OUTPUT_DIR / "evaluasi_per_query.csv"
    eval_per_query = pd.read_csv(ev_path) if ev_path.exists() else None
    if eval_per_query is not None and {"query_id", "metode", "MAP@10"}.issubset(eval_per_query.columns):
        piv = (
            eval_per_query.pivot(index="query_id", columns="metode", values="MAP@10")
            .reindex(index=list(query_text_map.keys()), columns=METHODS)
            .reset_index()
        )
        piv.insert(0, "set", piv["query_id"].map(lambda q: "A" if str(q).startswith("Q") else "B"))
        piv.insert(2, "query", piv["query_id"].map(query_text_map))
        ap_per_query = piv
    else:
        ap_per_query = SNAPSHOT_AP_PER_QUERY.copy()

    # 8. Menang/Kalah, Sensitivitas, Irisan/Skor, Dokumen Belum Dinilai
    mk_path = OUTPUT_DIR / "menang_kalah.csv"
    win_loss = pd.read_csv(mk_path) if mk_path.exists() else SNAPSHOT_WIN_LOSS.copy()

    sens_path = OUTPUT_DIR / "sensitivitas.csv"
    sensitivity = pd.read_csv(sens_path) if sens_path.exists() else SNAPSHOT_SENSITIVITY.copy()

    iris_path = OUTPUT_DIR / "irisan_skor.csv"
    overlap_scores = pd.read_csv(iris_path) if iris_path.exists() else SNAPSHOT_OVERLAP_SCORES.copy()

    unjudged_path = OUTPUT_DIR / "dokumen_perlu_diperiksa.csv"
    unjudged_docs = (
        pd.read_csv(unjudged_path)
        if unjudged_path.exists()
        else SNAPSHOT_UNJUDGED_SEMANTIC_OUTSIDE_CLASSIC.copy()
    )

    fig_path = OUTPUT_DIR / "fig_evaluasi.png"
    fig_evaluasi_path = fig_path if fig_path.exists() else None

    is_live_corpus = docs_df is not None and len(docs_df) > 0
    has_embeddings = embeddings is not None and is_live_corpus and len(embeddings) == len(docs_df)

    if is_live_corpus and has_embeddings:
        source_mode = "live"
    elif is_live_corpus or top10_all is not None:
        source_mode = "partial"
    else:
        source_mode = "snapshot"

    return ResearchBundle(
        is_live_corpus=is_live_corpus,
        has_embeddings=has_embeddings,
        has_ground_truth=has_ground_truth,
        ground_truth_source=ground_truth_source,
        source_mode=source_mode,
        info=info,
        docs_df=docs_df,
        embeddings=embeddings,
        queries_a=qa,
        queries_b=qb,
        relevance_map=relevance_map,
        known_judged_map=known_judged_map,
        query_text_map=query_text_map,
        eval_avg=eval_avg,
        eval_per_query=eval_per_query,
        ap_per_query=ap_per_query,
        win_loss=win_loss,
        sensitivity=sensitivity,
        overlap_scores=overlap_scores,
        unjudged_docs=unjudged_docs,
        top10_all=top10_all,
        theoretical_max=SNAPSHOT_THEORETICAL_MAX.copy(),
        fig_evaluasi_path=fig_evaluasi_path,
        file_status=file_status,
    )


@st.cache_resource(show_spinner="Memuat bobot indeks TF-IDF & BM25...")
def get_retrieval_engine(corpus_signature: str) -> RetrievalEngine | None:
    """Bangun RetrievalEngine memakai bobot embedding & indeks leksikal precomputed."""
    _ = corpus_signature
    bundle = load_research_bundle()
    if not bundle.is_live_corpus or bundle.docs_df is None:
        return None
    stem_cache_path = DATA_DIR / "stem_cache.json"
    lexical_index_path = OUTPUT_DIR / "lexical_index.json.gz"
    preprocessor = ClassicPreprocessor(stem_cache_path=stem_cache_path)
    return RetrievalEngine(
        docs_df=bundle.docs_df,
        doc_embeddings=bundle.embeddings,
        preprocessor=preprocessor,
        lexical_index_path=lexical_index_path,
    )


@st.cache_resource(show_spinner="Memuat encoder intfloat/multilingual-e5-small...")
def get_semantic_encoder():
    """Lazy-load encoder query E5 (pasangan resmi embeddings_dokumen.npy)."""
    try:
        model, device = load_e5_model_object()
        return model, device, None
    except Exception as exc:
        return None, "cpu", str(exc)


def clear_all_caches() -> None:
    load_research_bundle.clear()
    get_retrieval_engine.clear()
