"""Visualisasi Plotly interaktif terkalibrasi Dark Study (design.md + UI/UX Pro Max).

Seluruh grafik memakai latar obsidian hangat (#141210), teks gading (#f1ece2), garis kisi
halus, label nilai langsung, hover tooltip berbingkai kuningan, dan palet 4 metode yang
memenuhi kontras >= 4.5:1 di latar gelap.
"""

from __future__ import annotations

import pandas as pd
import plotly.graph_objects as go
from plotly.subplots import make_subplots

from src.config import METHOD_COLORS, METHODS

FONT_FAMILY = "Pretendard Variable, Plus Jakarta Sans, -apple-system, BlinkMacSystemFont, sans-serif"
MONO_FAMILY = "Fira Code, monospace"
INK_PRIMARY = "#F1ECE2"
INK_SECONDARY = "rgba(241, 236, 226, 0.78)"
GRID_SUBTLE = "rgba(241, 236, 226, 0.09)"
ZERO_LINE = "rgba(241, 236, 226, 0.24)"
PLOT_BG = "#141210"


def _apply_base_layout(fig: go.Figure, height: int = 400, title: str | None = None) -> go.Figure:
    fig.update_layout(
        title=dict(
            text=title,
            font=dict(size=14.5, color=INK_PRIMARY, family=FONT_FAMILY),
            x=0.0,
            xanchor="left",
        )
        if title
        else None,
        font=dict(family=FONT_FAMILY, size=12, color=INK_PRIMARY),
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor=PLOT_BG,
        height=height,
        margin=dict(l=48, r=28, t=56 if title else 38, b=54),
        hoverlabel=dict(
            bgcolor="#0B0A09",
            bordercolor="#C2A25E",
            font_color=INK_PRIMARY,
            font_family=FONT_FAMILY,
            font_size=12,
        ),
    )
    return fig


def chart_eval_grouped_bars(
    eval_avg: pd.DataFrame,
    theoretical_max: pd.DataFrame,
    metrics: list[str] | None = None,
) -> go.Figure:
    """Reproduksi interaktif fig_evaluasi.png dalam tema obsidian hangat + batas atas teoretis."""
    metrics = metrics or ["P@5", "R@10", "MRR@10", "MAP@10"]
    fig = make_subplots(
        rows=1,
        cols=2,
        shared_yaxes=True,
        horizontal_spacing=0.08,
        subplot_titles=[
            "Set A — Query Asli Tugas 2 (n = 15)",
            "Set B — Query Parafrase (n = 11)",
        ],
    )

    for col_idx, set_code in enumerate(("A", "B"), start=1):
        sub = eval_avg[eval_avg["set"] == set_code].set_index("metode")
        for method in METHODS:
            if method not in sub.index:
                continue
            vals = [float(sub.loc[method, m]) for m in metrics]
            fig.add_trace(
                go.Bar(
                    name=method,
                    x=metrics,
                    y=vals,
                    marker_color=METHOD_COLORS[method],
                    marker_line_color="#0B0A09",
                    marker_line_width=1,
                    text=[f"{v:.3f}" for v in vals],
                    textposition="outside",
                    textfont=dict(size=10, family=MONO_FAMILY, color=INK_PRIMARY),
                    legendgroup=method,
                    showlegend=(col_idx == 1),
                    hovertemplate=(
                        f"<b>{method}</b> (Set {set_code})<br>"
                        "Metrik: %{x}<br>Nilai: <b>%{y:.3f}</b><extra></extra>"
                    ),
                ),
                row=1,
                col=col_idx,
            )

        tmax_row = theoretical_max[theoretical_max["set"] == set_code]
        if not tmax_row.empty:
            t_dict = tmax_row.iloc[0].to_dict()
            tx = [m for m in metrics if m in t_dict]
            ty = [float(t_dict[m]) for m in tx]
            if tx:
                fig.add_trace(
                    go.Scatter(
                        name="Batas atas teoretis",
                        x=tx,
                        y=ty,
                        mode="markers",
                        marker=dict(
                            symbol="diamond-wide",
                            size=11,
                            color="#F1ECE2",
                            line=dict(width=1.5, color="#0B0A09"),
                        ),
                        legendgroup="upper_bound",
                        showlegend=(col_idx == 1),
                        hovertemplate=(
                            f"<b>Batas Atas Teoretis</b> (Set {set_code})<br>"
                            "Metrik: %{x}<br>Maksimum mungkin: <b>%{y:.3f}</b><extra></extra>"
                        ),
                    ),
                    row=1,
                    col=col_idx,
                )

    fig.update_annotations(font=dict(color=INK_PRIMARY, size=13, family=FONT_FAMILY))
    fig.update_yaxes(
        range=[0, 1.15],
        gridcolor=GRID_SUBTLE,
        zerolinecolor=ZERO_LINE,
        title_text="Skor Metrik",
        tickfont=dict(family=MONO_FAMILY, color=INK_SECONDARY),
        row=1,
        col=1,
    )
    fig.update_yaxes(
        range=[0, 1.15],
        gridcolor=GRID_SUBTLE,
        zerolinecolor=ZERO_LINE,
        tickfont=dict(family=MONO_FAMILY, color=INK_SECONDARY),
        row=1,
        col=2,
    )
    fig.update_xaxes(showgrid=False, tickfont=dict(family=MONO_FAMILY, color=INK_PRIMARY))
    fig.update_layout(
        barmode="group",
        bargap=0.22,
        bargroupgap=0.06,
        legend=dict(
            orientation="h",
            yanchor="bottom",
            y=-0.22,
            xanchor="center",
            x=0.5,
            font=dict(color=INK_PRIMARY),
        ),
    )
    return _apply_base_layout(fig, height=440)


