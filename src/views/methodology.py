"""Halaman 05: Arsip & Info — Kartu Diegetik (About/Tim), Korpus 300 Berita (Sampul vs Tabel),
Pipeline & Rumus Matematis, Daftar 26 Query, dan Pengelola Berkas ZIP.
"""

from __future__ import annotations

import math
import pandas as pd
import streamlit as st

from src.config import PROJECT_META
from src.data_loader import ResearchBundle, clear_all_caches, extract_uploaded_zip
from src.notebook_snapshot import SNAPSHOT_INFO
from src.styles import svg_icon
from src.text_processing import ABBREV
from src.ui_helpers import callout, render_button, render_cover_card, render_table, section_header


def render_methodology(bundle: ResearchBundle) -> None:
    section_header(
        "Arsip Korpus, Metodologi & Identitas Penelitian",
        icon="database",
        subtitle="Dokumentasi lengkap korpus 300 berita ANTARA News, rumus matematis 4 metode, daftar 26 query evaluasi, serta manajemen berkas bobot penelitian.",
    )

    # Dua Kartu Diegetik (Adaptasi Karpet Charcoal "About" & Pelat Kuningan "Contact" dari design.md)
    d1, d2 = st.columns([1.25, 1.0], gap="medium")
    with d1:
        st.markdown(
            """
            <div class="tki-rug-card">
                <div class="kicker">Manifesto &amp; Ruang Lingkup Penelitian</div>
                <h4><span style="font-weight:600;">Semantic</span> <span style="font-weight:300;opacity:0.84;">Library</span></h4>
                <p>
                    Dirancang untuk menjawab satu pertanyaan mendasar dalam <strong>Temu Kembali Informasi</strong>:
                    sejauh mana pencarian berbasis makna (<em>Transformer Embedding</em>) mengungguli atau justru kalah
                    dibanding metode leksikal klasik (TF-IDF &amp; BM25) pada berita berbahasa Indonesia?
                </p>
                <p style="color:rgba(241,236,226,0.76);font-size:0.84rem;">
                    Seluruh angka di web ini bersumber langsung dari eksperimen reproduktibel <code>Tugas3_Semantic_Search.ipynb</code>
                    (300 berita ANTARA News, 26 query Set A &amp; B, dan bobot <code>embeddings_dokumen.npy</code>).
                </p>
            </div>
            """,
            unsafe_allow_html=True,
        )
    with d2:
        st.markdown(
            """
            <div class="tki-brass-card">
                <div class="kicker">Tim Peneliti &bull; Kelompok 16</div>
                <h4>Temu Kembali Informasi</h4>
                <p style="margin-bottom:0.65rem;">
                    <strong>Faris Zaki Ahnaf</strong><br/>
                    <span style="font-family:var(--mono);font-size:0.8rem;color:#FFC994;">NIM 202310370311174</span>
                </p>
                <p style="margin-bottom:0.75rem;">
                    <strong>Paulus Leo Martin</strong><br/>
                    <span style="font-family:var(--mono);font-size:0.8rem;color:#FFC994;">NIM 202310370311189</span>
                </p>
                <div style="font-family:var(--mono);font-size:0.73rem;color:rgba(241,236,226,0.72);padding-top:0.6rem;border-top:1px solid rgba(194,162,94,0.32);">
                    Korpus: ANTARA News (Tugas 1) &middot; Baseline: Tugas 2 &middot; Model: multilingual-e5-small
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )

    st.markdown('<div style="height:0.6rem;"></div>', unsafe_allow_html=True)

    tab_corpus, tab_pipe, tab_queries, tab_files = st.tabs(
        [
            "Korpus 300 Berita & Model",
            "Pipeline & Rumus Matematis",
            "Daftar 26 Query (Set A & B)",
            "Status Berkas & Upload ZIP",
        ]
    )

    # -------------------------------------------------------------------------
    # TAB 1: KORPUS 300 BERITA (SAKELER SAMPUL ARSIP VS TABEL) & MODEL
    # -------------------------------------------------------------------------
    with tab_corpus:
        audit = bundle.info.get("corpus_audit", SNAPSHOT_INFO["corpus_audit"])
        model_info = bundle.info.get("model", SNAPSHOT_INFO["model"])
        versi = bundle.info.get("versi", SNAPSHOT_INFO["versi"])

        col_l, col_r = st.columns(2, gap="medium")
        with col_l:
            st.markdown("#### Audit & Statistik Korpus ANTARA News")
            corpus_rows = [
                ("Jumlah dokumen awal / dipakai", f"{audit.get('jumlah_dokumen_awal', 300)} / {audit.get('jumlah_dokumen_dipakai', 300)}"),
                ("Duplikat (doc_id / URL / isi / kosong)", "0 / 0 / 0 / 0 (100% bersih)"),
                ("Distribusi kategori", f"Politik: {audit.get('politik', 150)} · Hukum: {audit.get('hukum', 150)}"),
                ("Panjang artikel (rata-rata / median)", f"{audit.get('rata_kata', 363.7)} / {audit.get('median_kata', 337.5)} kata"),
                ("Rentang panjang (min – maks)", f"{audit.get('min_kata', 147)} – {audit.get('maks_kata', 1127)} kata"),
                ("Rentang tanggal terbit", f"{audit.get('terbit_paling_awal', '2025-12-19')} s.d. {audit.get('terbit_paling_akhir', '2026-10-13')}"),
                ("Kosakata indeks klasik", f"{bundle.info.get('kosakata', 6389):,} term unik · avgdl = {bundle.info.get('avgdl', 268.7):.1f}"),
                ("Jumlah paragraf (uji per-paragraf)", f"{bundle.info.get('n_paragraf', 4206):,} paragraf (≥ 5 kata)"),
            ]
            render_table(pd.DataFrame(corpus_rows, columns=["Parameter Korpus", "Nilai"]), hide_index=True)

        with col_r:
            st.markdown("#### Spesifikasi Model Semantic Search")
            model_rows = [
                ("Model Utama", str(model_info.get("model", PROJECT_META["model_primary"]))),
                ("Model Pembanding (Sensitivitas)", str(bundle.info.get("model_2", PROJECT_META["model_secondary"]))),
                ("Dimensi Embedding", f"{model_info.get('dimensi', 384)} dimensi (float32, L2-normalized)"),
                ("Batas Panjang Token", f"{model_info.get('batas_token', 512)} token"),
                ("Rata-rata Token Dokumen", f"{model_info.get('rata2_token_dokumen', 570.8)} token"),
                ("Dokumen Terpotong (> 512 token)", f"{model_info.get('dokumen_terpotong', 170)} dari 300 dokumen (56,7%)"),
                ("Ukuran Parameter", f"{model_info.get('parameter_juta', 117.7)} juta parameter"),
                ("Waktu Indexing 300 Dokumen (CPU)", f"{model_info.get('waktu_embedding_dokumen_detik', 168.9)} detik"),
            ]
            render_table(pd.DataFrame(model_rows, columns=["Spesifikasi", "Nilai"]), hide_index=True)

        with st.expander("Alasan Pemilihan `intfloat/multilingual-e5-small` & Versi Pustaka Notebook", expanded=False):
            st.markdown(
                """
                1. **Multibahasa termasuk Bahasa Indonesia**, sesuai bahasa korpus ANTARA News.
                2. **Dilatih khusus untuk pencarian teks asimetris (query–passage)**, bukan sekadar kemiripan antarkalimat.
                3. **Batas 512 token**, memuat bagian berita lebih utuh daripada model 128 token (MiniLM).
                4. **Ringan (117,7 juta parameter)** sehingga dapat dijalankan di CPU & Streamlit Cloud tanpa GPU.
                """
            )
            render_table(
                pd.DataFrame([{"Pustaka / Lingkungan": k, "Versi di Notebook": str(v)} for k, v in versi.items()]),
                hide_index=True,
            )

        # Penjelajah Korpus 300 Berita: Sakelar Sampul Arsip (A List) vs Tabel
        if bundle.is_live_corpus and bundle.docs_df is not None:
            st.markdown("#### Jelajahi Arsip 300 Berita & Inspektor Vektor 384-Dimensi")
            if "corpus_view_mode" not in st.session_state:
                st.session_state["corpus_view_mode"] = "covers"

            c_f1, c_f2, c_v1, c_v2 = st.columns([1.0, 1.8, 0.85, 0.85], gap="small")
            with c_f1:
                cat_pick = st.selectbox("Kategori", ["Semua", "Politik", "Hukum"], key="corpus_cat_filter")
            with c_f2:
                title_kw = st.text_input(
                    "Cari judul berita",
                    "",
                    placeholder="Contoh: karhutla, lapas, el-sisi...",
                    key="corpus_title_filter",
                )
            with c_v1:
                st.markdown('<div style="height:26px;"></div>', unsafe_allow_html=True)
                if render_button(
                    "Sampul Arsip",
                    key="corpus_btn_covers",
                    type="primary" if st.session_state["corpus_view_mode"] == "covers" else "secondary",
                ):
                    st.session_state["corpus_view_mode"] = "covers"
                    st.rerun()
            with c_v2:
                st.markdown('<div style="height:26px;"></div>', unsafe_allow_html=True)
                if render_button(
                    "Tabel Cepat",
                    key="corpus_btn_table",
                    type="primary" if st.session_state["corpus_view_mode"] == "table" else "secondary",
                ):
                    st.session_state["corpus_view_mode"] = "table"
                    st.rerun()

            sub_docs = bundle.docs_df.copy()
            if cat_pick != "Semua":
                sub_docs = sub_docs[sub_docs["category"].str.lower() == cat_pick.lower()]
            if title_kw.strip():
                sub_docs = sub_docs[sub_docs["title"].str.contains(title_kw.strip(), case=False, na=False)]

            st.caption(f"Menampilkan {len(sub_docs)} dari {len(bundle.docs_df)} arsip berita.")

            if st.session_state["corpus_view_mode"] == "covers" and not sub_docs.empty:
                page_size = 9
                total_pages = max(1, math.ceil(len(sub_docs) / page_size))
                page_num = st.number_input(
                    f"Halaman Arsip (1 – {total_pages})",
                    min_value=1,
                    max_value=total_pages,
                    value=1,
                    step=1,
                    key="corpus_cover_page",
                )
                start_i = (int(page_num) - 1) * page_size
                page_slice = sub_docs.iloc[start_i : start_i + page_size]

                grid_cols = st.columns(3, gap="medium")
                for idx, row_r in enumerate(page_slice.itertuples(index=False)):
                    body_preview = str(getattr(row_r, "isi_bersih", "") or "")[:115].strip()
                    if len(body_preview) == 115:
                        body_preview = body_preview.rsplit(" ", 1)[0] + " …"
                    cat_str = str(getattr(row_r, "category", ""))
                    accent = "#6DA3FF" if cat_str.lower() == "politik" else "#C9B68F"
                    with grid_cols[idx % 3]:
                        render_cover_card(
                            doc_id=str(getattr(row_r, "doc_id")),
                            title=str(getattr(row_r, "title")),
                            category=cat_str,
                            publish_date=str(getattr(row_r, "publish_date", "")),
                            url=str(getattr(row_r, "url", "")),
                            subtitle=body_preview,
                            accent_color=accent,
                        )
            else:
                cols_show = [c for c in ["doc_id", "title", "category", "publish_date", "url"] if c in sub_docs.columns]
                render_table(sub_docs[cols_show], hide_index=True, height=360)

            if not sub_docs.empty:
                with st.expander("Baca Teks Penuh & Inspeksi Vektor Embedding 384-d Dokumen", expanded=False):
                    doc_pick = st.selectbox(
                        "Pilih dokumen:",
                        sub_docs["doc_id"].tolist(),
                        format_func=lambda d: f"{d} — {sub_docs.loc[sub_docs['doc_id'] == d, 'title'].iloc[0]}",
                        key="corpus_doc_reader",
                    )
                    row_d = bundle.docs_df[bundle.docs_df["doc_id"] == doc_pick].iloc[0]
                    doc_idx = int(bundle.docs_df.index[bundle.docs_df["doc_id"] == doc_pick][0])
                    st.markdown(f"**{row_d['title']}**")
                    st.caption(
                        f"ID: `{row_d['doc_id']}` · Kategori: `{row_d['category']}` · "
                        f"Terbit: `{str(row_d['publish_date'])[:10]}` · {row_d['url']}"
                    )
                    if bundle.embeddings is not None:
                        vec = bundle.embeddings[doc_idx]
                        norm_v = float((vec @ vec) ** 0.5)
                        preview_dims = ", ".join(f"{x:+.4f}" for x in vec[:8])
                        st.code(
                            f"Bobot Embedding E5 [{doc_pick}] · dimensi={len(vec)} · L2-norm={norm_v:.6f}\n"
                            f"8 dimensi pertama: [{preview_dims}, ...]",
                            language="text",
                        )
                    body_txt = str(row_d.get("isi_bersih", "") or row_d.get("content", ""))
                    st.text_area("Isi berita bersih (`isi_bersih`)", body_txt, height=220, disabled=True)

    # -------------------------------------------------------------------------
    # TAB 2: PIPELINE & RUMUS
    # -------------------------------------------------------------------------
    with tab_pipe:
        c1, c2 = st.columns(2, gap="medium")
        with c1:
            st.markdown(
                """
                <div class="tki-card" style="border-top:3px solid #C9B68F;">
                    <h4>Jalur Prapemrosesan Klasik (TF-IDF &amp; BM25 — Tugas 2)</h4>
                    <p>
                        1. Hapus dateline <code>Kota (ANTARA) -</code> dan URL.<br/>
                        2. Case folding + hapus kutipan + satukan angka (<code>1.000 → 1000</code>) + ganti tanda hubung jadi spasi.<br/>
                        3. Ekspansi <strong>10 singkatan berita</strong> (<code>ABBREV</code>: karhutla, judol, ojol, napi, wbp, dll.).<br/>
                        4. Hapus stopword gabungan <strong>Sastrawi + NEWS_STOP</strong> (kecuali kata <code>tanpa</code>).<br/>
                        5. Stemming Bahasa Indonesia memakai <strong>Sastrawi</strong> (dipercepat <code>stem_cache.json</code>).
                    </p>
                </div>
                """,
                unsafe_allow_html=True,
            )
        with c2:
            st.markdown(
                """
                <div class="tki-card" style="border-top:3px solid #6DA3FF;">
                    <h4>Jalur Prapemrosesan Ringan (Semantic Search — Tugas 3)</h4>
                    <p>
                        1. Hanya menghapus dateline <code>Kota (ANTARA) -</code> dan URL.<br/>
                        2. <strong>Stopword &amp; imbuhan TIDAK dihapus</strong>, karena Transformer dilatih pada kalimat utuh.<br/>
                        3. Penggabungan dokumen: <code>judul + ". " + isi_bersih</code>.<br/>
                        4. Awalan asimetris wajib model E5: <code>passage: </code> untuk berita &amp; <code>query: </code> untuk query.<br/>
                        5. Normalisasi L2 ke panjang 1 sehingga dot product = cosine similarity.
                    </p>
                </div>
                """,
                unsafe_allow_html=True,
            )

        with st.expander("Lihat Kamus Ekspansi Singkatan Tugas 2 (ABBREV)", expanded=False):
            abbr_df = pd.DataFrame([{"Singkatan": k, "Ekspansi": v} for k, v in ABBREV.items()])
            render_table(abbr_df, hide_index=True)

        st.markdown("#### Rumus Inti 4 Metode Pencarian")
        f1, f2 = st.columns(2, gap="medium")
        with f1:
            st.markdown("**1. TF-IDF (`ltc.ltc`) + Cosine Similarity**")
            st.latex(r"w_{t,d} = \left(1 + \log_{10}\text{tf}_{t,d}\right)\cdot \log_{10}\!\left(\frac{N}{\text{df}_t}\right)")
            st.latex(r"\text{sim}_{\text{TF-IDF}}(q, d) = \frac{\vec{w}_q \cdot \vec{w}_d}{\|\vec{w}_q\|\,\|\vec{w}_d\|}")

            st.markdown("**2. Okapi BM25 (`k1 = 1,2`; `b = 0,75`)**")
            st.latex(
                r"\text{BM25}(q,d)=\sum_{t \in q} \ln\!\left(1+\frac{N-\text{df}_t+0.5}{\text{df}_t+0.5}\right)\cdot "
                r"\frac{\text{tf}_{t,d}\,(k_1+1)}{\text{tf}_{t,d}+k_1\!\left(1-b+b\frac{|d|}{\text{avgdl}}\right)}"
            )
        with f2:
            st.markdown("**3. Semantic Search (`intfloat/multilingual-e5-small`)**")
            st.latex(r"\cos(q, d) = \frac{\vec{e}_{\text{query}}(q) \cdot \vec{e}_{\text{passage}}(d)}{\|\vec{e}_{\text{query}}(q)\|\,\|\vec{e}_{\text{passage}}(d)\|}")
            st.caption("Karena vektor telah dinormalisasi L2, pencarian cukup memakai perkalian matriks EMB @ q.")

            st.markdown("**4. Hybrid Search — Reciprocal Rank Fusion (`k = 60`)**")
            st.latex(r"\text{RRF}(d) = \sum_{i \in \{\text{BM25}, \text{Semantic}\}} \frac{1}{k + \text{rank}_i(d)}")
            st.caption("Hanya memakai peringkat sehingga skor BM25 (tidak terbatas) dan cosine E5 tidak perlu disamakan skalanya.")

    # -------------------------------------------------------------------------
    # TAB 3: DAFTAR 26 QUERY
    # -------------------------------------------------------------------------
    with tab_queries:
        st.markdown("#### Set A — 15 Query Asli Tugas 2 (Evaluasi Utama)")
        cols_a = [c for c in ["query_id", "query", "jenis", "n_relevan", "kriteria_relevansi"] if c in bundle.queries_a.columns]
        render_table(bundle.queries_a[cols_a], hide_index=True, height=420)

        st.markdown("#### Set B — 11 Query Parafrase (Pengujian Lexical Gap)")
        cols_b = [c for c in ["query_id", "query", "sumber", "query_asal", "n_relevan"] if c in bundle.queries_b.columns]
        render_table(bundle.queries_b[cols_b], hide_index=True, height=340)

    # -------------------------------------------------------------------------
    # TAB 4: STATUS BERKAS & UPLOAD ZIP
    # -------------------------------------------------------------------------
    with tab_files:
        st.markdown("#### Unggah / Perbarui Arsip ZIP (`hasil_tugas3.zip` & `data_tugas3.zip`)")
        st.caption(
            "Berkas hasil_tugas3.zip sudah terpasang di folder output/. Anda dapat mengunggah ulang hasil_tugas3.zip "
            "atau menambahkan data_tugas3.zip (ground truth lengkap + stem_cache.json) langsung di sini."
        )

        uploaded_zips = st.file_uploader(
            "Pilih file ZIP (hasil_tugas3.zip dan/atau data_tugas3.zip)",
            type=["zip"],
            accept_multiple_files=True,
            key="methodology_zip_uploader",
        )
        if uploaded_zips:
            extracted_list: list[str] = []
            for uf in uploaded_zips:
                extracted_list.extend(extract_uploaded_zip(uf.getvalue()))
            clear_all_caches()
            st.success(f"Berhasil mengekstrak {len(extracted_list)} berkas: {', '.join(extracted_list)}")
            st.rerun()

        st.markdown("#### Status Ketersediaan Berkas di Folder Proyek")
        col_f1, col_f2 = st.columns(2, gap="medium")
        with col_f1:
            st.markdown("**Folder `output/` (dari `hasil_tugas3.zip`)**")
            rows_out = [
                {"Berkas": k, "Status": "Tersedia (Aktif)" if v else "Belum ada"}
                for k, v in bundle.file_status["output"].items()
            ]
            render_table(pd.DataFrame(rows_out), hide_index=True)
        with col_f2:
            st.markdown("**Folder `data/` (opsional dari `data_tugas3.zip`)**")
            rows_dat = [
                {"Berkas": k, "Status": "Tersedia (Aktif)" if v else "Opsional / belum ada"}
                for k, v in bundle.file_status["data"].items()
            ]
            render_table(pd.DataFrame(rows_dat), hide_index=True)

        callout(
            f"{svg_icon('info', 16, '#6DA3FF')} <strong>Siap Deploy Streamlit Community Cloud:</strong> Seluruh folder "
            "<code>output/</code> hanya ~1,56 MB (termasuk <code>embeddings_dokumen.npy</code> ~450 KB), sangat ringan untuk "
            "di-commit langsung ke GitHub bersama <code>app.py</code> dan <code>requirements.txt</code>.",
            kind="info",
        )
