"""Halaman 02: Mesin Pencari — Pencarian Interaktif 300 Berita & Adu Metode Side-by-Side.

Menggunakan bobot vektor dokumen resmi penelitian (`output/embeddings_dokumen.npy`,
300 × 384 float32 dari `intfloat/multilingual-e5-small`), korpus 300 berita ANTARA News
(`output/metadata_dokumen.csv`), dan parameter resmi dari `output/info.json`
(`k1=1.2, b=0.75, k_rrf=60`).
"""

from __future__ import annotations

import html
import time

import streamlit as st

from src.config import DEFAULT_PARAMS, METHOD_COLORS, METHOD_DESCRIPTIONS, METHODS
from src.data_loader import (
    ResearchBundle,
    clear_all_caches,
    extract_uploaded_zip,
    get_retrieval_engine,
    get_semantic_encoder,
)
from src.notebook_snapshot import SNAPSHOT_SAMPLE_INTERACTIVE
from src.search_engine import SearchHit, encode_e5_query
from src.styles import (
    method_badge,
    relevance_badge,
    render_hand_drawn_compare_chart,
    render_hand_drawn_search_charts,
    render_writing_notebook_loader,
    svg_icon,
)
from src.text_processing import ClassicPreprocessor
from src.ui_helpers import (
    callout,
    render_button,
    render_glass_hint,
    render_search_hit_card,
    section_header,
)

PRESET_EXAMPLES = [
    ("P4 · Parafrase", "penjara terlalu penuh melebihi daya tampung", "P4"),
    ("P3 · Parafrase", "wartawan berhak atas imbalan ketika tulisannya dipakai pihak lain", "P3"),
    ("Q1 · Asli", "penanganan kebakaran hutan dan lahan", "Q1"),
    ("Q4 · Asli", "over kapasitas lapas", "Q4"),
    ("Q13 · 1 Kata", "sabu", "Q13"),
    ("P7 · Parafrase", "baku tembak tentara melawan kelompok separatis di wilayah timur Indonesia", "P7"),
    ("P2 · Parafrase", "lawatan pemimpin Kairo ke Jakarta", "P2"),
    ("Bebas · Uji", "penjara terlalu penuh", None),
]


def _match_benchmark_query_id(bundle: ResearchBundle, query_text: str) -> str | None:
    norm = " ".join(query_text.strip().lower().split())
    for qid, qtxt in bundle.query_text_map.items():
        if " ".join(str(qtxt).strip().lower().split()) == norm:
            return qid
    return None


def _lookup_precomputed_ranked(
    bundle: ResearchBundle,
    method_name: str,
    qid: str | None,
) -> list[tuple[str, float]]:
    """Ambil ranking resmi hasil notebook dari output/top10_semua_metode.csv."""
    if not qid or bundle.top10_all is None or bundle.top10_all.empty:
        return []
    sub = bundle.top10_all[
        (bundle.top10_all["metode"] == method_name) & (bundle.top10_all["query_id"] == qid)
    ].sort_values("peringkat")
    return [(str(r.doc_id), float(r.skor)) for r in sub.itertuples(index=False)]