def chart_ap_delta_diverging(
    ap_df: pd.DataFrame,
    set_code: str,
    compare_method: str = "Semantic",
    baseline_method: str = "BM25",
) -> go.Figure:
    """Diverging horizontal bar chart: selisih skor per query (metode vs baseline)."""
    sub = ap_df[ap_df["set"] == set_code].copy()
    sub["delta"] = sub[compare_method] - sub[baseline_method]
    sub = sub.sort_values("delta", ascending=True)
    labels = [f"{r.query_id}: {r.query[:46]}{'…' if len(r.query) > 46 else ''}" for r in sub.itertuples()]

    colors = [
        "#6DA3FF" if d > 1e-6 else ("#F87171" if d < -1e-6 else "#6E6A63")
        for d in sub["delta"]
    ]
    text_labels = [
        f"+{d:.3f}" if d > 1e-6 else (f"{d:.3f}" if d < -1e-6 else "0.000 (Seri)")
        for d in sub["delta"]
    ]

    fig = go.Figure(
        go.Bar(
            y=labels,
            x=sub["delta"],
            orientation="h",
            marker_color=colors,
            text=text_labels,
            textposition="outside",
            textfont=dict(size=10.5, family=MONO_FAMILY, color=INK_PRIMARY),
            customdata=sub[[compare_method, baseline_method, "query"]].values,
            hovertemplate=(
                "<b>%{y}</b><br>"
                f"{compare_method}: <b>%{{customdata[0]:.3f}}</b><br>"
                f"{baseline_method}: <b>%{{customdata[1]:.3f}}</b><br>"
                "Selisih: <b>%{x:+.3f}</b><extra></extra>"
            ),
        )
    )
    fig.add_vline(x=0, line_width=1.4, line_color="#C2A25E")
    fig.update_xaxes(
        range=[-0.88, 0.98],
        gridcolor=GRID_SUBTLE,
        zerolinecolor=ZERO_LINE,
        title_text=f"Selisih Skor ({compare_method} − {baseline_method})",
        tickfont=dict(family=MONO_FAMILY, color=INK_SECONDARY),
    )
    fig.update_yaxes(showgrid=False, tickfont=dict(size=11, color=INK_PRIMARY))
    height = max(360, len(sub) * 32 + 95)
    return _apply_base_layout(
        fig,
        height=height,
        title=f"Set {set_code}: Di Query Mana {compare_method} Menang vs Kalah dari {baseline_method}?",
    )


def chart_ap_heatmap(ap_df: pd.DataFrame, set_code: str) -> go.Figure:
    """Heatmap skor per query x 4 metode dengan skala gelap hangat & angka terbaca tinggi."""
    sub = ap_df[ap_df["set"] == set_code].copy()
    y_labels = [f"{r.query_id} · {r.query[:38]}{'…' if len(r.query) > 38 else ''}" for r in sub.itertuples()]
    z = sub[METHODS].values
    text = [[f"{val:.3f}" for val in row] for row in z]

    fig = go.Figure(
        go.Heatmap(
            z=z,
            x=METHODS,
            y=y_labels,
            text=text,
            texttemplate="%{text}",
            textfont=dict(size=11, family=MONO_FAMILY, color="#F1ECE2"),
            colorscale=[
                [0.0, "#4C1D1D"],
                [0.45, "#6E471E"],
                [0.75, "#26436E"],
                [1.0, "#1E56A0"],
            ],
            zmin=0.0,
            zmax=1.0,
            colorbar=dict(
                title=dict(text="Skor", font=dict(color=INK_PRIMARY)),
                tickformat=".2f",
                tickfont=dict(color=INK_SECONDARY, family=MONO_FAMILY),
            ),
            hovertemplate="Query: <b>%{y}</b><br>Metode: <b>%{x}</b><br>Skor: <b>%{z:.3f}</b><extra></extra>",
        )
    )
    fig.update_yaxes(autorange="reversed", tickfont=dict(color=INK_PRIMARY, size=11))
    fig.update_xaxes(tickfont=dict(color=INK_PRIMARY, size=11.5))
    height = max(380, len(sub) * 30 + 95)
    return _apply_base_layout(fig, height=height, title=f"Peta Panas Skor per Query — Set {set_code}")


