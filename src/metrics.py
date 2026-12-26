"""Fungsi metrik evaluasi Temu Kembali Informasi (Bagian 6 Tugas 3)."""

from __future__ import annotations

import numpy as np


def compute_query_metrics(
    ranked_results: list[tuple[str, float]],
    relevant_docs: set[str],
) -> dict[str, float]:
    """Menghitung P@5, R@5, P@10, R@10, MRR@10, MAP@10 identik dengan Cell 20 notebook."""
    if not relevant_docs:
        return {k: 0.0 for k in ("P@5", "R@5", "P@10", "R@10", "MRR@10", "MAP@10")}

    top10 = [doc_id for doc_id, _ in ranked_results[:10]]
    hits = [doc_id in relevant_docs for doc_id in top10]

    out: dict[str, float] = {}
    for k in (5, 10):
        out[f"P@{k}"] = sum(hits[:k]) / k
        out[f"R@{k}"] = sum(hits[:k]) / len(relevant_docs)

    out["MRR@10"] = next((1.0 / i for i, hit in enumerate(hits, 1) if hit), 0.0)
    denom = min(len(relevant_docs), 10)
    out["MAP@10"] = (
        sum(sum(hits[:i]) / i for i, hit in enumerate(hits, 1) if hit) / denom
        if denom > 0
        else 0.0
    )
    return out


def compute_theoretical_upper_bound(
    query_ids: list[str],
    relevance_map: dict[str, set[str]],
) -> dict[str, float]:
    """Batas atas teoretis P@5, P@10, R@5, R@10 berdasarkan jumlah dokumen relevan per query."""
    bounds: dict[str, float] = {}
    for k in (5, 10):
        bounds[f"P@{k}"] = float(
            np.mean([min(len(relevance_map[q]), k) / k for q in query_ids])
        )
        bounds[f"R@{k}"] = float(
            np.mean(
                [min(len(relevance_map[q]), k) / max(len(relevance_map[q]), 1) for q in query_ids]
            )
        )
    return bounds
