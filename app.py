"""Semantic Library — Ruang Baca 3D Interaktif + Buku Jurnal Terbuka (Tugas 3 TKI).

Kelompok 16 · Faris Zaki Ahnaf (202310370311174) · Paulus Leo Martin (202310370311189)
Mode default: Ruang Baca 3D Three.js fullscreen dengan Penjaga Perpustakaan dan 10 buku
jurnal terbuka bergaya kertas dot-grid.
Mode Live E5: Meja Penjaga Python (encoder `intfloat/multilingual-e5-small` × `embeddings_dokumen.npy`)
dengan antarmuka buku catatan terbuka yang serasi dengan tema ruang baca.
"""

from __future__ import annotations

import importlib
import os
import sys

import streamlit as st

_WATCHED_SRC_MODULES = (
    "src.config",
    "src.styles",
    "src.ui_helpers",
    "src.room_builder",
    "src.views.search_lab",
)


def _refresh_stale_src_modules() -> None:
    """Sinkronkan modul `src.*` di sys.modules terhadap berkas terbaru di disk.

    Pada Streamlit Community Cloud, `git pull` memperbarui berkas ke dalam proses
    Python yang sedang berjalan. Jika modul seperti `src.styles` masih tertahan di
    `sys.modules` versi lama, `from src.styles import ...` akan gagal dengan
    ImportError. Fungsi ini hanya me-reload modul bila mtime berkas berubah.
    """
    for mod_name in _WATCHED_SRC_MODULES:
        mod = sys.modules.get(mod_name)
        if mod is None:
            continue
        mod_file = getattr(mod, "__file__", None)
        if not mod_file or not os.path.exists(mod_file):
            continue
        try:
            disk_mtime = os.path.getmtime(mod_file)
        except OSError:
            continue
        if getattr(mod, "__app_loaded_mtime__", None) != disk_mtime:
            try:
                reloaded = importlib.reload(mod)
            except KeyError:
                sys.modules.pop(mod_name, None)
                reloaded = importlib.import_module(mod_name)
            setattr(reloaded, "__app_loaded_mtime__", disk_mtime)


def _stamp_src_module_mtimes() -> None:
    """Catat mtime awal modul `src.*` agar rerun biasa tidak memicu reload."""
    for mod_name in _WATCHED_SRC_MODULES:
        mod = sys.modules.get(mod_name)
        mod_file = getattr(mod, "__file__", None) if mod is not None else None
        if mod is not None and mod_file and os.path.exists(mod_file):
            if getattr(mod, "__app_loaded_mtime__", None) is None:
                try:
                    setattr(mod, "__app_loaded_mtime__", os.path.getmtime(mod_file))
                except OSError:
                    pass


_refresh_stale_src_modules()

from src.data_loader import load_research_bundle
from src.room_builder import TEMPLATE_PATH, render_study_room_html
from src.styles import inject_notebook_search_css
from src.ui_helpers import render_button
from src.views.search_lab import render_search_lab

_stamp_src_module_mtimes()


def _render_room_iframe(room_html: str) -> None:
    """Render HTML Ruang Baca 3D memakai `st.iframe` (tanpa warning deprecated)."""
    if hasattr(st, "iframe"):
        st.iframe(
            room_html,
            width="stretch",
            height=900,
            alt="Ruang Baca 3D Interaktif Semantic Library",
        )
    else:
        import streamlit.components.v1 as components

        components.html(room_html, height=900, scrolling=False)