def chart_win_loss_stacked(win_loss_df: pd.DataFrame) -> go.Figure:
    """Stacked bar Menang / Seri / Kalah head-to-head antar metode."""
    df = win_loss_df.copy()
    df["label"] = df.apply(lambda r: f"Set {r['set']} · {r['pasangan']}", axis=1)

    fig = go.Figure()
    for col, color, text_color, label in (
        ("menang", "#4ADE80", "#0B0A09", "Menang"),
        ("seri", "#6E6A63", "#F1ECE2", "Seri"),
        ("kalah", "#F87171", "#0B0A09", "Kalah"),
    ):
        fig.add_trace(
            go.Bar(
                name=label,
                y=df["label"],
                x=df[col],
                orientation="h",
                marker_color=color,
                text=df[col].map(lambda v: str(v) if v > 0 else ""),
                textposition="inside",
                textfont=dict(color=text_color, family=MONO_FAMILY, size=11),
                hovertemplate=f"<b>%{{y}}</b><br>{label}: <b>%{{x}} query</b><extra></extra>",
            )
        )
    fig.update_layout(
        barmode="stack",
        legend=dict(orientation="h", yanchor="bottom", y=1.04, xanchor="right", x=1.0, font=dict(color=INK_PRIMARY)),
    )
    fig.update_xaxes(title_text="Jumlah Query", gridcolor=GRID_SUBTLE, dtick=2, tickfont=dict(family=MONO_FAMILY, color=INK_SECONDARY))
    fig.update_yaxes(autorange="reversed", showgrid=False, tickfont=dict(color=INK_PRIMARY))
    return _apply_base_layout(fig, height=345, title="Perbandingan Head-to-Head AP@10 (Menang / Seri / Kalah)")


def chart_semantic_score_range(overlap_df: pd.DataFrame) -> go.Figure:
    """Dumbbell range plot: bukti visual skor cosine E5 mengumpul di 0,70–0,91."""
    df = overlap_df.copy()
    labels = [f"{r.query_id} ({r.set})" for r in df.itertuples()]

    fig = go.Figure()
    for i, r in enumerate(df.itertuples()):
        fig.add_trace(
            go.Scatter(
                x=[r.skor_semantic_terendah, r.skor_semantic_1],
                y=[labels[i], labels[i]],
                mode="lines",
                line=dict(color="rgba(241, 236, 226, 0.28)", width=3),
                showlegend=False,
                hoverinfo="skip",
            )
        )

    for col, name, color, symbol in (
        ("skor_semantic_terendah", "Rank #300 (Terendah)", "#A8B3BE", "circle"),
        ("skor_semantic_10", "Rank #10 (Batas Top-10)", "#F09A49", "diamond"),
        ("skor_semantic_1", "Rank #1 (Tertinggi)", "#6DA3FF", "circle"),
    ):
        fig.add_trace(
            go.Scatter(
                name=name,
                x=df[col],
                y=labels,
                mode="markers",
                marker=dict(size=8.5, color=color, symbol=symbol, line=dict(width=1, color="#0B0A09")),
                hovertemplate=f"<b>%{{y}}</b><br>{name}: <b>%{{x:.3f}}</b><extra></extra>",
            )
        )

    fig.update_xaxes(
        range=[0.68, 0.93],
        title_text="Skor Cosine Similarity (multilingual-e5-small)",
        gridcolor=GRID_SUBTLE,
        tickfont=dict(family=MONO_FAMILY, color=INK_SECONDARY),
    )
    fig.update_yaxes(autorange="reversed", showgrid=False, tickfont=dict(size=10.5, family=MONO_FAMILY, color=INK_PRIMARY))
    fig.update_layout(legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="right", x=1.0, font=dict(color=INK_PRIMARY)))
    return _apply_base_layout(fig, height=640, title="Sebaran Skor Cosine E5: Rank #1 vs #10 vs #300 (Semuanya di 0,70–0,91)")


