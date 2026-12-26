"""Halaman 04: Analisis — Studi Kasus Q13/P3/P7, Sebaran Skor E5, Uji Sensitivitas, & Pooling Bias."""

from __future__ import annotations

import html
import streamlit as st

from src.charts import (
    chart_overlap_bm25_semantic,
    chart_semantic_score_range,
    chart_sensitivity_comparison,
)
from src.config import METRIC_COLUMNS, METHOD_COLORS
from src.data_loader import ResearchBundle
from src.notebook_snapshot import SNAPSHOT_CASE_STUDIES
from src.styles import method_badge, relevance_badge
from src.ui_helpers import callout, render_chart, render_table, section_header


def _build_case_rows(bundle: ResearchBundle, qid: str) -> dict[str, list[dict]]:
    if bundle.top10_all is not None and not bundle.top10_all.empty:
        sub = bundle.top10_all[
            (bundle.top10_all["query_id"] == qid) & (bundle.top10_all["peringkat"] <= 5)
        ]
        if not sub.empty:
            out: dict[str, list[dict]] = {}
            for m in ("BM25", "Semantic", "Hybrid (RRF)"):
                rows_m = sub[sub["metode"] == m].sort_values("peringkat")
                out[m] = [
                    {
                        "peringkat": int(r.peringkat),
                        "doc_id": str(r.doc_id),
                        "skor": float(r.skor),
                        "relevan": bool(r.relevan),
                        "judul": str(r.judul),
                    }
                    for r in rows_m.itertuples(index=False)
                ]
            if all(out.get(m) for m in ("BM25", "Semantic", "Hybrid (RRF)")):
                return out
    return SNAPSHOT_CASE_STUDIES[qid]["rows"]


