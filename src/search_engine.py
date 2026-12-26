"""Mesin Pencari Berita Nasional: TF-IDF (ltc.ltc), BM25, Semantic E5, dan Hybrid RRF.

Seluruh rumus pencocokan, tie-breaking, awalan E5 ('query: ' / 'passage: '), dan pencari
cuplikan paragraf terbaik mengikuti implementasi Tugas3_Semantic_Search.ipynb.
"""

from __future__ import annotations

import gzip
import json
import math
from collections import Counter
from dataclasses import dataclass
from pathlib import Path

import numpy as np
import pandas as pd

from src.config import DEFAULT_PARAMS, PROJECT_META
from src.text_processing import ClassicPreprocessor, clean_semantic_text


def _doc_sort_key(item: tuple[str, float]) -> tuple[float, int]:
    doc_id, score = item
    numeric_part = "".join(ch for ch in doc_id if ch.isdigit())
    doc_num = int(numeric_part) if numeric_part else 0
    return (-score, doc_num)


def sort_scores(score_map: dict[str, float]) -> list[tuple[str, float]]:
    """Urutkan skor menurun dengan tie-breaker doc_id numerik (identik fungsi `urut`)."""
    return sorted(score_map.items(), key=_doc_sort_key)


def reciprocal_rank_fusion(
    *ranked_lists: list[tuple[str, float]],
    k: int = DEFAULT_PARAMS["k_rrf"],
) -> list[tuple[str, float]]:
    """Reciprocal Rank Fusion (Cormack dkk., 2009): RRF(d) = sum(1 / (k + rank_i(d)))."""
    fused: Counter[str] = Counter()
    for ranked in ranked_lists:
        for rank, (doc_id, _) in enumerate(ranked, 1):
            fused[doc_id] += 1.0 / (k + rank)
    return sort_scores(dict(fused))


@dataclass
class SearchHit:
    rank: int
    doc_id: str
    score: float
    title: str
    category: str
    publish_date: str
    url: str
    snippet: str
    snippet_mode: str  # "semantic_paragraph" | "keyword_paragraph" | "lead_paragraph"
    is_relevant: bool | None = None
    bm25_rank: int | None = None
    semantic_rank: int | None = None


