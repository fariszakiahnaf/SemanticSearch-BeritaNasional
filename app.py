"""Semantic Library — Ruang Baca 3D Interaktif untuk Tugas 3 Temu Kembali Informasi.

Kelompok 16 · Faris Zaki Ahnaf (202310370311174) · Paulus Leo Martin (202310370311189)
Mengadaptasi pengalaman spasial 3D Three.js dari `https://library.jjangik.kr/` secara utuh
di dalam Streamlit (mode default 100vw × 100vh), dilengkapi tombol khusus untuk masuk ke
panggung Live E5 Python (encoder `intfloat/multilingual-e5-small` × `embeddings_dokumen.npy`)
bagi pencarian query bebas berbahasa Indonesia.
"""

from __future__ import annotations

import streamlit as st
import streamlit.components.v1 as components

from src.data_loader import load_research_bundle
from src.room_builder import render_study_room_html
from src.styles import inject_design_system_css
from src.ui_helpers import render_button
from src.views.search_lab import render_search_lab


def _inject_fullscreen_room_chrome() -> None:
    """Sembunyikan seluruh chrome standar Streamlit agar kanvas 3D memenuhi 100vw × 100vh."""
    st.markdown(
        """
        <style>
        html, body, .stApp {
            background-color: #0b0a09 !important;
            overflow: hidden !important;
            margin: 0 !important;
            padding: 0 !important;
        }
        header[data-testid="stHeader"],
        footer,
        #MainMenu,
        section[data-testid="stSidebar"],
        div[data-testid="stToolbar"],
        div[data-testid="stDecoration"],
        div[data-testid="stStatusWidget"] {
            display: none !important;
            visibility: hidden !important;
        }
        .block-container {
            padding: 0 !important;
            margin: 0 !important;
            max-width: 100vw !important;
        }
        div[data-testid="stHtml"],
        iframe[title="st.iframe"],
        iframe {
            position: fixed !important;
            inset: 0 !important;
            width: 100vw !important;
            height: 100vh !important;
            border: none !important;
            margin: 0 !important;
            padding: 0 !important;
            z-index: 1 !important;
        }
        /* Tombol kaca buram mengambang di pojok kanan bawah untuk masuk Live E5 Python */
        div[data-testid="stButton"]:has(button[kind="secondary"]) {
            position: fixed !important;
            right: 22px !important;
            bottom: 20px !important;
            z-index: 99999 !important;
            width: auto !important;
        }
        div[data-testid="stButton"]:has(button[kind="secondary"]) button {
            min-height: 40px !important;
            padding: 0 16px !important;
            border-radius: 999px !important;
            background: rgba(12, 12, 14, 0.78) !important;
            backdrop-filter: blur(10px) !important;
            border: 1px solid rgba(201, 182, 143, 0.45) !important;
            color: #f1ece2 !important;
            font-size: 12.5px !important;
            font-weight: 500 !important;
            letter-spacing: -0.01em !important;
            box-shadow: 0 6px 22px rgba(0, 0, 0, 0.55) !important;
            transition: background-color 0.2s ease, border-color 0.2s ease, transform 0.2s ease !important;
        }
        div[data-testid="stButton"]:has(button[kind="secondary"]) button:hover {
            background: #f1ece2 !important;
            color: #161412 !important;
            border-color: #f1ece2 !important;
            transform: translateY(-1px) !important;
        }
        @media (max-width: 760px) {
            div[data-testid="stButton"]:has(button[kind="secondary"]) {
                right: 14px !important;
                bottom: 66px !important;
            }
        }
        </style>
        """,
        unsafe_allow_html=True,
    )


def main() -> None:
    st.set_page_config(
        page_title="Semantic Library · Ruang Arsip Berita Nasional — Kelompok 16",
        page_icon="S",
        layout="wide",
        initial_sidebar_state="collapsed",
    )

    if "view_surface" not in st.session_state:
        st.session_state["view_surface"] = "3d_room"  # "3d_room" | "live_e5"

    bundle = load_research_bundle()

    # =========================================================================
    # MODE 1 (DEFAULT): RUANG BACA 3D THREE.JS FULLSCREEN (library.jjangik.kr)
    # =========================================================================
    if st.session_state["view_surface"] == "3d_room":
        _inject_fullscreen_room_chrome()

        sig = f"{bundle.source_mode}_{len(bundle.docs_df) if bundle.docs_df is not None else 0}_{bundle.has_embeddings}"
        room_html = render_study_room_html(sig)
        components.html(room_html, height=900, scrolling=False)

        # Tombol kaca buram discreet di pojok kanan bawah -> pindah ke Live E5 Python
        if st.button(
            "Live E5 Python →",
            key="open_live_e5_btn",
            type="secondary",
            help="Buka pencarian query bebas real-time memakai encoder intfloat/multilingual-e5-small × embeddings_dokumen.npy",
        ):
            st.session_state["view_surface"] = "live_e5"
            st.rerun()
        return

    # =========================================================================
    # MODE 2: PANGGUNG LIVE E5 PYTHON (QUERY BEBAS TRANSFORMER + SAWrapper)
    # =========================================================================
    inject_design_system_css()

    top_l, top_r = st.columns([3.4, 1.1], gap="medium")
    with top_l:
        st.markdown(
            """
            <div class="tki-topbar" style="border-bottom:none;margin-bottom:0;padding-bottom:0;">
                <div>
                    <div class="tki-wordmark">
                        <strong>Semantic</strong>
                        <span>Library</span>
                    </div>
                    <div class="tki-wordmark-sub">Panggung Live Encoder Python &middot; intfloat/multilingual-e5-small &times; embeddings_dokumen.npy (300&times;384)</div>
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )
    with top_r:
        st.markdown('<div style="height:6px;"></div>', unsafe_allow_html=True)
        if render_button(
            "× Kembali ke Ruang 3D",
            key="back_to_3d_room_btn",
            type="primary",
            help="Tutup panggung Python dan kembali ke rak buku 3D Semantic Library",
        ):
            st.session_state["view_surface"] = "3d_room"
            st.rerun()

    st.markdown(
        '<div style="border-bottom:1px solid rgba(241,236,226,0.14);margin:0.5rem 0 1rem 0;"></div>',
        unsafe_allow_html=True,
    )

    render_search_lab(bundle)


if __name__ == "__main__":
    main()