def _render_query_transparency(
    query: str,
    preprocessor: ClassicPreprocessor,
    matched_qid: str | None,
    using_exact_weights: bool,
) -> None:
    steps = preprocessor.inspect_steps(query)
    final_terms = steps["final_terms"]
    expanded = steps["expanded_abbrev"]
    tokens_html = (
        "".join(f'<span class="tki-token">{html.escape(t)}</span>' for t in final_terms)
        if final_terms
        else '<span style="color:#7a1f16;font-size:0.86rem;font-weight:600;">Tidak ada term tersisa setelah stopword removal (TF-IDF/BM25 mengembalikan 0 dokumen).</span>'
    )
    abbrev_note = (
        f" (ekspansi singkatan: <code>{' '.join(expanded)}</code>)"
        if expanded != steps["raw_tokens"]
        else ""
    )
    gt_badge = (
        f'<span class="tki-rel-pill tki-rel-yes">'
        f'{svg_icon("check-circle", 12, "#1a4722")} Query Uji {html.escape(matched_qid)}</span>'
        if matched_qid
        else '<span class="tki-rel-pill tki-rel-unknown">Query Bebas</span>'
    )
    model_badge = (
        '<span class="tki-doc-chip">Bobot E5 · 300×384 Aktif</span>'
        if using_exact_weights
        else ""
    )

    st.markdown(
        f"""
        <div class="tki-card" style="padding:0.95rem 1.2rem;border-left:4px solid #8c5222;">
            <div style="display:flex;flex-wrap:wrap;justify-content:space-between;align-items:center;gap:0.5rem;margin-bottom:0.55rem;">
                <span style="font-family:var(--hand);font-weight:700;font-size:1.08rem;color:#221b15;display:inline-flex;align-items:center;gap:0.45rem;">
                    {svg_icon("sliders", 16, "#6e3d1e")} Catatan Pemrosesan Query (Di Balik Layar)
                </span>
                <div style="display:flex;flex-wrap:wrap;gap:0.4rem;align-items:center;">
                    {model_badge}
                    {gt_badge}
                </div>
            </div>
            <div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(260px,1fr));gap:0.9rem;padding-top:0.5rem;border-top:1px dashed rgba(61,49,39,0.32);">
                <div>
                    <div style="font-family:var(--hand-body);font-size:0.88rem;color:#5c4d40;">
                        Jalur Klasik (TF-IDF &amp; BM25){abbrev_note}
                    </div>
                    <div class="tki-token-wrap">{tokens_html}</div>
                </div>
                <div>
                    <div style="font-family:var(--hand-body);font-size:0.88rem;color:#5c4d40;">
                        Jalur Semantic Search (Input Asimetris E5)
                    </div>
                    <div style="margin-top:0.35rem;font-family:var(--mono);font-size:0.8rem;background:#e3edf5;border:1.3px solid #47739e;color:#173352;padding:0.38rem 0.65rem;border-radius:6px;overflow-wrap:anywhere;">
                        query: {html.escape(query.strip())}
                    </div>
                </div>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )


def _render_snapshot_preview_mode(bundle: ResearchBundle) -> None:
    callout(
        "<strong>Mode Pratinjau:</strong> Berkas korpus 300 berita (<code>output/metadata_dokumen.csv</code> &amp; "
        "<code>output/embeddings_dokumen.npy</code>) belum terpasang. Unggah <code>hasil_tugas3.zip</code> di bawah ini "
        "untuk mengaktifkan pencarian langsung ke seluruh 300 berita.",
        kind="info",
        icon="upload",
    )

    with st.expander("Aktifkan Pencarian Langsung — Unggah hasil_tugas3.zip / data_tugas3.zip", expanded=False):
        uploaded = st.file_uploader(
            "Pilih hasil_tugas3.zip dan/atau data_tugas3.zip",
            type=["zip"],
            accept_multiple_files=True,
            key="search_lab_zip_uploader",
        )
        if uploaded:
            extracted_all: list[str] = []
            for f in uploaded:
                extracted_all.extend(extract_uploaded_zip(f.getvalue()))
            clear_all_caches()
            st.success(f"Berhasil memasang {len(extracted_all)} berkas: {', '.join(extracted_all)}")
            st.rerun()

    sample = SNAPSHOT_SAMPLE_INTERACTIVE
    st.markdown(f'#### Pratinjau Cell 31 Notebook: `"{sample["query"]}"`')
    for item in sample["hits"]:
        hit = SearchHit(
            rank=item["rank"],
            doc_id=item["doc_id"],
            score=item["score"],
            title=item["title"],
            category=item["category"],
            publish_date="",
            url=item["url"],
            snippet=item["snippet"],
            snippet_mode="semantic_paragraph",
            is_relevant=None,
        )
        render_search_hit_card(hit, "Semantic")


def render_search_lab(bundle: ResearchBundle) -> None:
    section_header(
        "Mesin Pencari Arsip Berita & Adu Metode",
        icon="search",
        subtitle="Menggunakan bobot vektor dokumen penelitian (`embeddings_dokumen.npy`, 300×384) bersama indeks TF-IDF, BM25, dan Hybrid RRF pada 300 berita ANTARA News.",
    )

    if not bundle.is_live_corpus:
        _render_snapshot_preview_mode(bundle)
        return

    # Fast-path: hanya bangun indeks leksikal Sastrawi saat diperlukan (query bebas / parameter non-standar)
    corpus_sig = f"{len(bundle.docs_df)}_{bundle.has_embeddings}_{bundle.file_status['data'].get('stem_cache.json', False)}"
    research_k1 = float(bundle.info.get("k1", DEFAULT_PARAMS["k1"]))
    research_b = float(bundle.info.get("b", DEFAULT_PARAMS["b"]))
    research_k_rrf = int(bundle.info.get("k_rrf", DEFAULT_PARAMS["k_rrf"]))

    # Sinkronisasi state tombol preset sebelum text_input dirender
    if "_pending_query" in st.session_state:
        st.session_state["search_query_box"] = st.session_state.pop("_pending_query")
    if "search_query_box" not in st.session_state:
        st.session_state["search_query_box"] = "penjara terlalu penuh melebihi daya tampung"
    if "search_view_mode_state" not in st.session_state:
        st.session_state["search_view_mode_state"] = "list"  # "list" | "compare"

    render_glass_hint(
        "Coba pilih contoh <strong>Parafrase (P3 / P4)</strong> lalu ganti tampilan ke <strong>Adu Metode</strong> "
        "untuk melihat langsung bagaimana Semantic &amp; Hybrid menjembatani kata kunci yang berbeda."
    )

    # Baris 1: Input Query + View Switcher ala The Shelf / A List (target sentuh >= 44px)
    q_col, sw_col1, sw_col2 = st.columns([3.2, 0.95, 1.05], gap="small")
    with q_col:
        query_input = st.text_input(
            "Masukkan kata kunci atau kalimat pertanyaan (Bahasa Indonesia)",
            placeholder="Contoh: penjara terlalu penuh, atau penanganan karhutla...",
            key="search_query_box",
        )
    with sw_col1:
        st.markdown('<div style="height:26px;"></div>', unsafe_allow_html=True)
        is_list_mode = st.session_state["search_view_mode_state"] == "list"
        if render_button(
            "Daftar Editorial",
            key="mode_btn_list",
            type="primary" if is_list_mode else "secondary",
            help="Tampilan mendalam 1 metode lengkap dengan cuplikan paragraf terbaik",
        ):
            st.session_state["search_view_mode_state"] = "list"
            st.rerun()
    with sw_col2:
        st.markdown('<div style="height:26px;"></div>', unsafe_allow_html=True)
        is_cmp_mode = st.session_state["search_view_mode_state"] == "compare"
        if render_button(
            "Adu Metode",
            key="mode_btn_compare",
            type="primary" if is_cmp_mode else "secondary",
            help="Bandingkan peringkat 2–4 metode berdampingan (side-by-side)",
        ):
            st.session_state["search_view_mode_state"] = "compare"
            st.rerun()

    # Quick-pick preset chips
    st.markdown(
        '<div style="font-family:var(--hand);font-size:1rem;font-weight:700;color:#4b3e33;margin:0.3rem 0 0.4rem 0;">'
        'Catatan Contoh Query Cepat (Klik untuk Menguji):</div>',
        unsafe_allow_html=True,
    )
    chip_cols = st.columns(4, gap="small")
    for idx, (label, q_text, _qid) in enumerate(PRESET_EXAMPLES):
        with chip_cols[idx % 4]:
            if render_button(label, key=f"preset_q_{idx}", help=q_text):
                st.session_state["_pending_query"] = q_text
                st.rerun()

    # Baris kontrol metode, Top-K, dan kategori
    view_mode = st.session_state["search_view_mode_state"]
    c1, c2, c3 = st.columns([1.9, 1.05, 1.05], gap="medium")
    with c1:
        if view_mode == "list":
            selected_method = st.selectbox(
                "Metode Pencarian",
                ["Hybrid (RRF)", "Semantic", "BM25", "TF-IDF"],
                index=0,
                help="Hybrid (RRF) menggabungkan BM25 + Semantic. Semantic unggul di parafrase; BM25 unggul di kata kunci persis.",
            )
            compare_methods = [selected_method]
        else:
            compare_methods = st.multiselect(
                "Pilih 2–4 metode untuk diadu berdampingan",
                METHODS,
                default=["BM25", "Semantic", "Hybrid (RRF)"],
            )
            selected_method = compare_methods[0] if compare_methods else "Hybrid (RRF)"
    with c2:
        top_k = st.slider("Jumlah hasil (Top-K)", min_value=5, max_value=20, value=5, step=1)
    with c3:
        category_filter = st.selectbox("Filter Kategori", ["Semua", "Politik", "Hukum"])

    with st.expander("Pengaturan Lanjutan (Parameter BM25, RRF & Cuplikan Semantik)", expanded=False):
        p1, p2, p3, p4 = st.columns(4, gap="medium")
        with p1:
            k_rrf = st.select_slider(
                "Konstanta k RRF",
                options=[10, 30, 60, 100],
                value=research_k_rrf if research_k_rrf in (10, 30, 60, 100) else 60,
            )
        with p2:
            k1_val = st.slider("BM25 k1 (saturasi TF)", 0.4, 2.4, research_k1, 0.1)
        with p3:
            b_val = st.slider("BM25 b (normalisasi panjang)", 0.0, 1.0, research_b, 0.05)
        with p4:
            use_sem_snippets = st.checkbox(
                "Cuplikan paragraf E5 (Cell 31)",
                value=False,
                help="Aktifkan untuk menghitung cosine setiap paragraf Top-K memakai encoder E5 (lebih detail, sedikit lebih lambat di CPU).",
            )
        st.caption(
            f"Nilai resmi dari output/info.json: k1 = {research_k1} · b = {research_b} · k RRF = {research_k_rrf}."
        )

    clean_q = query_input.strip()
    if not clean_q:
        callout(
            "Ketik query pencarian atau klik salah satu contoh query di atas untuk memulai pencarian di 300 berita ANTARA News.",
            kind="info",
        )
        return

    matched_qid = _match_benchmark_query_id(bundle, clean_q)
    relevant_set = bundle.relevance_map.get(matched_qid) if matched_qid and bundle.has_ground_truth else None
    is_default_params = (
        abs(k1_val - research_k1) < 1e-6
        and abs(b_val - research_b) < 1e-6
        and int(k_rrf) == research_k_rrf
    )
    can_use_instant_precomputed = (
        matched_qid is not None
        and bundle.top10_all is not None
        and is_default_params
        and top_k <= 10
        and category_filter == "Semua"
        and not use_sem_snippets
    )

    # Animasi pena sedang menulis di buku sembari memuat indeks / encoder E5 & mencari hasil
    writing_slot = st.empty()
    search_sig = (
        f"{clean_q}|{view_mode}|{','.join(compare_methods)}|"
        f"{category_filter}|{top_k}|{k1_val:.2f}|{b_val:.2f}|{k_rrf}|{use_sem_snippets}"
    )
    is_fresh_search = st.session_state.get("_last_search_sig") != search_sig
    t_anim_start = time.perf_counter()
    method_desc_label = selected_method if view_mode == "list" else " · ".join(compare_methods)
    writing_slot.markdown(
        render_writing_notebook_loader(clean_q, method_desc_label or "Hybrid (RRF)"),
        unsafe_allow_html=True,
    )

    if can_use_instant_precomputed:
        engine = None
        preproc_for_view = ClassicPreprocessor()
    else:
        engine = get_retrieval_engine(corpus_sig)
        if engine is None:
            writing_slot.empty()
            _render_snapshot_preview_mode(bundle)
            return
        preproc_for_view = engine.preprocessor

    # Muat encoder Semantic E5 hanya jika query bebas atau cuplikan paragraf E5 diaktifkan
    needs_semantic = any(m in ("Semantic", "Hybrid (RRF)") for m in compare_methods)
    query_vec = None
    encoder = None
    semantic_err = None
    used_precomputed_fallback = can_use_instant_precomputed

    if not can_use_instant_precomputed and (needs_semantic or (use_sem_snippets and bundle.has_embeddings)):
        if not bundle.has_embeddings and needs_semantic:
            semantic_err = "Berkas `output/embeddings_dokumen.npy` belum tersedia."
        else:
            encoder, _device, load_err = get_semantic_encoder()
            if load_err:
                if matched_qid and bundle.top10_all is not None:
                    used_precomputed_fallback = True
                elif needs_semantic:
                    semantic_err = (
                        f"Encoder query `intfloat/multilingual-e5-small` belum terpasang di lingkungan lokal ({load_err}). "
                        "Jalankan `pip install -r requirements.txt` (otomatis di Streamlit Cloud) untuk Semantic/Hybrid query bebas. "
                        "Seluruh 26 query penelitian (Q1–Q15, P1–P11) tetap dapat ditelusuri langsung memakai hasil resmi notebook."
                    )
            elif encoder is not None:
                query_vec = encode_e5_query(encoder, clean_q)

    if not compare_methods:
        writing_slot.empty()
        st.warning("Pilih minimal satu metode pencarian untuk menampilkan hasil.")
        return

    docs_lookup_fast = {
        str(r["doc_id"]): r for r in bundle.docs_df.to_dict(orient="records")
    }

    def run_single_method(method_name: str):
        t0 = time.perf_counter()
        bm25_ranks = None
        sem_ranks = None
        source_note = "live"

        if can_use_instant_precomputed:
            ranked = _lookup_precomputed_ranked(bundle, method_name, matched_qid)
            elapsed_ms = (time.perf_counter() - t0) * 1000.0
            hits: list[SearchHit] = []
            for doc_id, score in ranked[:top_k]:
                row = docs_lookup_fast.get(doc_id, {})
                body = str(row.get("isi_bersih", "") or row.get("content", ""))
                paras = [p.strip() for p in body.split("\n") if len(p.split()) >= 5]
                snip = paras[0] if paras else body[:310]
                if len(snip) > 310:
                    snip = snip[:310].rsplit(" ", 1)[0] + " ..."
                hits.append(
                    SearchHit(
                        rank=len(hits) + 1,
                        doc_id=doc_id,
                        score=float(score),
                        title=str(row.get("title", "")),
                        category=str(row.get("category", "")),
                        publish_date=str(row.get("publish_date", ""))[:10],
                        url=str(row.get("url", "")),
                        snippet=snip,
                        snippet_mode="lead_paragraph",
                        is_relevant=(doc_id in relevant_set) if relevant_set is not None else None,
                    )
                )
            return hits, len(ranked), elapsed_ms, "precomputed_top10"

        if method_name in ("Semantic", "Hybrid (RRF)") and query_vec is None:
            ranked = _lookup_precomputed_ranked(bundle, method_name, matched_qid)
            source_note = "precomputed_top10"
        elif (
            method_name in ("TF-IDF", "BM25")
            and not engine.preprocessor.sastrawi_available
            and matched_qid
            and is_default_params
            and top_k <= 10
            and category_filter == "Semua"
        ):
            precomp = _lookup_precomputed_ranked(bundle, method_name, matched_qid)
            if precomp:
                ranked = precomp
                source_note = "precomputed_top10"
            else:
                ranked = (
                    engine.search_tfidf(clean_q)
                    if method_name == "TF-IDF"
                    else engine.search_bm25(clean_q, k1=k1_val, b=b_val)
                )
        elif method_name == "TF-IDF":
            ranked = engine.search_tfidf(clean_q)
        elif method_name == "BM25":
            ranked = engine.search_bm25(clean_q, k1=k1_val, b=b_val)
        elif method_name == "Semantic":
            ranked = engine.search_semantic(clean_q, query_vec)
        else:
            ranked, bm25_ranks, sem_ranks = engine.search_hybrid(
                clean_q, query_vec, k_rrf=k_rrf, k1=k1_val, b=b_val
            )

        elapsed_ms = (time.perf_counter() - t0) * 1000.0
        hits = engine.format_hits(
            ranked=ranked,
            query=clean_q,
            top_k=top_k,
            category_filter=category_filter,
            relevant_set=relevant_set,
            query_vector=query_vec if use_sem_snippets else None,
            encoder=encoder if use_sem_snippets else None,
            bm25_ranks=bm25_ranks,
            semantic_ranks=sem_ranks,
        )
        return hits, len(ranked), elapsed_ms, source_note

    # TAMPILAN 1: Daftar Editorial (Single Method)
    if view_mode == "list":
        hits, total_matched, elapsed_ms, source_note = run_single_method(selected_method)
        if is_fresh_search:
            rem_s = 0.60 - (time.perf_counter() - t_anim_start)
            if rem_s > 0:
                time.sleep(rem_s)
            st.session_state["_last_search_sig"] = search_sig
        writing_slot.empty()

        _render_query_transparency(clean_q, preproc_for_view, matched_qid, bundle.has_embeddings)
        if semantic_err:
            callout(f"<strong>Info Encoder Semantic:</strong> {html.escape(semantic_err)}", kind="warn")
        elif used_precomputed_fallback and needs_semantic:
            callout(
                f"<strong>Replikasi Bobot Resmi Penelitian ({html.escape(matched_qid)}):</strong> "
                "Peringkat &amp; skor diambil langsung dari <code>output/top10_semua_metode.csv</code> dengan cuplikan penuh dari "
                "<code>output/metadata_dokumen.csv</code>. Saat berjalan di Streamlit Cloud (<code>sentence-transformers</code> terpasang), "
                "query bebas apa pun akan di-encode langsung terhadap <code>output/embeddings_dokumen.npy</code> (300×384).",
                kind="info",
            )

        desc = METHOD_DESCRIPTIONS[selected_method]
        src_pill = (
            '<span class="tki-doc-chip">Top-10 Resmi Notebook</span>'
            if source_note == "precomputed_top10"
            else '<span class="tki-doc-chip">Live 300 Dokumen</span>'
        )

        st.markdown(
            f"""
            <div style="display:flex;flex-wrap:wrap;justify-content:space-between;align-items:center;gap:0.6rem;margin:0.55rem 0 0.6rem 0;">
                <div style="display:flex;flex-wrap:wrap;align-items:center;gap:0.55rem;">
                    {method_badge(selected_method)}
                    {src_pill}
                    <span style="font-family:var(--hand-body);font-size:0.95rem;color:#3d3127;">
                        Menampilkan <strong>{len(hits)}</strong> dari <strong>{total_matched}</strong> kandidat ({elapsed_ms:.1f} ms)
                    </span>
                </div>
                <span style="font-family:var(--hand-body);font-size:0.88rem;color:#5c4d40;">{html.escape(desc["score_note"])}</span>
            </div>
            """,
            unsafe_allow_html=True,
        )

        if not hits:
            callout(
                f"<strong>Tidak ada berita yang cocok pada metode {html.escape(selected_method)}.</strong> "
                "Coba pilih metode lain (misalnya <strong>Hybrid (RRF)</strong> atau <strong>BM25</strong>) atau ubah filter kategori.",
                kind="warn",
            )
            return

        st.markdown(render_hand_drawn_search_charts(hits, selected_method), unsafe_allow_html=True)

        if relevant_set is not None:
            hit_rel = sum(1 for h in hits if h.is_relevant)
            st.caption(f"Kecocokan terhadap Ground Truth {matched_qid}: {hit_rel}/{len(hits)} relevan di Top-{len(hits)}.")

        for hit in hits:
            render_search_hit_card(hit, selected_method)

    # TAMPILAN 2: Adu Metode (Side-by-Side)
    else:
        results_by_method: dict[str, tuple[list[SearchHit], int, float, str]] = {}
        for m in compare_methods:
            results_by_method[m] = run_single_method(m)

        if is_fresh_search:
            rem_s = 0.60 - (time.perf_counter() - t_anim_start)
            if rem_s > 0:
                time.sleep(rem_s)
            st.session_state["_last_search_sig"] = search_sig
        writing_slot.empty()

        _render_query_transparency(clean_q, preproc_for_view, matched_qid, bundle.has_embeddings)
        if semantic_err:
            callout(f"<strong>Info Encoder Semantic:</strong> {html.escape(semantic_err)}", kind="warn")
        elif used_precomputed_fallback and needs_semantic:
            callout(
                f"<strong>Replikasi Bobot Resmi Penelitian ({html.escape(matched_qid)}):</strong> "
                "Peringkat &amp; skor diambil langsung dari <code>output/top10_semua_metode.csv</code> dengan cuplikan penuh dari "
                "<code>output/metadata_dokumen.csv</code>. Saat berjalan di Streamlit Cloud (<code>sentence-transformers</code> terpasang), "
                "query bebas apa pun akan di-encode langsung terhadap <code>output/embeddings_dokumen.npy</code> (300×384).",
                kind="info",
            )

        cmp_summary: list[tuple[str, int, int, float]] = []
        for m in compare_methods:
            m_hits, _tot, m_ms, _src = results_by_method[m]
            rel_n = sum(1 for h in m_hits if h.is_relevant) if relevant_set is not None else -1
            cmp_summary.append((m, len(m_hits), rel_n, m_ms))
        st.markdown(render_hand_drawn_compare_chart(cmp_summary), unsafe_allow_html=True)

        if "BM25" in results_by_method and "Semantic" in results_by_method:
            set_b = {h.doc_id for h in results_by_method["BM25"][0]}
            set_s = {h.doc_id for h in results_by_method["Semantic"][0]}
            if set_b or set_s:
                overlap_n = len(set_b & set_s)
                callout(
                    f"<strong>Irisan Top-{top_k} BM25 &cap; Semantic:</strong> <strong>{overlap_n} dari {top_k} dokumen</strong> "
                    "muncul di kedua daftar. Semakin kecil irisannya, semakin berbeda kandidat yang ditangkap pencarian "
                    "kata kunci dibanding pencarian makna — di sinilah Hybrid RRF menjembatani keduanya.",
                    kind="info",
                    icon="git-merge",
                )

        cols = st.columns(len(compare_methods), gap="medium")
        for col, m in zip(cols, compare_methods):
            hits, total_m, ms, _src = results_by_method[m]
            with col:
                rel_summary = ""
                if relevant_set is not None and hits:
                    n_rel = sum(1 for h in hits if h.is_relevant)
                    rel_summary = f" · <strong style='color:#1a4722;'>{n_rel}/{len(hits)} relevan</strong>"
                st.markdown(
                    f"""
                    <div style="margin-bottom:0.7rem;padding-bottom:0.45rem;border-bottom:2px solid #3d3127;">
                        {method_badge(m)}
                        <div style="font-family:var(--hand-body);font-size:0.86rem;color:#5c4d40;margin-top:0.3rem;">
                            {total_m} kandidat &middot; {ms:.1f} ms{rel_summary}
                        </div>
                    </div>
                    """,
                    unsafe_allow_html=True,
                )
                if not hits:
                    st.info("Tidak ada kecocokan untuk metode ini.")
                else:
                    for h in hits:
                        title_link = (
                            f'<a href="{html.escape(h.url)}" target="_blank" rel="noopener noreferrer" '
                            f'style="color:#221b15;text-decoration:none;font-weight:700;font-family:var(--hand);font-size:1rem;">{html.escape(h.title)}</a>'
                            if h.url
                            else f"<strong style='color:#221b15;'>{html.escape(h.title)}</strong>"
                        )
                        st.markdown(
                            f"""
                            <div class="tki-cmp-item" style="border-left:4px solid #8c5222;">
                                <div style="display:flex;justify-content:space-between;align-items:center;gap:0.35rem;margin-bottom:0.25rem;">
                                    <span style="font-family:var(--mono);font-weight:600;color:#6e3d1e;">#{h.rank:02d} &middot; {html.escape(h.doc_id)}</span>
                                    <span style="font-family:var(--mono);font-size:0.74rem;color:#4b3e33;">{h.score:.4f}</span>
                                </div>
                                <div style="margin-bottom:0.35rem;line-height:1.35;">{title_link}</div>
                                <div style="font-size:0.79rem;color:#4b3e33;margin-bottom:0.4rem;">{html.escape(h.snippet[:145])}{'…' if len(h.snippet) > 145 else ''}</div>
                                <div style="display:flex;flex-wrap:wrap;gap:0.32rem;align-items:center;">
                                    <span class="tki-cat-chip">{html.escape(h.category)}</span>
                                    {relevance_badge(h.is_relevant)}
                                </div>
                            </div>
                            """,
                            unsafe_allow_html=True,
                        )