def _inject_fullscreen_room_chrome() -> None:
    """Sembunyikan seluruh chrome standar Streamlit agar ruang baca 3D memenuhi 100vw × 100vh."""
    st.markdown(
        """
        <style>
        @import url('https://fonts.googleapis.com/css2?family=Kalam:wght@700&family=Patrick+Hand&display=swap');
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
        div[data-testid="stIFrame"],
        iframe[title="st.iframe"],
        iframe[title="Ruang Baca 3D Interaktif Semantic Library"],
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
        /* Tombol kertas krem mengambang di pojok kanan bawah (kompatibel Streamlit 1.35-1.65+) */
        div[data-testid="stButton"] {
            position: fixed !important;
            right: 68px !important;
            bottom: 18px !important;
            z-index: 99999 !important;
            width: auto !important;
        }
        div[data-testid="stButton"] button,
        button[data-testid="stBaseButton-secondary"] {
            min-height: 42px !important;
            padding: 0 18px !important;
            border-radius: 999px !important;
            background: #f6efe0 !important;
            background-color: #f6efe0 !important;
            border: 1.8px solid #3d3127 !important;
            color: #221b15 !important;
            font-family: "Patrick Hand", "Kalam", sans-serif !important;
            font-size: 15.5px !important;
            font-weight: 700 !important;
            letter-spacing: 0.01em !important;
            box-shadow: 0 8px 24px rgba(0, 0, 0, 0.58), 2px 3px 0 #3d3127 !important;
            transition: background-color 0.2s ease, transform 0.2s ease !important;
        }
        div[data-testid="stButton"] button p {
            color: #221b15 !important;
            -webkit-text-fill-color: #221b15 !important;
        }
        div[data-testid="stButton"] button:hover,
        button[data-testid="stBaseButton-secondary"]:hover {
            background: #ebcf9b !important;
            background-color: #ebcf9b !important;
            color: #16100a !important;
            transform: translateY(-2px) !important;
        }
        @media (max-width: 760px) {
            div[data-testid="stButton"] {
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
        st.session_state["view_surface"] = "3d_room"

    bundle = load_research_bundle()

    # MODE 1 (DEFAULT): RUANG BACA 3D THREE.JS + PENJAGA PERPUSTAKAAN + 10 BUKU TERBUKA
    if st.session_state["view_surface"] == "3d_room":
        _inject_fullscreen_room_chrome()
        tpl_mtime = int(os.path.getmtime(TEMPLATE_PATH)) if TEMPLATE_PATH.exists() else 0
        sig = (
            f"bookv3_{tpl_mtime}_{bundle.source_mode}_"
            f"{len(bundle.docs_df) if bundle.docs_df is not None else 0}_{bundle.has_embeddings}"
        )
        room_html = render_study_room_html(sig)
        _render_room_iframe(room_html)

        if st.button(
            "Tanya Penjaga · Live E5 →",
            key="open_live_e5_btn",
            type="secondary",
            help="Buka Meja Pencarian Live E5 Python untuk mengetik query bebas dengan intfloat/multilingual-e5-small × embeddings_dokumen.npy",
        ):
            st.session_state["view_surface"] = "live_e5"
            st.rerun()
        return

    # MODE 2: MEJA PENJAGA PERPUSTAKAAN — LIVE E5 PYTHON DALAM TEMA BUKU CATATAN TERBUKA
    inject_notebook_search_css()

    top_l, top_r = st.columns([3.2, 1.3], gap="medium")
    with top_l:
        st.markdown(
            """
            <div class="nb-desk-head">
                <div style="display:flex;align-items:center;gap:12px;">
                    <svg width="42" height="42" viewBox="0 0 32 32" aria-hidden="true" style="flex-shrink:0;">
                        <circle cx="16" cy="16" r="15" fill="#e8d8be" stroke="#3d3127" stroke-width="1.5"/>
                        <path d="M8 27c1-5 4-7 8-7s7 2 8 7" fill="#5e4330"/>
                        <circle cx="16" cy="13" r="5.5" fill="#f1cfb0"/>
                        <path d="M10.5 12c0-4 2.5-6 5.5-6s5.5 2 5.5 6c-1.5-2-3.5-2.5-5.5-2.5S12 10 10.5 12z" fill="#3a2a1e"/>
                        <circle cx="13.8" cy="13.5" r="1.7" fill="none" stroke="#221b15" stroke-width="1.1"/>
                        <circle cx="18.2" cy="13.5" r="1.7" fill="none" stroke="#221b15" stroke-width="1.1"/>
                        <line x1="15.5" y1="13.5" x2="16.5" y2="13.5" stroke="#221b15" stroke-width="1.1"/>
                    </svg>
                    <div>
                        <div class="nb-title">Meja Penjaga Perpustakaan · Live Search E5</div>
                        <div class="nb-sub">Pencarian query bebas dengan bobot <code>embeddings_dokumen.npy</code> (300×384) &amp; indeks Sastrawi precomputed</div>
                    </div>
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )
    with top_r:
        st.markdown('<div style="height:8px;"></div>', unsafe_allow_html=True)
        if render_button(
            "← Kembali ke Rak Buku 3D",
            key="back_to_3d_room_btn",
            type="primary",
            help="Tutup buku pencarian live dan kembali ke Ruang Baca 3D",
        ):
            st.session_state["view_surface"] = "3d_room"
            st.rerun()

    render_search_lab(bundle)


if __name__ == "__main__":
    main()
