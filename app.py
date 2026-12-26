"""Semantic Library — Ruang Arsip Berita Nasional (Implementasi Web Tugas 3 TKI).

Kelompok 16 · Faris Zaki Ahnaf (202310370311174) · Paulus Leo Martin (202310370311189)
Mengadaptasi estetika Quiet Editorial Study (design.md) pada sistem Temu Kembali Informasi
300 Berita ANTARA News: TF-IDF, BM25, Semantic Search (multilingual-e5-small), & Hybrid RRF.
"""

from __future__ import annotations

import html
import streamlit as st

from src.config import METHOD_COLORS, PROJECT_META
from src.data_loader import load_research_bundle
from src.styles import inject_design_system_css, svg_icon
from src.ui_helpers import render_button
from src.views.deep_analysis import render_deep_analysis
from src.views.evaluation import render_evaluation
from src.views.methodology import render_methodology
from src.views.overview import render_overview
from src.views.search_lab import render_search_lab

PAGES = [
    ("Ruang Baca", "01", "home", "Ringkasan penelitian & rak 4 metode"),
    ("Mesin Pencari", "02", "search", "Cari 300 berita & adu metode side-by-side"),
    ("Evaluasi", "03", "bar-chart", "Benchmark Set A vs Set B & AP@10"),
    ("Analisis", "04", "microscope", "Studi kasus Q13/P3/P7, skor E5 & sensitivitas"),
    ("Arsip & Info", "05", "database", "Korpus 300 berita, metodologi, tim & ZIP"),
]
PAGE_NAMES = [p[0] for p in PAGES]


def _navigate_to(page_name: str) -> None:
    if page_name in PAGE_NAMES:
        st.session_state["_nav_target"] = page_name
        st.rerun()