class RetrievalEngine:
    """Engine terpadu untuk TF-IDF, BM25, Semantic Search, dan Hybrid (RRF)."""

    def __init__(
        self,
        docs_df: pd.DataFrame,
        doc_embeddings: np.ndarray | None,
        preprocessor: ClassicPreprocessor,
        lexical_index_path: Path | None = None,
    ) -> None:
        self.docs_df = docs_df.reset_index(drop=True).copy()
        if "isi_bersih" not in self.docs_df.columns and "content" in self.docs_df.columns:
            self.docs_df["isi_bersih"] = self.docs_df["content"].map(clean_semantic_text)

        self.doc_ids: list[str] = self.docs_df["doc_id"].astype(str).tolist()
        self.doc_lookup: dict[str, dict] = {
            str(row["doc_id"]): row for row in self.docs_df.to_dict(orient="records")
        }
        self.preprocessor = preprocessor
        self.embeddings = (
            np.asarray(doc_embeddings, dtype=np.float32)
            if doc_embeddings is not None
            else None
        )

        # Indeks klasik (TF-IDF ltc.ltc + BM25): muat instan dari lexical_index.json.gz bila ada
        self.tokens: dict[str, list[str]] = {}
        self.doc_len: dict[str, int] = {}
        self.inverted_index: dict[str, dict[str, int]] = {}
        self.used_precomputed_lexical = False
        if lexical_index_path and lexical_index_path.exists():
            self._load_precomputed_lexical_index(lexical_index_path)
        else:
            self._build_lexical_index()

        # Cache paragraf & embedding paragraf per doc_id (lazy untuk kecepatan CPU)
        self._paragraphs_by_doc: dict[str, list[str]] = {}
        self._paragraph_emb_cache: dict[str, np.ndarray] = {}
        for doc_id, row in self.doc_lookup.items():
            raw_body = str(row.get("isi_bersih", "") or row.get("content", ""))
            paras = [p.strip() for p in raw_body.split("\n") if len(p.split()) >= 5]
            self._paragraphs_by_doc[doc_id] = paras

    def _load_precomputed_lexical_index(self, path: Path) -> None:
        """Muat bobot indeks TF-IDF & BM25 precomputed (< 0,03 detik, tanpa stemming ulang)."""
        with gzip.open(path, "rt", encoding="utf-8") as gz:
            data = json.load(gz)
        self.n_docs = int(data["n_docs"])
        self.avgdl = float(data["avgdl"])
        self.doc_len = {str(k): int(v) for k, v in data["doc_len"].items()}
        self.doc_norms = {str(k): float(v) for k, v in data["doc_norms"].items()}
        self.idf_tfidf = {str(k): float(v) for k, v in data["idf_tfidf"].items()}
        self.idf_bm25 = {str(k): float(v) for k, v in data["idf_bm25"].items()}
        self.inverted_index = {
            str(t): {str(d): int(tf) for d, tf in postings.items()}
            for t, postings in data["inv"].items()
        }
        self.used_precomputed_lexical = True

    def _build_lexical_index(self) -> None:
        text_col = "content" if "content" in self.docs_df.columns else "isi_bersih"
        for row in self.docs_df.itertuples(index=False):
            doc_id = str(getattr(row, "doc_id"))
            full_text = f"{getattr(row, 'title')}. {getattr(row, text_col)}"
            toks = self.preprocessor.preprocess(full_text)
            self.tokens[doc_id] = toks
            self.doc_len[doc_id] = len(toks)
            for term, tf in Counter(toks).items():
                self.inverted_index.setdefault(term, {})[doc_id] = tf

        self.n_docs = len(self.tokens)
        self.avgdl = sum(self.doc_len.values()) / max(self.n_docs, 1)

        # Precompute TF-IDF ltc.ltc IDF & document L2 norms
        self.idf_tfidf: dict[str, float] = {
            t: math.log10(self.n_docs / len(postings))
            for t, postings in self.inverted_index.items()
        }
        norm_sq: Counter[str] = Counter()
        for t, postings in self.inverted_index.items():
            idf = self.idf_tfidf[t]
            for d, tf in postings.items():
                w = (1.0 + math.log10(tf)) * idf
                norm_sq[d] += w * w
        self.doc_norms: dict[str, float] = {d: math.sqrt(v) for d, v in norm_sq.items()}

        # Precompute BM25 IDF
        self.idf_bm25: dict[str, float] = {
            t: math.log(1.0 + (self.n_docs - len(postings) + 0.5) / (len(postings) + 0.5))
            for t, postings in self.inverted_index.items()
        }

    def search_tfidf(self, query: str) -> list[tuple[str, float]]:
        q_terms = [t for t in self.preprocessor.preprocess(query) if t in self.inverted_index]
        if not q_terms:
            return []
        qv = {
            t: (1.0 + math.log10(c)) * self.idf_tfidf[t]
            for t, c in Counter(q_terms).items()
        }
        q_norm = math.sqrt(sum(w * w for w in qv.values()))
        if q_norm == 0:
            return []

        scores: Counter[str] = Counter()
        for t, wq in qv.items():
            idf = self.idf_tfidf[t]
            for d, tf in self.inverted_index[t].items():
                scores[d] += wq * (1.0 + math.log10(tf)) * idf

        return sort_scores(
            {d: val / (q_norm * self.doc_norms[d]) for d, val in scores.items() if val > 0}
        )

    def search_bm25(
        self,
        query: str,
        k1: float = DEFAULT_PARAMS["k1"],
        b: float = DEFAULT_PARAMS["b"],
    ) -> list[tuple[str, float]]:
        scores: Counter[str] = Counter()
        for t in dict.fromkeys(self.preprocessor.preprocess(query)):
            postings = self.inverted_index.get(t)
            if not postings:
                continue
            idf = self.idf_bm25[t]
            for d, tf in postings.items():
                denom = tf + k1 * (1.0 - b + b * self.doc_len[d] / self.avgdl)
                scores[d] += idf * tf * (k1 + 1.0) / denom
        return sort_scores(dict(scores))

    def search_semantic(
        self,
        query: str,
        query_vector: np.ndarray | None,
    ) -> list[tuple[str, float]]:
        if self.embeddings is None or query_vector is None:
            return []
        sims = (self.embeddings @ query_vector).astype(float)
        return sort_scores(dict(zip(self.doc_ids, sims.tolist())))

    def search_hybrid(
        self,
        query: str,
        query_vector: np.ndarray | None,
        k_rrf: int = DEFAULT_PARAMS["k_rrf"],
        k1: float = DEFAULT_PARAMS["k1"],
        b: float = DEFAULT_PARAMS["b"],
    ) -> tuple[list[tuple[str, float]], dict[str, int], dict[str, int]]:
        bm25_res = self.search_bm25(query, k1=k1, b=b)
        sem_res = self.search_semantic(query, query_vector)
        bm25_ranks = {d: i for i, (d, _) in enumerate(bm25_res, 1)}
        sem_ranks = {d: i for i, (d, _) in enumerate(sem_res, 1)}
        if not sem_res:
            return bm25_res, bm25_ranks, sem_ranks
        fused = reciprocal_rank_fusion(bm25_res, sem_res, k=k_rrf)
        return fused, bm25_ranks, sem_ranks

    def best_snippet(
        self,
        doc_id: str,
        query: str,
        query_vector: np.ndarray | None = None,
        encoder=None,
        max_chars: int = 310,
    ) -> tuple[str, str]:
        """Menemukan paragraf paling relevan (persis Cell 31 notebook: argmax cosine paragraf)."""
        row = self.doc_lookup.get(doc_id, {})
        title = str(row.get("title", ""))
        paras = self._paragraphs_by_doc.get(doc_id, [])

        if not paras:
            fallback = str(row.get("isi_bersih", "") or row.get("content", ""))
            return self._trim_snippet(fallback, max_chars), "lead_paragraph"

        # 1. Semantic paragraph matching (hanya untuk dokumen Top-K agar cepat di CPU)
        if query_vector is not None and encoder is not None:
            if doc_id not in self._paragraph_emb_cache:
                texts = [f"passage: {title}. {p}" for p in paras]
                self._paragraph_emb_cache[doc_id] = encoder.encode(
                    texts,
                    batch_size=16,
                    normalize_embeddings=True,
                    convert_to_numpy=True,
                    show_progress_bar=False,
                ).astype(np.float32)
            p_emb = self._paragraph_emb_cache[doc_id]
            best_idx = int(np.argmax(p_emb @ query_vector))
            return self._trim_snippet(paras[best_idx], max_chars), "semantic_paragraph"

        # 2. Fallback: paragraf dengan kecocokan term query terbanyak
        q_terms = set(self.preprocessor.preprocess(query))
        if q_terms:
            best_idx = 0
            best_hits = -1
            for idx, p in enumerate(paras):
                p_terms = set(self.preprocessor.preprocess(p))
                overlap = len(q_terms & p_terms)
                if overlap > best_hits:
                    best_hits = overlap
                    best_idx = idx
            if best_hits > 0:
                return self._trim_snippet(paras[best_idx], max_chars), "keyword_paragraph"

        return self._trim_snippet(paras[0], max_chars), "lead_paragraph"

    @staticmethod
    def _trim_snippet(text: str, max_chars: int = 310) -> str:
        text = " ".join(text.split())
        if len(text) <= max_chars:
            return text
        return text[:max_chars].rsplit(" ", 1)[0] + " ..."

    def format_hits(
        self,
        ranked: list[tuple[str, float]],
        query: str,
        top_k: int = 5,
        category_filter: str = "Semua",
        relevant_set: set[str] | None = None,
        query_vector: np.ndarray | None = None,
        encoder=None,
        bm25_ranks: dict[str, int] | None = None,
        semantic_ranks: dict[str, int] | None = None,
    ) -> list[SearchHit]:
        hits: list[SearchHit] = []
        for doc_id, score in ranked:
            row = self.doc_lookup.get(doc_id)
            if not row:
                continue
            cat = str(row.get("category", "")).strip()
            if category_filter != "Semua" and cat.lower() != category_filter.lower():
                continue

            snippet, snippet_mode = self.best_snippet(
                doc_id=doc_id,
                query=query,
                query_vector=query_vector,
                encoder=encoder,
            )
            hits.append(
                SearchHit(
                    rank=len(hits) + 1,
                    doc_id=doc_id,
                    score=float(score),
                    title=str(row.get("title", "")),
                    category=cat,
                    publish_date=str(row.get("publish_date", ""))[:10],
                    url=str(row.get("url", "")),
                    snippet=snippet,
                    snippet_mode=snippet_mode,
                    is_relevant=(doc_id in relevant_set) if relevant_set is not None else None,
                    bm25_rank=bm25_ranks.get(doc_id) if bm25_ranks else None,
                    semantic_rank=semantic_ranks.get(doc_id) if semantic_ranks else None,
                )
            )
            if len(hits) >= top_k:
                break
        return hits


def encode_e5_query(encoder, query: str) -> np.ndarray:
    """Encode satu query dengan awalan wajib 'query: ' dan normalisasi L2."""
    vec = encoder.encode(
        [f"query: {query}"],
        batch_size=1,
        normalize_embeddings=True,
        convert_to_numpy=True,
        show_progress_bar=False,
    )[0]
    return np.asarray(vec, dtype=np.float32)


def load_e5_model_object():
    """Memuat SentenceTransformer intfloat/multilingual-e5-small (max_seq_length=512)."""
    from sentence_transformers import SentenceTransformer
    import torch

    device = "cuda" if torch.cuda.is_available() else "cpu"
    model = SentenceTransformer(PROJECT_META["model_primary"], device=device)
    model.max_seq_length = DEFAULT_PARAMS["max_seq_length"]
    return model, device