def chart_overlap_bm25_semantic(overlap_df: pd.DataFrame) -> go.Figure:
    """Bar chart jumlah dokumen yang sama di Top-10 BM25 dan Semantic per query."""
    df = overlap_df.copy()
    colors = ["#6DA3FF" if s == "A" else "#F09A49" for s in df["set"]]
    fig = go.Figure(
        go.Bar(
            x=df["query_id"],
            y=df["irisan_top10"],
            marker_color=colors,
            text=df["irisan_top10"],
            textposition="outside",
            textfont=dict(family=MONO_FAMILY, size=10.5, color=INK_PRIMARY),
            hovertemplate="Query <b>%{x}</b><br>Irisan Top-10 BM25 ∩ Semantic: <b>%{y} / 10 dokumen</b><extra></extra>",
        )
    )
    avg_a = float(df[df["set"] == "A"]["irisan_top10"].mean())
    avg_b = float(df[df["set"] == "B"]["irisan_top10"].mean())
    fig.add_hline(
        y=avg_a,
        line_dash="dash",
        line_color="#6DA3FF",
        annotation_text=f"Rata-rata Set A: {avg_a:.2f}",
        annotation_font_color="#9EC2FF",
    )
    fig.add_hline(
        y=avg_b,
        line_dash="dot",
        line_color="#F09A49",
        annotation_text=f"Rata-rata Set B: {avg_b:.2f}",
        annotation_position="bottom right",
        annotation_font_color="#FFC38B",
    )
    fig.update_yaxes(range=[0, 11.2], title_text="Jumlah Dokumen Sama (dari 10)", gridcolor=GRID_SUBTLE, tickfont=dict(family=MONO_FAMILY, color=INK_SECONDARY))
    fig.update_xaxes(showgrid=False, tickfont=dict(family=MONO_FAMILY, size=10.5, color=INK_PRIMARY))
    return _apply_base_layout(fig, height=355, title="Irisan Top-10 BM25 vs Semantic (Biru = Set A, Amber = Set B)")


def chart_sensitivity_comparison(sens_df: pd.DataFrame, metric: str = "MAP@10") -> go.Figure:
    """Perbandingan 8 konfigurasi uji sensitivitas pada Set A & Set B."""
    configs = sens_df[sens_df["set"] == "A"]["konfigurasi"].tolist()
    sub_a = sens_df[sens_df["set"] == "A"].set_index("konfigurasi")
    sub_b = sens_df[sens_df["set"] == "B"].set_index("konfigurasi")

    fig = go.Figure()
    fig.add_trace(
        go.Bar(
            name="Set A (Query Asli)",
            y=configs,
            x=[float(sub_a.loc[c, metric]) for c in configs],
            orientation="h",
            marker_color="#6DA3FF",
            text=[f"{float(sub_a.loc[c, metric]):.3f}" for c in configs],
            textposition="outside",
            textfont=dict(family=MONO_FAMILY, size=10.5, color=INK_PRIMARY),
            hovertemplate=f"<b>%{{y}}</b><br>Set A {metric}: <b>%{{x:.3f}}</b><extra></extra>",
        )
    )
    fig.add_trace(
        go.Bar(
            name="Set B (Parafrase)",
            y=configs,
            x=[float(sub_b.loc[c, metric]) for c in configs],
            orientation="h",
            marker_color="#F09A49",
            text=[f"{float(sub_b.loc[c, metric]):.3f}" for c in configs],
            textposition="outside",
            textfont=dict(family=MONO_FAMILY, size=10.5, color=INK_PRIMARY),
            hovertemplate=f"<b>%{{y}}</b><br>Set B {metric}: <b>%{{x:.3f}}</b><extra></extra>",
        )
    )
    fig.update_layout(
        barmode="group",
        legend=dict(orientation="h", yanchor="bottom", y=1.03, xanchor="right", x=1.0, font=dict(color=INK_PRIMARY)),
    )
    fig.update_xaxes(range=[0, 1.1], title_text=metric, gridcolor=GRID_SUBTLE, tickfont=dict(family=MONO_FAMILY, color=INK_SECONDARY))
    fig.update_yaxes(autorange="reversed", showgrid=False, tickfont=dict(color=INK_PRIMARY))
    return _apply_base_layout(fig, height=465, title=f"Uji Sensitivitas 8 Konfigurasi — Metrik {metric}")