def main() -> None:
    st.set_page_config(
        page_title="Semantic Library · Arsip Berita Nasional — TKI Kelompok 16",
        page_icon="S",
        layout="wide",
        initial_sidebar_state="collapsed",
    )

    inject_design_system_css()
    bundle = load_research_bundle()

    # Sinkronkan perpindahan halaman sebelum widget dirender
    if "_nav_target" in st.session_state:
        target = st.session_state.pop("_nav_target")
        if target in PAGE_NAMES:
            st.session_state["current_page"] = target
            st.session_state["sidebar_nav_radio"] = target

    if "current_page" not in st.session_state:
        st.session_state["current_page"] = PAGE_NAMES[0]
    if "sidebar_nav_radio" not in st.session_state:
        st.session_state["sidebar_nav_radio"] = st.session_state["current_page"]

    # Sidebar Utility Drawer (opsional, collapsed secara default agar kanvas editorial lapang)
    with st.sidebar:
        st.markdown(
            f"""
            <div style="padding:0.2rem 0 0.85rem 0;border-bottom:1px solid rgba(241,236,226,0.14);margin-bottom:0.85rem;">
                <div class="tki-wordmark" style="font-size:1.2rem;">
                    <strong>{html.escape(PROJECT_META["brand_strong"])}</strong>
                    <span>{html.escape(PROJECT_META["brand_light"])}</span>
                </div>
                <div class="tki-wordmark-sub">Tugas 3 &middot; Kelompok 16</div>
            </div>
            """,
            unsafe_allow_html=True,
        )

        sidebar_choice = st.radio(
            "Navigasi Cepat",
            PAGE_NAMES,
            label_visibility="collapsed",
            key="sidebar_nav_radio",
        )
        if sidebar_choice != st.session_state["current_page"]:
            st.session_state["current_page"] = sidebar_choice

        # Status bobot penelitian di drawer
        if bundle.source_mode == "live":
            emb_shape = (
                f"{bundle.embeddings.shape[0]}×{bundle.embeddings.shape[1]}"
                if bundle.embeddings is not None
                else "300×384"
            )
            st.markdown(
                f"""
                <div class="tki-status-box tki-status-live">
                    <strong>{svg_icon("check-circle", 14, "#86EFAC")} Bobot Penelitian Aktif</strong><br/>
                    {len(bundle.docs_df)} berita ANTARA News &middot; <code>embeddings_dokumen.npy</code> ({emb_shape} float32).
                </div>
                """,
                unsafe_allow_html=True,
            )
        else:
            st.markdown(
                f"""
                <div class="tki-status-box tki-status-snapshot">
                    <strong>{svg_icon("info", 14, "#F09A49")} Mode Snapshot</strong><br/>
                    Unggah <code>hasil_tugas3.zip</code> di menu Arsip &amp; Info untuk mengaktifkan 300 berita live.
                </div>
                """,
                unsafe_allow_html=True,
            )

        legend_items = "".join(
            f'<div style="display:flex;align-items:center;gap:0.5rem;margin-bottom:0.32rem;">'
            f'<span style="width:9px;height:9px;border-radius:50%;background:{METHOD_COLORS[m]};display:inline-block;"></span>'
            f'<span>{html.escape(m)}</span></div>'
            for m in ("TF-IDF", "BM25", "Semantic", "Hybrid (RRF)")
        )
        st.markdown(
            f"""
            <div style="margin-top:1rem;padding-top:0.8rem;border-top:1px solid rgba(241,236,226,0.14);font-size:0.8rem;color:rgba(241,236,226,0.78);">
                <div style="font-family:var(--mono);font-size:0.68rem;letter-spacing:0.14em;text-transform:uppercase;color:rgba(241,236,226,0.52);margin-bottom:0.5rem;">
                    Legenda Metode (Dark Calibrated)
                </div>
                {legend_items}
            </div>
            """,
            unsafe_allow_html=True,
        )

    # =========================================================================
    # TOP EDITORIAL HUD (Dual-Weight Wordmark + Status Pill + Indexed Nav Bar)
    # =========================================================================
    if bundle.source_mode == "live":
        emb_lbl = (
            f"{bundle.embeddings.shape[0]}×{bundle.embeddings.shape[1]}"
            if bundle.embeddings is not None
            else "300×384"
        )
        hud_pill = (
            f'<span class="tki-hud-pill">'
            f'<span style="width:7px;height:7px;border-radius:50%;background:#86EFAC;display:inline-block;"></span>'
            f'Bobot Penelitian Aktif &middot; {len(bundle.docs_df)} Berita &middot; E5 {emb_lbl}'
            f'</span>'
        )
    else:
        hud_pill = (
            f'<span class="tki-hud-pill">'
            f'<span style="width:7px;height:7px;border-radius:50%;background:#F09A49;display:inline-block;"></span>'
            f'Mode Snapshot Penelitian'
            f'</span>'
        )

    st.markdown(
        f"""
        <div class="tki-topbar">
            <div>
                <div class="tki-wordmark">
                    <strong>{html.escape(PROJECT_META["brand_strong"])}</strong>
                    <span>{html.escape(PROJECT_META["brand_light"])}</span>
                </div>
                <div class="tki-wordmark-sub">Arsip Berita Nasional &middot; {html.escape(PROJECT_META["course"])} &middot; {html.escape(PROJECT_META["group"])}</div>
            </div>
            {hud_pill}
        </div>
        """,
        unsafe_allow_html=True,
    )

    # Bar navigasi horizontal 5 halaman (min-height 44px, active = high-contrast ivory)
    nav_cols = st.columns(len(PAGES), gap="small")
    current_page = st.session_state["current_page"]
    for col, (name, num, _icon, desc) in zip(nav_cols, PAGES):
        with col:
            is_active = current_page == name
            if render_button(
                f"{num} · {name}",
                key=f"top_nav_{num}",
                help=desc,
                type="primary" if is_active else "secondary",
            ):
                if not is_active:
                    _navigate_to(name)

    # Render halaman aktif
    if current_page == "Ruang Baca":
        render_overview(bundle, _navigate_to)
    elif current_page == "Mesin Pencari":
        render_search_lab(bundle)
    elif current_page == "Evaluasi":
        render_evaluation(bundle)
    elif current_page == "Analisis":
        render_deep_analysis(bundle)
    elif current_page == "Arsip & Info":
        render_methodology(bundle)

    # Footer editorial tipis
    st.markdown(
        f"""
        <div style="margin-top:3rem;padding-top:1rem;border-top:1px solid rgba(241,236,226,0.12);font-size:0.78rem;color:rgba(241,236,226,0.56);display:flex;flex-wrap:wrap;justify-content:space-between;gap:0.6rem;">
            <span>
                <strong style="color:#f1ece2;font-weight:600;">Semantic</strong>
                <span style="font-weight:300;color:rgba(241,236,226,0.78);"> Library</span>
                &middot; {html.escape(PROJECT_META["course"])} &middot; Faris Zaki Ahnaf &amp; Paulus Leo Martin
            </span>
            <span style="font-family:var(--mono);font-size:0.73rem;">
                300 Berita ANTARA News &middot; <code>{html.escape(PROJECT_META["model_primary"])}</code>
            </span>
        </div>
        """,
        unsafe_allow_html=True,
    )


if __name__ == "__main__":
    main()
