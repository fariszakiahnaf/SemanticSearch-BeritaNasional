"""Komponen UI Editorial Study yang dapat dipakai ulang dan kompatibel lintas versi Streamlit."""

from __future__ import annotations

import html
import inspect

import pandas as pd
import plotly.graph_objects as go
import streamlit as st

from src.config import METHOD_COLORS
from src.search_engine import SearchHit
from src.styles import relevance_badge, svg_icon

_PLOTLY_USES_WIDTH = "width" in inspect.signature(st.plotly_chart).parameters
_DF_USES_WIDTH = "width" in inspect.signature(st.dataframe).parameters
_BTN_USES_WIDTH = "width" in inspect.signature(st.button).parameters


def render_button(
    label: str,
    *,
    key: str | None = None,
    help: str | None = None,
    type: str = "secondary",
    stretch: bool = True,
) -> bool:
    """Tombol responsif lintas versi Streamlit (min-height 44px via CSS)."""
    kwargs: dict = {"type": type}
    if key is not None:
        kwargs["key"] = key
    if help is not None:
        kwargs["help"] = help
    if stretch:
        if _BTN_USES_WIDTH:
            return st.button(label, width="stretch", **kwargs)
        return st.button(label, use_container_width=True, **kwargs)
    return st.button(label, **kwargs)


def render_chart(fig: go.Figure, key: str | None = None) -> None:
    """Menampilkan Plotly chart responsif tanpa deprecation warning."""
    config = {"displaylogo": False, "modeBarButtonsToRemove": ["lasso2d", "select2d"]}
    if _PLOTLY_USES_WIDTH:
        try:
            st.plotly_chart(fig, width="stretch", config=config, key=key)
            return
        except TypeError:
            pass
    st.plotly_chart(fig, use_container_width=True, config=config, key=key)


def render_table(df: pd.DataFrame, hide_index: bool = True, height: int | None = None) -> None:
    """Menampilkan DataFrame responsif dengan sorting bawaan."""
    kwargs: dict = {"hide_index": hide_index}
    if height is not None:
        kwargs["height"] = height
    if _DF_USES_WIDTH:
        try:
            st.dataframe(df, width="stretch", **kwargs)
            return
        except TypeError:
            pass
    st.dataframe(df, use_container_width=True, **kwargs)


def section_header(title: str, icon: str = "layers", subtitle: str | None = None) -> None:
    st.markdown(
        f'<div class="tki-section-head">'
        f'{svg_icon(icon, 19, "#C2A25E")}'
        f'<h2>{html.escape(title)}</h2>'
        f'</div>',
        unsafe_allow_html=True,
    )
    if subtitle:
        st.caption(subtitle)


def callout(message_html: str, kind: str = "info", icon: str | None = None) -> None:
    icon_map = {
        "info": ("info", "#6DA3FF"),
        "warn": ("alert-triangle", "#F09A49"),
        "success": ("check-circle", "#86EFAC"),
    }
    default_icon, color = icon_map.get(kind, ("info", "#6DA3FF"))
    chosen_icon = icon or default_icon
    st.markdown(
        f'<div class="tki-callout tki-callout-{kind}">'
        f'<div style="padding-top:2px;">{svg_icon(chosen_icon, 18, color)}</div>'
        f'<div>{message_html}</div>'
        f'</div>',
        unsafe_allow_html=True,
    )


def render_glass_hint(text_html: str, icon: str = "sparkles") -> None:
    """Pil petunjuk kaca buram (terinspirasi .in-hint di library.jjangik.kr)."""
    st.markdown(
        f'<div style="margin:0.45rem 0 0.9rem 0;">'
        f'<span class="tki-glass-pill">{svg_icon(icon, 15, "#FFC994")} <span>{text_html}</span></span>'
        f'</div>',
        unsafe_allow_html=True,
    )


