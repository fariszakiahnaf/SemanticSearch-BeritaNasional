"""Halaman 01: Ruang Baca — Beranda Editorial, Rak Buku 4 Metode Interaktif, & Temuan Inti."""

from __future__ import annotations

import html
import streamlit as st

from src.config import (
    METHOD_COLORS,
    METHOD_DESCRIPTIONS,
    METHOD_SHELF_BOOKS,
    PROJECT_META,
)
from src.data_loader import ResearchBundle
from src.styles import method_badge, svg_icon
from src.ui_helpers import callout, render_button, render_glass_hint, section_header


def render_overview(bundle: ResearchBundle, navigate_to) -> None:
    authors_html = " &middot; ".join(
        f"<strong>{html.escape(a['name'])}</strong> ({html.escape(a['nim'])})"
        for a in PROJECT_META["authors"]
    )

    # Hero Ruang Baca Editorial
    st.markdown(
        f"""
        <div class="tki-hero">
            <div class="tki-hero-kicker">
                {svg_icon("book-open", 14, "#C9B68F")}
                <span>{html.escape(PROJECT_META["course"])} &bull; {html.escape(PROJECT_META["group"])}</span>
            </div>
            <h1>Semantic Search <span class="light">Berita Nasional</span></h1>
            <p>
                Ruang eksplorasi interaktif untuk membandingkan secara objektif <strong>4 metode temu kembali
                informasi</strong> — TF-IDF, BM25, Semantic Search berbasis Transformer
                <code>intfloat/multilingual-e5-small</code>, dan Hybrid Search (RRF) — di atas
                <strong>300 arsip berita ANTARA News</strong>.
            </p>
            <div class="tki-hero-meta">
                <span>Peneliti: {authors_html}</span>
                <span>Korpus: <strong>300 Berita</strong> (150 Politik &middot; 150 Hukum)</span>
                <span>Evaluasi: <strong>26 Query</strong> (15 Set A Asli &middot; 11 Set B Parafrase)</span>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    render_glass_hint(
        "<strong>Baru pertama kali berkunjung?</strong> Pilih salah satu buku metode di rak bawah untuk melihat cara kerjanya, "
        "lalu langsung uji coba parafrase di <strong>02 · Mesin Pencari</strong>."
    )

    # KPI Strip 4 metrik utama penelitian
    avg_a = bundle.eval_avg[bundle.eval_avg["set"] == "A"].set_index("metode")
    avg_b = bundle.eval_avg[bundle.eval_avg["set"] == "B"].set_index("metode")

    bm25_a = float(avg_a.loc["BM25", "MAP@10"])
    sem_a = float(avg_a.loc["Semantic", "MAP@10"])
    hyb_b = float(avg_b.loc["Hybrid (RRF)", "MAP@10"])
    bm25_b = float(avg_b.loc["BM25", "MAP@10"])
    sem_mrr_a = float(avg_a.loc["Semantic", "MRR@10"])

    st.markdown(
        f"""
        <div class="tki-kpi-grid">
            <div class="tki-kpi">
                <div class="tki-kpi-label">{svg_icon("database", 13, "#C2A25E")} Korpus Arsip</div>
                <div class="tki-kpi-value">{bundle.info.get("n_dokumen", 300)} Berita</div>
                <div class="tki-kpi-sub">ANTARA News (150 Politik, 150 Hukum) &middot; {bundle.info.get("kosakata", 6389):,} term unik</div>
            </div>
            <div class="tki-kpi">
                <div class="tki-kpi-label">{svg_icon("bar-chart", 13, "#C9B68F")} Juara Set A (Asli)</div>
                <div class="tki-kpi-value">BM25 {bm25_a:.3f}</div>
                <div class="tki-kpi-sub">MAP@10 tertinggi pada 15 query kata kunci (Semantic: {sem_a:.3f}, MRR@10: {sem_mrr_a:.3f})</div>
            </div>
            <div class="tki-kpi">
                <div class="tki-kpi-label">{svg_icon("git-merge", 13, "#F09A49")} Juara Set B (Parafrase)</div>
                <div class="tki-kpi-value">Hybrid {hyb_b:.3f}</div>
                <div class="tki-kpi-sub">MAP@10 terbaik saat kata query berbeda dari berita (BM25: {bm25_b:.3f}, MRR@10: 0.920)</div>
            </div>
            <div class="tki-kpi">
                <div class="tki-kpi-label">{svg_icon("cpu", 13, "#6DA3FF")} Bobot Embedding</div>
                <div class="tki-kpi-value">384 Dimensi</div>
                <div class="tki-kpi-sub"><code>multilingual-e5-small</code> &middot; 117,7 jt param &middot; batas 512 token</div>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    # =========================================================================
    # RAK BUKU INTERAKTIF 4 METODE (Adaptasi "The Shelf" + Hairline Callout)
    # =========================================================================
    section_header(
        "Rak 4 Metode Pencarian (Pilih Buku untuk Membaca Anotasi)",
        icon="shelf-view",
        subtitle="Setiap punggung buku mewakili satu metode temu kembali informasi yang diuji pada korpus yang sama.",
    )

    if "selected_shelf_method" not in st.session_state:
        st.session_state["selected_shelf_method"] = "Hybrid (RRF)"
    active_method = st.session_state["selected_shelf_method"]

    # Visual Rak Buku Walnut + 4 Punggung Buku Tinggi Organik
    spines_html = []
    for book in METHOD_SHELF_BOOKS:
        is_act = " is-active" if book["method"] == active_method else ""
        spines_html.append(
            f"""
            <div class="tki-spine{is_act}" style="background:{book['spine_bg']};color:{book['spine_ink']};min-height:{book['height_px']}px;">
                <div>
                    <div class="tki-spine-idx">{book['index']}</div>
                    <div class="tki-spine-name">{html.escape(book['method'])}</div>
                    <div style="font-size:0.77rem;line-height:1.38;opacity:0.86;">{html.escape(book['tagline'])}</div>
                </div>
                <div class="tki-spine-metric">
                    Set A {book['set_a_map']:.3f} &middot; Set B {book['set_b_map']:.3f}
                </div>
            </div>
            """
        )

    st.markdown(
        f"""
        <div class="tki-shelf-stage">
            <div class="tki-shelf-row">{''.join(spines_html)}</div>
            <div class="tki-walnut-ledge"></div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    # Tombol tarik buku (target sentuh >= 44px)
    shelf_btns = st.columns(4, gap="small")
    for col, book in zip(shelf_btns, METHOD_SHELF_BOOKS):
        with col:
            is_act = book["method"] == active_method
            if render_button(
                f"{book['index']} · {book['method']}",
                key=f"shelf_pick_{book['index']}",
                type="primary" if is_act else "secondary",
            ):
                st.session_state["selected_shelf_method"] = book["method"]
                st.rerun()

    # Hairline 1px Architectural Callout untuk metode yang sedang ditarik dari rak
    desc = METHOD_DESCRIPTIONS[active_method]
    m_color = METHOD_COLORS[active_method]
    a_row = avg_a.loc[active_method]
    b_row = avg_b.loc[active_method]

    st.markdown(
        f"""
        <div class="tki-tether-wrap">
            <div class="tki-tether-line"></div>
            <div class="tki-tether-card" style="--accent-color:{m_color};">
                <div style="display:flex;flex-wrap:wrap;justify-content:space-between;align-items:center;gap:0.5rem;margin-bottom:0.55rem;">
                    <div style="display:flex;align-items:center;gap:0.6rem;">
                        {method_badge(active_method)}
                        <span style="font-family:var(--mono);font-size:0.77rem;color:rgba(241,236,226,0.72);">{html.escape(desc['short'])}</span>
                    </div>
                    <span style="font-family:var(--mono);font-size:0.78rem;color:#F1ECE2;">
                        Set A MAP@10: <strong>{float(a_row['MAP@10']):.3f}</strong> &middot;
                        Set B MAP@10: <strong>{float(b_row['MAP@10']):.3f}</strong> &middot;
                        Set A MRR@10: <strong>{float(a_row['MRR@10']):.3f}</strong>
                    </span>
                </div>
                <p style="margin:0 0 0.55rem 0;font-size:0.93rem;line-height:1.62;color:rgba(241,236,226,0.90);max-width:78ch;">
                    <strong>Cara kerja:</strong> {html.escape(desc['how'])}
                </p>
                <div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(240px,1fr));gap:0.75rem;padding-top:0.6rem;border-top:1px solid rgba(241,236,226,0.12);font-size:0.86rem;line-height:1.55;">
                    <div><strong style="color:#86EFAC;">Unggul saat:</strong> <span style="color:rgba(241,236,226,0.84);">{html.escape(desc['strength'])}</span></div>
                    <div><strong style="color:#FCA5A5;">Batasannya:</strong> <span style="color:rgba(241,236,226,0.84);">{html.escape(desc['limit'])}</span></div>
                    <div><strong style="color:#FFC994;">Membaca skor:</strong> <span style="color:rgba(241,236,226,0.84);">{html.escape(desc['score_note'])}</span></div>
                </div>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    # Ringkasan Masalah & Rancangan Uji Dua Set
    section_header(
        "Inti Penelitian dalam 60 Detik",
        icon="sparkles",
        subtitle="Mengapa pencocokan kata persis tidak selalu cukup — dan mengapa Semantic Search juga bukan solusi sempurna di semua kasus.",
    )

    col_prob, col_exp = st.columns(2, gap="medium")
    with col_prob:
        st.markdown(
            """
            <div class="tki-card tki-card-accent">
                <h4>Lexical Gap vs Semantic Drift</h4>
                <p>
                    Metode klasik (<strong>TF-IDF</strong> &amp; <strong>BM25</strong>) sangat presisi bila kata query
                    muncul persis di berita (contoh: <code>over kapasitas lapas</code>). Namun saat pengguna mengetik
                    dengan bahasanya sendiri seperti <em>"penjara terlalu penuh melebihi daya tampung"</em>, mesin
                    klasik kesulitan menemukan beritanya.
                </p>
                <p>
                    Sebaliknya, <strong>Semantic Search</strong> menangkap konteks parafrase, tetapi dapat kehilangan
                    fokus pada query 1 kata (<code>sabu</code>) atau terkecoh asosiasi umum (<em>"timur Indonesia"</em>
                    tertukar <em>"Timur Tengah"</em>). <strong>Hybrid Search (RRF)</strong> diuji untuk memadukan kekuatan keduanya.
                </p>
            </div>
            """,
            unsafe_allow_html=True,
        )
    with col_exp:
        st.markdown(
            """
            <div class="tki-card" style="border-left: 3px solid #F09A49;">
                <h4>Dua Set Evaluasi (Selalu Dilaporkan Terpisah)</h4>
                <p>
                    <strong>Set A — 15 Query Asli (Q1–Q15):</strong> Menggunakan query dan <em>ground truth</em>
                    manual Tugas 2 tanpa perubahan (11 query umum + 4 query pendek satu kata). Ini set evaluasi utama
                    sekaligus verifikasi konsistensi hasil Tugas 2.
                </p>
                <p>
                    <strong>Set B — 11 Query Parafrase (P1–P11):</strong> Parafrase dari Q1–Q11 yang ditetapkan
                    <em>sebelum</em> Semantic Search dijalankan untuk menguji kasus tanpa kecocokan kata persis —
                    sengaja menantang metode klasik dan tidak dibaca sebagai kinerja umum.
                </p>
            </div>
            """,
            unsafe_allow_html=True,
        )

    # 3 Temuan Utama
    f1, f2, f3 = st.columns(3, gap="medium")
    with f1:
        st.markdown(
            """
            <div class="tki-card">
                <h4>1. BM25 Juara di Kata Kunci (Set A)</h4>
                <p>
                    <strong>BM25 mencapai MAP@10 = 0,973</strong> dan TF-IDF 0,962 (cocok 100% dengan Tugas 2),
                    mengungguli Semantic (0,836) dan Hybrid (0,918). Meski begitu, <strong>MRR@10 Semantic = 1,000</strong>
                    — peringkat #1 Semantic selalu relevan di seluruh 15 query Set A.
                </p>
            </div>
            """,
            unsafe_allow_html=True,
        )
    with f2:
        st.markdown(
            """
            <div class="tki-card">
                <h4>2. Hybrid RRF Juara di Parafrase (Set B)</h4>
                <p>
                    Pada query parafrase, <strong>Hybrid (RRF)</strong> memimpin hampir semua metrik:
                    <strong>MAP@10 = 0,639</strong>, <strong>MRR@10 = 0,920</strong>, dan <strong>R@10 = 0,649</strong>
                    — lebih stabil daripada BM25 (0,605) maupun Semantic murni (0,580).
                </p>
            </div>
            """,
            unsafe_allow_html=True,
        )
    with f3:
        st.markdown(
            """
            <div class="tki-card">
                <h4>3. Pemotongan 512 Token &amp; Per Paragraf</h4>
                <p>
                    Rata-rata berita memiliki <strong>570,8 token</strong> sehingga <strong>170 dari 300 berita</strong>
                    terpotong batas 512 token. Embedding <em>per paragraf</em> (4.206 chunk) menaikkan MAP@10 Semantic
                    menjadi <strong>0,875</strong> (Set A) dan <strong>0,646</strong> (Set B).
                </p>
            </div>
            """,
            unsafe_allow_html=True,
        )

    callout(
        "<strong>Catatan Kejujuran Ilmiah (Skor Model E5):</strong> "
        "Skor cosine <code>intfloat/multilingual-e5-small</code> secara alami berkumpul di rentang <strong>0,70–0,91</strong> "
        "(bahkan peringkat #300 tetap ≥ 0,70). Jadi <strong>skor 0,80 tidak otomatis berarti relevan</strong> — yang bermakna "
        "adalah <strong>urutan peringkatnya</strong>. Semantic Search menghitung kedekatan vektor model, bukan 'memahami seperti manusia'.",
        kind="warn",
    )

    # Navigasi Cepat
    section_header("Lanjutkan Eksplorasi", icon="search")
    nav1, nav2, nav3, nav4 = st.columns(4, gap="small")
    with nav1:
        if render_button("02 · Buka Mesin Pencari", type="primary", key="nav_btn_search"):
            navigate_to("Mesin Pencari")
    with nav2:
        if render_button("03 · Evaluasi Set A & B", key="nav_btn_eval"):
            navigate_to("Evaluasi")
    with nav3:
        if render_button("04 · Studi Kasus & Sensitivitas", key="nav_btn_deep"):
            navigate_to("Analisis")
    with nav4:
        if render_button("05 · Arsip Korpus & Tim", key="nav_btn_meth"):
            navigate_to("Arsip & Info")