def render_deep_analysis(bundle: ResearchBundle) -> None:
    section_header(
        "Analisis Mendalam, Uji Sensitivitas & Keterbatasan Penelitian",
        icon="microscope",
        subtitle="Mencakup Bagian 6 (audit dokumen belum dinilai), Bagian 7 (studi kasus Q13, P3, P7 & irisan skor E5), serta Bagian 8 (uji sensitivitas 8 konfigurasi).",
    )

    tab_cases, tab_overlap, tab_sens, tab_unjudged = st.tabs(
        [
            "Studi Kasus (Q13, P3, P7)",
            "Irisan Top-10 & Skor Cosine E5",
            "Uji Sensitivitas (8 Konfigurasi)",
            "Audit Pooling Bias (Belum Dinilai)",
        ]
    )

    # TAB 1: STUDI KASUS OTOMATIS
    with tab_cases:
        callout(
            "<strong>Pemilihan Contoh Objektif (Anti Cherry-Picking):</strong> Sesuai Bagian 7 notebook, studi kasus "
            "dipilih otomatis berdasarkan selisih <strong>AP@10 terbesar untuk Semantic</strong> dan <strong>terbesar "
            "untuk BM25</strong> di tiap set → menghasilkan <code>Q13</code> (Set A), <code>P3</code> (Set B, Semantic menang telak), "
            "dan <code>P7</code> (Set B, BM25 menang telak).",
            kind="info",
        )

        selected_case = st.radio(
            "Pilih studi kasus untuk membedah Top-5 peringkatnya:",
            ["P3", "Q13", "P7"],
            format_func=lambda q: f"{q} (Set {SNAPSHOT_CASE_STUDIES[q]['set']}) — {SNAPSHOT_CASE_STUDIES[q]['query']}",
            horizontal=False,
            key="deep_case_selector",
        )
        case = SNAPSHOT_CASE_STUDIES[selected_case]
        rows_map = _build_case_rows(bundle, selected_case)

        terms_html = "".join(
            f'<span class="tki-token">{html.escape(t)}</span>' for t in case["bm25_terms"]
        )
        st.markdown(
            f"""
            <div class="tki-card tki-card-accent">
                <h4>{html.escape(selected_case)}: "{html.escape(case['query'])}"</h4>
                <p><strong>Ringkasan:</strong> {html.escape(case['headline'])}</p>
                <p>{html.escape(case['insight'])}</p>
                <div style="display:flex;flex-wrap:wrap;gap:1.1rem;margin-top:0.7rem;padding-top:0.65rem;border-top:1px solid rgba(241,236,226,0.12);font-family:var(--mono);font-size:0.82rem;color:#F1ECE2;">
                    <span>BM25 AP@10: <strong style="color:#C9B68F;">{case['ap_bm25']:.3f}</strong></span>
                    <span>Semantic AP@10: <strong style="color:#6DA3FF;">{case['ap_semantic']:.3f}</strong></span>
                    <span>Hybrid AP@10: <strong style="color:#F09A49;">{case['ap_hybrid']:.3f}</strong></span>
                    <span>Δ(Semantic − BM25): <strong>{case['delta_ap']:+.3f}</strong></span>
                </div>
                <div style="margin-top:0.6rem;font-family:var(--mono);font-size:0.71rem;letter-spacing:0.12em;text-transform:uppercase;color:rgba(241,236,226,0.56);">
                    Term Hasil Prapemrosesan BM25:
                </div>
                <div class="tki-token-wrap">{terms_html}</div>
            </div>
            """,
            unsafe_allow_html=True,
        )

        cols = st.columns(3, gap="medium")
        for col, method_name in zip(cols, ("BM25", "Semantic", "Hybrid (RRF)")):
            with col:
                st.markdown(
                    f'<div style="margin-bottom:0.6rem;padding-bottom:0.4rem;border-bottom:2px solid {METHOD_COLORS[method_name]};">'
                    f'{method_badge(method_name)}</div>',
                    unsafe_allow_html=True,
                )
                for item in rows_map[method_name]:
                    st.markdown(
                        f"""
                        <div class="tki-cmp-item" style="border-left:3px solid {METHOD_COLORS[method_name]};">
                            <div style="display:flex;justify-content:space-between;align-items:center;margin-bottom:0.28rem;">
                                <span style="font-family:var(--mono);font-weight:600;color:#C9B68F;">#{item['peringkat']:02d} &middot; {html.escape(item['doc_id'])}</span>
                                <span style="font-family:var(--mono);font-size:0.75rem;color:rgba(241,236,226,0.75);">{item['skor']:.3f}</span>
                            </div>
                            <div style="margin-bottom:0.38rem;color:#F1ECE2;font-weight:500;">{html.escape(item['judul'])}</div>
                            {relevance_badge(item['relevan'])}
                        </div>
                        """,
                        unsafe_allow_html=True,
                    )

        if bundle.top10_all is not None and not bundle.top10_all.empty:
            with st.expander("Eksplorasi Top-10 Seluruh 26 Query (output/top10_semua_metode.csv)", expanded=False):
                any_qid = st.selectbox(
                    "Pilih Query ID",
                    list(bundle.query_text_map.keys()),
                    format_func=lambda q: f"{q} — {bundle.query_text_map[q]}",
                )
                any_sub = bundle.top10_all[bundle.top10_all["query_id"] == any_qid][
                    ["metode", "peringkat", "doc_id", "skor", "relevan", "judul"]
                ]
                render_table(any_sub, hide_index=True, height=380)

    # TAB 2: IRISAN TOP-10 & SEBARAN SKOR COSINE E5
    with tab_overlap:
        iris = bundle.overlap_scores
        avg_a = float(iris[iris["set"] == "A"]["irisan_top10"].mean())
        avg_b = float(iris[iris["set"] == "B"]["irisan_top10"].mean())
        min_all = float(iris["skor_semantic_terendah"].min())
        max_all = float(iris["skor_semantic_1"].max())

        st.markdown(
            f"""
            <div class="tki-kpi-grid">
                <div class="tki-kpi">
                    <div class="tki-kpi-label">Rata-rata Irisan Set A</div>
                    <div class="tki-kpi-value">{avg_a:.2f} / 10</div>
                    <div class="tki-kpi-sub">Dokumen yang sama di Top-10 BM25 dan Semantic pada query asli</div>
                </div>
                <div class="tki-kpi">
                    <div class="tki-kpi-label">Rata-rata Irisan Set B</div>
                    <div class="tki-kpi-value">{avg_b:.2f} / 10</div>
                    <div class="tki-kpi-sub">Lebih rendah pada parafrase → kandidat kedua metode saling melengkapi</div>
                </div>
                <div class="tki-kpi">
                    <div class="tki-kpi-label">Rentang Skor E5 Global</div>
                    <div class="tki-kpi-value">{min_all:.3f} – {max_all:.3f}</div>
                    <div class="tki-kpi-sub">Bahkan dokumen terburuk (#300) tetap memiliki cosine &ge; {min_all:.3f}</div>
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )

        render_chart(chart_overlap_bm25_semantic(iris), key="chart_overlap_top10")
        render_chart(chart_semantic_score_range(iris), key="chart_score_range")

        callout(
            "<strong>Mengapa grafik dumbbell di atas krusial?</strong> Jarak skor cosine antara peringkat #1 dan #300 "
            "hanya berkisar <strong>0,07 hingga 0,15</strong> (semuanya di atas 0,70). Menetapkan ambang mentah "
            "<code>cosine &gt; 0,80 = relevan</code> akan menyesatkan untuk model E5 — evaluasi harus bertumpu pada <strong>peringkat</strong>.",
            kind="warn",
        )

        with st.expander("Lihat Tabel Lengkap Irisan & Sebaran Skor (26 Query)", expanded=False):
            render_table(iris, hide_index=True)

    # TAB 3: UJI SENSITIVITAS (BAGIAN 8)
    with tab_sens:
        callout(
            "<strong>Disiplin Metodologis (Bagian 8):</strong> Konfigurasi utama ditetapkan sejak awal. "
            "Uji sensitivitas ini <em>hanya menguji ketahanan kesimpulan penelitian</em> bila input, model, "
            "atau parameter diganti — <strong>bukan</strong> untuk melakukan tuning pada data uji.",
            kind="warn",
        )

        sens_metric = st.selectbox(
            "Pilih metrik untuk membandingkan 8 konfigurasi:",
            METRIC_COLUMNS,
            index=METRIC_COLUMNS.index("MAP@10"),
            key="sens_metric_picker",
        )
        render_chart(chart_sensitivity_comparison(bundle.sensitivity, metric=sens_metric), key="chart_sens_cmp")

        s1, s2 = st.columns(2, gap="medium")
        with s1:
            st.markdown(
                """
                <div class="tki-card tki-card-accent">
                    <h4>4 Wawasan Utama Uji Sensitivitas</h4>
                    <p>
                        <strong>1. Judul saja jauh tidak cukup:</strong> MAP@10 turun drastis ke <strong>0,558</strong> (Set A)
                        dan <strong>0,292</strong> (Set B). Isi berita menyumbang sinyal konteks utama.<br/>
                        <strong>2. Embedding per paragraf (4.206 chunk) efektif:</strong> Mengatasi pemotongan 512 token pada 170 dokumen
                        sehingga MAP@10 naik ke <strong>0,875</strong> (Set A) dan <strong>0,646</strong> (Set B), dengan MRR@10 Set B = <strong>1,000</strong>.<br/>
                        <strong>3. MiniLM (128 token) tertinggal jauh:</strong> Hanya 0,518 (Set A) dan 0,525 (Set B) karena batas token pendek.<br/>
                        <strong>4. Hybrid RRF kebal terhadap variasi k:</strong> Perubahan k ∈ {10, 30, 60, 100} hanya menggeser MAP@10 sekitar ±0,010.
                    </p>
                </div>
                """,
                unsafe_allow_html=True,
            )
        with s2:
            sub_tab_a, sub_tab_b = st.tabs(["Tabel Sensitivitas Set A", "Tabel Sensitivitas Set B"])
            with sub_tab_a:
                sa = bundle.sensitivity[bundle.sensitivity["set"] == "A"].drop(columns=["set"]).copy()
                for c in METRIC_COLUMNS:
                    sa[c] = sa[c].map(lambda x: round(float(x), 3))
                render_table(sa, hide_index=True)
            with sub_tab_b:
                sb = bundle.sensitivity[bundle.sensitivity["set"] == "B"].drop(columns=["set"]).copy()
                for c in METRIC_COLUMNS:
                    sb[c] = sb[c].map(lambda x: round(float(x), 3))
                render_table(sb, hide_index=True)

    # TAB 4: AUDIT POOLING BIAS
    with tab_unjudged:
        unj_all = bundle.unjudged_docs
        n_sem_all = int((unj_all["metode"] == "Semantic").sum()) if "metode" in unj_all.columns else 57
        n_sem_out = (
            int(((unj_all["metode"] == "Semantic") & (unj_all["di_top15_klasik"] == "tidak")).sum())
            if {"metode", "di_top15_klasik"}.issubset(unj_all.columns)
            else 34
        )
        callout(
            f"<strong>Keterbatasan Ground Truth (Pooling Bias Tugas 2):</strong> Ground truth Tugas 2 dibuat dengan "
            f"<em>pooling</em> dari TF-IDF, BM25, dan kata kunci. Dokumen baru yang hanya ditemukan Semantic Search "
            f"otomatis dianggap <strong>tidak relevan</strong> walau mungkin relevan. Di Set A terdapat "
            f"<strong>{n_sem_all} pasangan query–dokumen</strong> Top-10 Semantic di luar ground truth, dan "
            f"<strong>{n_sem_out} di antaranya</strong> juga tidak muncul di Top-15 klasik.",
            kind="info",
        )

        unj = unj_all.copy()
        if {"metode", "di_top15_klasik"}.issubset(unj.columns):
            col_f1, col_f2 = st.columns(2, gap="medium")
            with col_f1:
                m_filter = st.selectbox("Filter Metode", ["Semantic", "Hybrid (RRF)", "Semua"])
            with col_f2:
                only_outside = st.checkbox("Hanya yang TIDAK ada di Top-15 klasik", value=True)
            if m_filter != "Semua":
                unj = unj[unj["metode"] == m_filter]
            if only_outside:
                unj = unj[unj["di_top15_klasik"] == "tidak"]

        q_options = ["Semua Query"] + sorted(unj["query_id"].unique().tolist(), key=lambda x: int(x[1:]))
        q_pick = st.selectbox("Filter Query Set A", q_options, key="unjudged_q_filter")
        if q_pick != "Semua Query":
            unj = unj[unj["query_id"] == q_pick]

        st.caption(f"Menampilkan {len(unj)} pasangan query–dokumen untuk audit manual.")
        render_table(unj.reset_index(drop=True), hide_index=True, height=430)