def render_search_hit_card(hit: SearchHit, method: str) -> None:
    """Kartu hasil pencarian editorial gelap dengan garis 1px & cuplikan paragraf terbaik."""
    accent = METHOD_COLORS.get(method, "#C2A25E")
    snippet_label_map = {
        "semantic_paragraph": "Cuplikan paragraf paling dekat secara semantik (E5)",
        "keyword_paragraph": "Cuplikan paragraf dengan kecocokan kata kunci tertinggi",
        "lead_paragraph": "Paragraf pembuka berita",
    }
    snippet_label = snippet_label_map.get(hit.snippet_mode, "Cuplikan berita")

    score_label = {
        "TF-IDF": f"Cosine TF-IDF · {hit.score:.4f}",
        "BM25": f"Skor BM25 · {hit.score:.3f}",
        "Semantic": f"Cosine E5 · {hit.score:.4f}",
        "Hybrid (RRF)": f"Skor RRF · {hit.score:.4f}",
    }.get(method, f"Skor · {hit.score:.4f}")

    rank_breakdown = ""
    if method == "Hybrid (RRF)" and (hit.bm25_rank or hit.semantic_rank):
        b_txt = f"BM25 #{hit.bm25_rank}" if hit.bm25_rank else "BM25 —"
        s_txt = f"Semantic #{hit.semantic_rank}" if hit.semantic_rank else "Semantic —"
        rank_breakdown = (
            f'<span style="font-family:var(--mono);font-size:0.74rem;color:rgba(241,236,226,0.72);">'
            f'Sumber fusi: {b_txt} · {s_txt}</span>'
        )

    safe_title = html.escape(hit.title)
    safe_url = html.escape(hit.url)
    title_html = (
        f'<a href="{safe_url}" target="_blank" rel="noopener noreferrer">{safe_title} '
        f'{svg_icon("external-link", 14, "#C2A25E")}</a>'
        if hit.url
        else safe_title
    )

    date_html = f"Terbit: {html.escape(hit.publish_date)}" if hit.publish_date else ""
    cat_html = (
        f'<span class="tki-cat-chip">{html.escape(hit.category)}</span>'
        if hit.category
        else ""
    )

    st.markdown(
        f"""
        <div class="tki-result" style="--accent-color:{accent};">
            <div class="tki-result-top">
                <div style="display:flex;flex-wrap:wrap;align-items:center;gap:0.45rem;">
                    <span class="tki-rank-chip">#{hit.rank:02d}</span>
                    <span class="tki-doc-chip">{html.escape(hit.doc_id)}</span>
                    {cat_html}
                    {relevance_badge(hit.is_relevant)}
                </div>
                <span class="tki-score-box">{score_label}</span>
            </div>
            <div class="tki-result-title">{title_html}</div>
            <div class="tki-snippet">
                <span class="tki-snippet-label">{html.escape(snippet_label)}</span>
                {html.escape(hit.snippet)}
            </div>
            <div class="tki-result-foot">
                <span>{date_html}</span>
                {rank_breakdown}
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )


def render_cover_card(
    *,
    doc_id: str,
    title: str,
    category: str,
    publish_date: str,
    url: str,
    subtitle: str = "",
    accent_color: str = "#C2A25E",
) -> None:
    """Kartu sampul arsip ala mode 'A list' di library.jjangik.kr (indeks, judul, garis pendek, imprint)."""
    safe_title = html.escape(title)
    safe_url = html.escape(url)
    title_el = (
        f'<a href="{safe_url}" target="_blank" rel="noopener noreferrer" '
        f'style="color:#f1ece2;text-decoration:none;">{safe_title}</a>'
        if url
        else safe_title
    )
    snippet_el = (
        f'<div style="font-size:0.8rem;color:rgba(241,236,226,0.72);line-height:1.5;">{html.escape(subtitle)}</div>'
        if subtitle
        else ""
    )
    st.markdown(
        f"""
        <div class="tki-cover-card" style="--cover-accent:{accent_color};">
            <div>
                <div style="display:flex;justify-content:space-between;align-items:center;gap:0.4rem;margin-bottom:0.55rem;">
                    <span class="tki-cat-chip">{html.escape(category)}</span>
                    <span style="font-family:var(--mono);font-size:0.72rem;color:rgba(241,236,226,0.56);">{html.escape(publish_date[:10])}</span>
                </div>
                <div style="font-size:0.95rem;font-weight:600;line-height:1.38;color:#f1ece2;">{title_el}</div>
                <div class="tki-cover-rule"></div>
                {snippet_el}
            </div>
            <div class="tki-cover-foot">
                <span style="color:#f1ece2;font-weight:600;">{html.escape(doc_id)}</span>
                <span>ANTARA NEWS</span>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )
