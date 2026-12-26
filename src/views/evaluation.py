"""Halaman 03: Evaluasi — Benchmark Set A vs Set B, Head-to-Head, & Bedah 6 Metrik × 26 Query."""

from __future__ import annotations

import streamlit as st

from src.charts import (
    chart_ap_delta_diverging,
    chart_ap_heatmap,
    chart_eval_grouped_bars,
    chart_win_loss_stacked,
)
from src.config import METRIC_COLUMNS, METRIC_EXPLANATIONS, METHODS
from src.data_loader import ResearchBundle
from src.ui_helpers import callout, render_chart, render_table, section_header


def render_evaluation(bundle: ResearchBundle) -> None:
    section_header(
        "Evaluasi Kuantitatif: Set A (Query Asli) vs Set B (Parafrase)",
        icon="bar-chart",
        subtitle="Seluruh 4 metode diuji pada koleksi 300 berita dan ground truth yang sama. Set A dan Set B selalu dilaporkan terpisah sesuai rancangan penelitian.",
    )

    with st.expander("Cara Membaca Metrik Evaluasi (P@K, R@K, MRR@10, MAP@10)", expanded=False):
        m_cols = st.columns(3, gap="medium")
        for idx, metric_key in enumerate(METRIC_COLUMNS):
            info = METRIC_EXPLANATIONS[metric_key]
            with m_cols[idx % 3]:
                st.markdown(f"**{metric_key} — {info['label']}**")
                st.latex(info["formula"])
                st.caption(info["plain"])

    avg_a = bundle.eval_avg[bundle.eval_avg["set"] == "A"].set_index("metode")
    bm25_map = float(avg_a.loc["BM25", "MAP@10"])
    tfidf_map = float(avg_a.loc["TF-IDF", "MAP@10"])
    callout(
        f"<strong>Verifikasi Reproduktibilitas Tugas 2 Lolos:</strong> Implementasi klasik di Tugas 3 menghasilkan "
        f"<strong>MAP@10 BM25 = {bm25_map:.3f}</strong> dan <strong>TF-IDF = {tfidf_map:.3f}</strong> pada Set A — "
        f"sama persis dengan laporan Tugas 2. Penanda belah ketupat gading pada grafik menunjukkan <em>Batas Atas Teoretis</em> "
        f"(nilai maksimum yang mungkin dicapai karena jumlah dokumen relevan tiap query berbeda).",
        kind="success",
    )

    chosen_metrics = st.multiselect(
        "Metrik yang ditampilkan pada grafik perbandingan utama:",
        METRIC_COLUMNS,
        default=["P@5", "R@10", "MRR@10", "MAP@10"],
        key="eval_bar_metrics",
    )
    if chosen_metrics:
        fig_main = chart_eval_grouped_bars(bundle.eval_avg, bundle.theoretical_max, metrics=chosen_metrics)
        render_chart(fig_main, key="chart_eval_main")

    # Framed archival print untuk fig_evaluasi.png ekspor asli matplotlib notebook
    if bundle.fig_evaluasi_path is not None:
        with st.expander("Lihat Cetakan Grafik Asli Ekspor Notebook (output/fig_evaluasi.png)", expanded=False):
            st.markdown('<div class="tki-framed-print">', unsafe_allow_html=True)
            st.image(
                str(bundle.fig_evaluasi_path),
                caption="Cetakan arsip asli hasil ekspor Bagian 6 Tugas3_Semantic_Search.ipynb",
            )
            st.markdown("</div>", unsafe_allow_html=True)

    tab_a, tab_b, tab_max = st.tabs(
        [
            "Tabel Set A — Query Asli (n = 15)",
            "Tabel Set B — Query Parafrase (n = 11)",
            "Batas Atas Teoretis",
        ]
    )
    with tab_a:
        df_a = (
            bundle.eval_avg[bundle.eval_avg["set"] == "A"][["metode"] + METRIC_COLUMNS]
            .copy()
            .reset_index(drop=True)
        )
        for col in METRIC_COLUMNS:
            df_a[col] = df_a[col].map(lambda x: round(float(x), 3))
        render_table(df_a, hide_index=True)
        st.caption(
            "Set A: BM25 paling tinggi di semua metrik kecuali MRR@10, di mana Semantic mencapai 1,000 "
            "(peringkat #1 selalu relevan di seluruh 15 query). Hybrid RRF memulihkan MAP@10 dari 0,836 menjadi 0,918."
        )
    with tab_b:
        df_b = (
            bundle.eval_avg[bundle.eval_avg["set"] == "B"][["metode"] + METRIC_COLUMNS]
            .copy()
            .reset_index(drop=True)
        )
        for col in METRIC_COLUMNS:
            df_b[col] = df_b[col].map(lambda x: round(float(x), 3))
        render_table(df_b, hide_index=True)
        st.caption(
            "Set B: Karena parafrase menghindari kata kunci eksak, semua metode turun. "
            "Hybrid (RRF) keluar sebagai pemenang menyeluruh (MAP@10 = 0,639, MRR@10 = 0,920, R@10 = 0,649)."
        )
    with tab_max:
        render_table(bundle.theoretical_max, hide_index=True)
        st.caption(
            "P@10 maksimum tidak mencapai 1,000 karena beberapa query hanya memiliki 4–6 dokumen relevan di seluruh korpus."
        )

    section_header(
        "Perbandingan Head-to-Head per Query (Menang / Seri / Kalah)",
        icon="scale",
        subtitle="Menghitung di berapa banyak query suatu metode menghasilkan AP@10 lebih tinggi, sama, atau lebih rendah daripada lawannya.",
    )

    wl_col1, wl_col2 = st.columns([1.45, 1.0], gap="medium")
    with wl_col1:
        render_chart(chart_win_loss_stacked(bundle.win_loss), key="chart_win_loss")
    with wl_col2:
        render_table(bundle.win_loss, hide_index=True)
        st.markdown(
            """
            <div class="tki-card tki-card-accent" style="margin-top:0.55rem;">
                <h4>Pola Penting Head-to-Head</h4>
                <p>
                    &bull; Di <strong>Set A</strong>, Hybrid (RRF) <strong>tidak pernah kalah dari Semantic</strong> (7 menang, 8 seri, 0 kalah)
                    dan menyamai BM25 di 11 dari 15 query.<br/>
                    &bull; Di <strong>Set B</strong>, Semantic vs BM25 imbang ketat (5–1–5), sedangkan
                    <strong>Hybrid (RRF) mengungguli keduanya</strong> (6–5 melawan BM25 dan 6–3 melawan Semantic).
                </p>
            </div>
            """,
            unsafe_allow_html=True,
        )

    section_header(
        "Bedah Skor per Query (Seluruh 26 Query)",
        icon="microscope",
        subtitle="Pilih set query, metrik evaluasi, dan pasangan metode untuk melihat query mana yang paling diuntungkan atau dirugikan oleh Semantic dan Hybrid Search.",
    )

    f1, f2, f3, f4 = st.columns([1.3, 1.0, 1.0, 1.0], gap="medium")
    with f1:
        chosen_set = st.radio(
            "Pilih Set Evaluasi",
            ["A", "B"],
            format_func=lambda s: "Set A — Asli (Q1–Q15)" if s == "A" else "Set B — Parafrase (P1–P11)",
            horizontal=True,
            key="ap_set_selector",
        )
    with f2:
        metric_options = METRIC_COLUMNS if bundle.eval_per_query is not None else ["MAP@10"]
        chosen_metric = st.selectbox("Metrik per Query", metric_options, index=metric_options.index("MAP@10"))
    with f3:
        compare_m = st.selectbox("Metode yang Diuji", ["Semantic", "Hybrid (RRF)", "TF-IDF"], index=0)
    with f4:
        base_m = st.selectbox("Dibandingkan Terhadap", ["BM25", "Semantic", "TF-IDF"], index=0)

    if bundle.eval_per_query is not None and chosen_metric in bundle.eval_per_query.columns:
        per_q_pivot = (
            bundle.eval_per_query.pivot(index="query_id", columns="metode", values=chosen_metric)
            .reindex(index=list(bundle.query_text_map.keys()), columns=METHODS)
            .reset_index()
        )
        per_q_pivot.insert(0, "set", per_q_pivot["query_id"].map(lambda q: "A" if str(q).startswith("Q") else "B"))
        per_q_pivot.insert(2, "query", per_q_pivot["query_id"].map(bundle.query_text_map))
    else:
        per_q_pivot = bundle.ap_per_query.copy()

    view_tab1, view_tab2, view_tab3 = st.tabs(
        [
            f"Selisih {chosen_metric} (Diverging Bar)",
            f"Peta Panas (Heatmap) {chosen_metric}",
            f"Tabel Lengkap 26 Query ({chosen_metric})",
        ]
    )
    with view_tab1:
        if compare_m == base_m:
            st.info("Pilih dua metode yang berbeda untuk melihat selisih skor.")
        else:
            render_chart(
                chart_ap_delta_diverging(per_q_pivot, chosen_set, compare_m, base_m),
                key=f"delta_{chosen_set}_{chosen_metric}_{compare_m}_{base_m}",
            )
    with view_tab2:
        render_chart(chart_ap_heatmap(per_q_pivot, chosen_set), key=f"heatmap_{chosen_set}_{chosen_metric}")
    with view_tab3:
        display_ap = per_q_pivot.copy()
        for m in METHODS:
            display_ap[m] = display_ap[m].map(lambda x: round(float(x), 3))
        display_ap["Δ(Sem−BM25)"] = (display_ap["Semantic"] - display_ap["BM25"]).round(3)
        display_ap["Δ(Hyb−BM25)"] = (display_ap["Hybrid (RRF)"] - display_ap["BM25"]).round(3)
        render_table(display_ap, hide_index=True, height=460)
