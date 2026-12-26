"""Design System CSS — Quiet Editorial Study (adaptasi https://library.jjangik.kr/ + UI/UX Pro Max).

Menghadirkan atmosfer ruang arsip obsidian hangat (#0b0a09), tinta gading tunggal (#f1ece2)
dengan hierarki opasitas terkalibrasi WCAG AA (>= 4.5:1), aksen kuningan (#c2a25e), pil kaca
buram (blur 8px), garis arsitektural 1px, metafora rak buku & kartu arsip kertas katun, serta
ikon SVG vektor konsisten (nol emoji).
"""

from __future__ import annotations

import html
import streamlit as st

from src.config import METHOD_COLORS, METHOD_INK_COLORS

# Inline SVG library (stroke-width 1.75 + ikon khas shelf-view / list-view dari library.jjangik.kr)
_SVG_PATHS: dict[str, str] = {
    "home": '<path d="M3 10.5 12 3l9 7.5"/><path d="M5 9.5V20a1 1 0 0 0 1 1h12a1 1 0 0 0 1-1V9.5"/><path d="M9 21v-6h6v6"/>',
    "search": '<circle cx="11" cy="11" r="7.5"/><path d="m20 20-3.8-3.8"/>',
    "bar-chart": '<path d="M4 20h16"/><rect x="6" y="11" width="3" height="6" rx="0.5"/><rect x="10.5" y="7" width="3" height="10" rx="0.5"/><rect x="15" y="4" width="3" height="13" rx="0.5"/>',
    "microscope": '<path d="M6 18h8"/><path d="M3 22h18"/><path d="M14 22a7 7 0 1 0 0-14h-1"/><path d="M9 14h2"/><path d="M9 12a2 2 0 0 1-2-2V6h6v4a2 2 0 0 1-2 2Z"/><path d="M12 6V3a1 1 0 0 0-1-1H9a1 1 0 0 0-1 1v3"/>',
    "database": '<ellipse cx="12" cy="5" rx="8" ry="3"/><path d="M4 5v14c0 1.66 3.58 3 8 3s8-1.34 8-3V5"/><path d="M4 12c0 1.66 3.58 3 8 3s8-1.34 8-3"/>',
    "sparkles": '<path d="M12 3l1.9 5.1L19 10l-5.1 1.9L12 17l-1.9-5.1L5 10l5.1-1.9L12 3z"/>',
    "layers": '<polygon points="12 2 2 7 12 12 22 7 12 2"/><polyline points="2 12 12 17 22 12"/><polyline points="2 17 12 22 22 17"/>',
    "check-circle": '<circle cx="12" cy="12" r="9"/><path d="m9 12 2 2 4-4"/>',
    "x-circle": '<circle cx="12" cy="12" r="9"/><path d="m15 9-6 6"/><path d="m9 9 6 6"/>',
    "alert-triangle": '<path d="M10.29 3.86 1.82 18a2 2 0 0 0 1.71 3h16.94a2 2 0 0 0 1.71-3L13.71 3.86a2 2 0 0 0-3.42 0z"/><line x1="12" y1="9" x2="12" y2="13"/><line x1="12" y1="17" x2="12.01" y2="17"/>',
    "info": '<circle cx="12" cy="12" r="9"/><line x1="12" y1="16" x2="12" y2="12"/><line x1="12" y1="8" x2="12.01" y2="8"/>',
    "external-link": '<path d="M15 3h6v6"/><path d="M10 14 21 3"/><path d="M18 13v6a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V8a2 2 0 0 1 2-2h6"/>',
    "cpu": '<rect x="5" y="5" width="14" height="14" rx="2"/><rect x="9" y="9" width="6" height="6"/><path d="M9 2v3M15 2v3M9 19v3M15 19v3M2 9h3M2 15h3M19 9h3M19 15h3"/>',
    "book-open": '<path d="M2 5.5A2.5 2.5 0 0 1 4.5 3H10a2 2 0 0 1 2 2v16a2 2 0 0 0-2-2H4.5A2.5 2.5 0 0 1 2 16.5Z"/><path d="M22 5.5A2.5 2.5 0 0 0 19.5 3H14a2 2 0 0 0-2 2v16a2 2 0 0 1 2-2h5.5a2.5 2.5 0 0 0 2.5-2.5Z"/>',
    "sliders": '<line x1="4" y1="21" x2="4" y2="14"/><line x1="4" y1="10" x2="4" y2="3"/><line x1="12" y1="21" x2="12" y2="12"/><line x1="12" y1="8" x2="12" y2="3"/><line x1="20" y1="21" x2="20" y2="16"/><line x1="20" y1="12" x2="20" y2="3"/><line x1="2" y1="14" x2="6" y2="14"/><line x1="10" y1="8" x2="14" y2="8"/><line x1="18" y1="16" x2="22" y2="16"/>',
    "upload": '<path d="M21 15v4a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2v-4"/><polyline points="17 8 12 3 7 8"/><line x1="12" y1="3" x2="12" y2="15"/>',
    "git-merge": '<circle cx="18" cy="18" r="3"/><circle cx="6" cy="6" r="3"/><path d="M6 21V9a9 9 0 0 0 9 9"/>',
    "file-text": '<path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8z"/><polyline points="14 2 14 8 20 8"/><line x1="8" y1="13" x2="16" y2="13"/><line x1="8" y1="17" x2="13" y2="17"/>',
    "scale": '<path d="M12 3v18"/><path d="M5 7h14"/><path d="m7 7-3 7h6z"/><path d="m17 7-3 7h6z"/><path d="M8 21h8"/>',
    # Ikon khas Interaction Library (solid rounded bars)
    "shelf-view": '<rect x="4" y="6.5" width="4" height="13.5" rx="1" fill="currentColor" stroke="none"/><rect x="10" y="4" width="4" height="16" rx="1" fill="currentColor" stroke="none"/><rect x="16" y="8" width="4" height="12" rx="1" fill="currentColor" stroke="none"/>',
    "list-view": '<rect x="4" y="5" width="16" height="3.2" rx="1" fill="currentColor" stroke="none"/><rect x="4" y="10.4" width="16" height="3.2" rx="1" fill="currentColor" stroke="none"/><rect x="4" y="15.8" width="16" height="3.2" rx="1" fill="currentColor" stroke="none"/>',
}


def svg_icon(name: str, size: int = 18, color: str = "currentColor", aria_label: str | None = None) -> str:
    """Render ikon SVG vektor inline konsisten tanpa emoji."""
    inner = _SVG_PATHS.get(name, _SVG_PATHS["info"])
    a11y = f'role="img" aria-label="{html.escape(aria_label)}"' if aria_label else 'aria-hidden="true"'
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{size}" height="{size}" '
        f'viewBox="0 0 24 24" fill="none" stroke="{color}" stroke-width="1.75" '
        f'stroke-linecap="round" stroke-linejoin="round" {a11y} '
        f'style="vertical-align:-0.2em;flex-shrink:0;">{inner}</svg>'
    )


def method_badge(method: str) -> str:
    """Pil metode pencarian bergaya cat air / tinta buku dengan kontras >= 7:1 di kertas krem."""
    palette = {
        "TF-IDF": ("#5c6b7a", "#e4ebf0", "#1e2d3b"),
        "BM25": ("#9c5d26", "#f2dfc9", "#4a280d"),
        "Semantic": ("#3a6691", "#dce8f4", "#15324f"),
        "Hybrid (RRF)": ("#b55d1c", "#f6deca", "#522508"),
    }
    dot, bg, ink = palette.get(method, ("#6e5f52", "#ede4d3", "#221b15"))
    return (
        f'<span class="tki-badge" style="border-color:{dot};color:{ink};'
        f'background:{bg};">'
        f'<span class="tki-dot" style="background:{dot};"></span>'
        f'{html.escape(method)}</span>'
    )


def relevance_badge(is_rel: bool | None) -> str:
    """Dual-encoded relevance pill bergaya stempel tinta buku di atas kertas krem."""
    if is_rel is None:
        return (
            f'<span class="tki-rel-pill tki-rel-unknown">'
            f'{svg_icon("info", 13, "#4b3e33")} Query Bebas</span>'
        )
    if is_rel:
        return (
            f'<span class="tki-rel-pill tki-rel-yes">'
            f'{svg_icon("check-circle", 13, "#1a4722")} Relevan (GT)</span>'
        )
    return (
        f'<span class="tki-rel-pill tki-rel-no">'
        f'{svg_icon("x-circle", 13, "#7a1f16")} Di Luar GT</span>'
    )


def inject_design_system_css() -> None:
    """Inject stylesheet Quiet Editorial Study berbasis design.md + UI/UX Pro Max."""
    st.markdown(
        """
        <style>
        @import url('https://cdn.jsdelivr.net/gh/orioncactus/pretendard@v1.3.9/dist/web/variable/pretendardvariable-dynamic-subset.min.css');
        @import url('https://fonts.googleapis.com/css2?family=Fira+Code:wght@400;500;600&family=Plus+Jakarta+Sans:wght@300;400;500;600;700&display=swap');

        :root {
            /* Palette: Warm Obsidian & Parchment Ivory (from design.md) */
            --bg-canvas: #0b0a09;
            --bg-stage: #0d0b0a;
            --bg-elevated: #141210;
            --bg-elevated-2: #1c1916;
            --bg-glass: rgba(12, 12, 14, 0.72);
            --bg-rug: #242327;
            --bg-walnut: #2e241b;
            --bg-walnut-deep: #1a120b;

            /* Warm Ivory Ink Scale */
            --ink: 241, 236, 226;
            --fg: #f1ece2;
            --fg-body: rgba(241, 236, 226, 0.88);
            --fg-secondary: rgba(241, 236, 226, 0.74);
            --fg-muted: rgba(241, 236, 226, 0.56);
            --fg-on-light: #161412;

            /* Architectural Accents */
            --accent-brass: #c2a25e;
            --accent-ochre: #a98a5a;
            --accent-parchment: #c9b68f;
            --accent-lamp: #ffc994;
            --accent-dado: #3d4a47;
            --border-hairline: rgba(241, 236, 226, 0.14);
            --border-strong: rgba(241, 236, 226, 0.28);
            --border-tether: rgba(241, 236, 226, 0.58);

            /* Research Method Dark-Calibrated Palette */
            --method-tfidf: #A8B3BE;
            --method-bm25: #C9B68F;
            --method-semantic: #6DA3FF;
            --method-hybrid: #F09A49;

            /* Typography & Motion */
            --sans: "Pretendard Variable", "Plus Jakarta Sans", -apple-system, BlinkMacSystemFont, "Helvetica Neue", sans-serif;
            --mono: "Fira Code", ui-monospace, SFMono-Regular, Menlo, monospace;
            --out: cubic-bezier(0.33, 1, 0.68, 1);
            --in-out: cubic-bezier(0.65, 0, 0.35, 1);
        }

        html, body, [class*="css"] {
            font-family: var(--sans);
            color: var(--fg);
            -webkit-font-smoothing: antialiased;
        }

        /* Ruang Baca Obsidian + Pendar Lampu Gantung Hangat + Vignette Halus */
        .stApp {
            background-color: var(--bg-canvas);
            background-image:
                radial-gradient(65% 42% at 50% 0%, rgba(255, 201, 148, 0.11) 0%, rgba(194, 162, 94, 0.04) 45%, rgba(11, 10, 9, 0) 78%),
                radial-gradient(45% 40% at 88% 12%, rgba(143, 176, 238, 0.06) 0%, rgba(11, 10, 9, 0) 70%),
                radial-gradient(120% 90% at 50% 45%, rgba(0, 0, 0, 0) 50%, rgba(0, 0, 0, 0.48) 100%);
            background-attachment: fixed;
        }

        /* Subtle non-blocking film grain overlay (terinspirasi .grain di library.jjangik.kr) */
        .stApp::before {
            content: "";
            position: fixed;
            inset: 0;
            pointer-events: none;
            z-index: 0;
            opacity: 0.035;
            background-image: url("data:image/svg+xml,%3Csvg viewBox='0 0 180 180' xmlns='http://www.w3.org/2000/svg'%3E%3Cfilter id='n'%3E%3CfeTurbulence type='fractalNoise' baseFrequency='0.85' numOctaves='2' stitchTiles='stitch'/%3E%3C/filter%3E%3Crect width='100%25' height='100%25' filter='url(%23n)'/%3E%3C/svg%3E");
        }

        /* Main editorial container */
        .block-container {
            padding-top: 1.35rem !important;
            padding-bottom: 3.5rem !important;
            max-width: 1200px !important;
            position: relative;
            z-index: 1;
        }

        /* Hide default Streamlit header chrome decoration while keeping sidebar toggle reachable */
        header[data-testid="stHeader"] {
            background: rgba(11, 10, 9, 0.72) !important;
            backdrop-filter: blur(8px);
            border-bottom: 1px solid rgba(241, 236, 226, 0.08);
        }

        /* Sidebar utility drawer styling */
        section[data-testid="stSidebar"] {
            background: linear-gradient(180deg, #12100e 0%, #0d0b0a 100%) !important;
            border-right: 1px solid var(--border-hairline);
        }
        section[data-testid="stSidebar"] * {
            color: var(--fg);
        }

        /* Headings */
        h1, h2, h3, h4 {
            font-family: var(--sans) !important;
            color: var(--fg) !important;
            letter-spacing: -0.02em;
        }
        p, li, .stMarkdown {
            color: var(--fg-body);
        }

        /* Visible keyboard focus ring (WCAG 2.2 AA/AAA — design.md) */
        button:focus-visible, a:focus-visible, input:focus-visible, select:focus-visible, textarea:focus-visible {
            outline: 2px solid var(--fg) !important;
            outline-offset: 2px !important;
        }

        /* Streamlit native button refinements (min-height 44px touch target) */
        .stButton > button {
            min-height: 44px !important;
            border-radius: 9px !important;
            font-family: var(--sans) !important;
            font-weight: 500 !important;
            letter-spacing: -0.01em !important;
            transition: background-color 200ms var(--out), border-color 200ms var(--out), color 200ms var(--out), transform 180ms var(--out) !important;
            cursor: pointer !important;
        }
        .stButton > button[kind="primary"] {
            background-color: #f1ece2 !important;
            color: #161412 !important;
            border: 1px solid #f1ece2 !important;
            font-weight: 600 !important;
        }
        .stButton > button[kind="primary"]:hover {
            background-color: #ffffff !important;
            border-color: #ffffff !important;
            color: #0b0a09 !important;
        }
        .stButton > button[kind="secondary"] {
            background-color: rgba(20, 18, 16, 0.9) !important;
            color: rgba(241, 236, 226, 0.88) !important;
            border: 1px solid var(--border-hairline) !important;
        }
        .stButton > button[kind="secondary"]:hover {
            background-color: #1f1b18 !important;
            border-color: rgba(194, 162, 94, 0.55) !important;
            color: #f1ece2 !important;
        }

        /* Inputs, Selectbox, Tabs, Expanders dark architectural polish */
        div[data-baseweb="input"] > div,
        div[data-baseweb="select"] > div,
        div[data-baseweb="base-input"] > textarea {
            background-color: var(--bg-elevated) !important;
            border-color: var(--border-hairline) !important;
            color: var(--fg) !important;
            border-radius: 9px !important;
        }
        div[data-baseweb="input"] > div:focus-within,
        div[data-baseweb="select"] > div:focus-within {
            border-color: var(--accent-brass) !important;
        }
        button[data-baseweb="tab"] {
            font-family: var(--sans) !important;
            font-weight: 500 !important;
            font-size: 0.9rem !important;
            color: var(--fg-secondary) !important;
            min-height: 44px !important;
        }
        button[data-baseweb="tab"][aria-selected="true"] {
            color: var(--fg) !important;
            font-weight: 600 !important;
        }
        div[data-testid="stExpander"] {
            background-color: rgba(20, 18, 16, 0.72) !important;
            border: 1px solid var(--border-hairline) !important;
            border-radius: 10px !important;
        }

        /* ================================================================
           TOP EDITORIAL HUD (Dual-Weight Wordmark + Status + Hairline Rule)
           ================================================================ */
        .tki-topbar {
            display: flex;
            flex-wrap: wrap;
            align-items: flex-end;
            justify-content: space-between;
            gap: 0.75rem 1.25rem;
            padding: 0.35rem 0 0.95rem 0;
            border-bottom: 1px solid var(--border-hairline);
            margin-bottom: 0.9rem;
        }
        .tki-wordmark {
            display: inline-flex;
            align-items: baseline;
            gap: 0.32rem;
            font-size: clamp(1.3rem, 2vw, 1.55rem);
            line-height: 1.05;
            letter-spacing: -0.03em;
            color: var(--fg);
            text-shadow: 0 1px 12px rgba(0, 0, 0, 0.7);
        }
        .tki-wordmark strong {
            font-weight: 600;
            color: var(--fg);
        }
        .tki-wordmark span {
            font-weight: 300;
            color: rgba(241, 236, 226, 0.82);
        }
        .tki-wordmark-sub {
            font-family: var(--mono);
            font-size: 0.72rem;
            letter-spacing: 0.14em;
            text-transform: uppercase;
            color: var(--fg-muted);
            margin-top: 0.25rem;
        }
        .tki-hud-pill {
            display: inline-flex;
            align-items: center;
            gap: 0.45rem;
            font-family: var(--mono);
            font-size: 0.74rem;
            color: rgba(241, 236, 226, 0.86);
            background: var(--bg-glass);
            backdrop-filter: blur(8px);
            border: 1px solid var(--border-hairline);
            border-radius: 999px;
            padding: 0.38rem 0.85rem;
            box-shadow: 0 2px 12px rgba(0, 0, 0, 0.32);
        }

        /* ================================================================
           HERO STUDY BANNER & FROSTED GLASS HINT PILL
           ================================================================ */
        .tki-hero {
            background:
                radial-gradient(68% 85% at 80% 0%, rgba(255, 201, 148, 0.14) 0%, rgba(194, 162, 94, 0.04) 48%, rgba(20, 18, 16, 0) 80%),
                linear-gradient(145deg, #171411 0%, #110f0d 65%, #161310 100%);
            border: 1px solid rgba(241, 236, 226, 0.16);
            border-radius: 14px;
            padding: 2rem 2.2rem;
            margin: 0.65rem 0 1.4rem 0;
            box-shadow: 0 18px 46px rgba(0, 0, 0, 0.45);
            position: relative;
            overflow: hidden;
        }
        .tki-hero-kicker {
            display: inline-flex;
            align-items: center;
            gap: 0.45rem;
            font-family: var(--mono);
            font-size: 0.72rem;
            font-weight: 500;
            text-transform: uppercase;
            letter-spacing: 0.16em;
            color: var(--accent-parchment);
            margin-bottom: 0.85rem;
        }
        .tki-hero h1 {
            color: var(--fg) !important;
            font-size: clamp(1.7rem, 2.8vw, 2.35rem) !important;
            font-weight: 600 !important;
            line-height: 1.18 !important;
            letter-spacing: -0.025em !important;
            margin: 0 0 0.75rem 0 !important;
            text-wrap: balance;
        }
        .tki-hero h1 span.light {
            font-weight: 300;
            color: rgba(241, 236, 226, 0.78);
        }
        .tki-hero p {
            color: var(--fg-body);
            font-size: 0.98rem;
            line-height: 1.65;
            max-width: 68ch;
            margin: 0 0 1.15rem 0;
            text-wrap: pretty;
        }
        .tki-hero-meta {
            display: flex;
            flex-wrap: wrap;
            gap: 0.65rem 1.5rem;
            font-size: 0.83rem;
            color: var(--fg-secondary);
            border-top: 1px solid var(--border-hairline);
            padding-top: 0.95rem;
        }
        .tki-hero-meta strong {
            color: var(--fg);
            font-weight: 600;
        }

        /* Frosted Glass Pill (.in-hint terinspirasi library.jjangik.kr) */
        .tki-glass-pill {
            display: inline-flex;
            align-items: center;
            gap: 0.55rem;
            background: var(--bg-glass);
            backdrop-filter: blur(8px);
            border: 1px solid rgba(241, 236, 226, 0.16);
            border-radius: 999px;
            padding: 0.52rem 1.1rem;
            font-size: 0.84rem;
            color: rgba(241, 236, 226, 0.88);
            box-shadow: 0 6px 24px rgba(0, 0, 0, 0.38);
            line-height: 1.45;
        }

        /* ================================================================
           TACTILE WALNUT BOOKSHELF & HAIRLINE CALLOUT (Signature Motif)
           ================================================================ */
        .tki-shelf-stage {
            background: linear-gradient(180deg, #161310 0%, #120f0c 78%, #2a2018 78%, #1d150f 100%);
            border: 1px solid var(--border-hairline);
            border-radius: 12px;
            padding: 1.35rem 1.5rem 0 1.5rem;
            margin-bottom: 0.25rem;
            overflow: hidden;
        }
        .tki-shelf-row {
            display: grid;
            grid-template-columns: repeat(4, minmax(0, 1fr));
            gap: 0.85rem;
            align-items: end;
            padding-bottom: 0;
        }
        @media (max-width: 760px) {
            .tki-shelf-row {
                grid-template-columns: repeat(2, minmax(0, 1fr));
            }
        }
        .tki-spine {
            border-radius: 5px 5px 0 0;
            padding: 0.85rem 0.9rem 0.75rem 0.9rem;
            display: flex;
            flex-direction: column;
            justify-content: space-between;
            border: 1px solid rgba(255, 255, 255, 0.12);
            border-bottom: none;
            box-shadow:
                inset 3px 0 8px rgba(255, 255, 255, 0.12),
                inset -4px 0 10px rgba(0, 0, 0, 0.28),
                0 -4px 16px rgba(0, 0, 0, 0.35);
            transition: transform 280ms var(--out), box-shadow 280ms var(--out);
            position: relative;
        }
        .tki-spine.is-active {
            transform: translateY(-10px);
            box-shadow:
                inset 3px 0 8px rgba(255, 255, 255, 0.18),
                0 0 0 1.5px #f1ece2,
                0 -10px 28px rgba(0, 0, 0, 0.55);
        }
        .tki-spine-idx {
            font-family: var(--mono);
            font-size: 0.74rem;
            font-weight: 600;
            letter-spacing: 0.08em;
            opacity: 0.78;
        }
        .tki-spine-name {
            font-size: 1.02rem;
            font-weight: 600;
            letter-spacing: -0.02em;
            line-height: 1.2;
            margin: 0.35rem 0 0.25rem 0;
        }
        .tki-spine-metric {
            font-family: var(--mono);
            font-variant-numeric: tabular-nums;
            font-size: 0.74rem;
            opacity: 0.86;
            padding-top: 0.4rem;
            border-top: 1px solid currentColor;
            border-top-color: rgba(128, 128, 128, 0.32);
        }
        .tki-walnut-ledge {
            height: 14px;
            margin: 0 -1.5rem;
            background: linear-gradient(180deg, #574536 0%, #3b2d21 42%, #1d140d 100%);
            border-top: 1px solid rgba(255, 220, 175, 0.22);
            box-shadow: 0 8px 20px rgba(0, 0, 0, 0.55);
        }
        /* Hairline 1px Architectural Callout (.label .line dari design.md) */
        .tki-tether-wrap {
            display: flex;
            flex-direction: column;
            align-items: flex-start;
            padding-left: 1.25rem;
            margin-bottom: 1.15rem;
        }
        .tki-tether-line {
            width: 1px;
            height: 28px;
            background: linear-gradient(180deg, rgba(241, 236, 226, 0.78) 0%, rgba(241, 236, 226, 0.22) 100%);
        }
        .tki-tether-card {
            background: var(--bg-elevated);
            border: 1px solid var(--border-hairline);
            border-left: 2.5px solid var(--accent-color, var(--accent-brass));
            border-radius: 0 10px 10px 10px;
            padding: 1rem 1.25rem;
            width: 100%;
            box-shadow: 0 12px 32px rgba(0, 0, 0, 0.42);
        }

        /* ================================================================
           SECTION HEADER, KPI GRID & EDITORIAL CARDS
           ================================================================ */
        .tki-section-head {
            display: flex;
            align-items: center;
            gap: 0.6rem;
            margin: 1.75rem 0 0.7rem 0;
            padding-bottom: 0.5rem;
            border-bottom: 1px solid var(--border-hairline);
        }
        .tki-section-head h2 {
            margin: 0 !important;
            font-size: 1.15rem !important;
            font-weight: 600 !important;
            color: var(--fg) !important;
            letter-spacing: -0.02em !important;
        }

        .tki-kpi-grid {
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(215px, 1fr));
            gap: 0.9rem;
            margin-bottom: 1.35rem;
        }
        .tki-kpi {
            background: var(--bg-elevated);
            border: 1px solid var(--border-hairline);
            border-radius: 10px;
            padding: 1.05rem 1.15rem;
            transition: border-color 200ms var(--out), background-color 200ms var(--out);
        }
        .tki-kpi:hover {
            border-color: rgba(194, 162, 94, 0.45);
            background: var(--bg-elevated-2);
        }
        .tki-kpi-label {
            font-family: var(--mono);
            font-size: 0.71rem;
            font-weight: 500;
            text-transform: uppercase;
            letter-spacing: 0.14em;
            color: var(--fg-muted);
            margin-bottom: 0.42rem;
            display: flex;
            align-items: center;
            gap: 0.42rem;
        }
        .tki-kpi-value {
            font-family: var(--mono);
            font-variant-numeric: tabular-nums;
            font-size: 1.55rem;
            font-weight: 600;
            color: var(--fg);
            line-height: 1.15;
            margin-bottom: 0.3rem;
        }
        .tki-kpi-sub {
            font-size: 0.82rem;
            color: var(--fg-secondary);
            line-height: 1.48;
        }

        .tki-card {
            background: var(--bg-elevated);
            border: 1px solid var(--border-hairline);
            border-radius: 10px;
            padding: 1.15rem 1.3rem;
            margin-bottom: 0.9rem;
        }
        .tki-card-accent {
            border-left: 3px solid var(--accent-brass);
        }
        .tki-card h4 {
            margin: 0 0 0.5rem 0 !important;
            font-size: 0.98rem !important;
            font-weight: 600 !important;
            color: var(--fg) !important;
        }
        .tki-card p {
            margin: 0 0 0.5rem 0;
            font-size: 0.91rem;
            line-height: 1.62;
            color: var(--fg-body);
            max-width: 72ch;
            text-wrap: pretty;
        }
        .tki-card p:last-child {
            margin-bottom: 0;
        }

        /* ================================================================
           DIEGETIC CARDS: CHARCOAL RUG (ABOUT) & BRUSHED BRASS (CONTACT/TIM)
           ================================================================ */
        .tki-rug-card {
            background:
                repeating-linear-gradient(45deg, rgba(241, 236, 226, 0.025) 0px, rgba(241, 236, 226, 0.025) 2px, transparent 2px, transparent 6px),
                linear-gradient(155deg, #2b2a2f 0%, #201f23 100%);
            border: 1px solid rgba(201, 182, 143, 0.45);
            box-shadow: inset 0 0 0 5px #1c1b1f, inset 0 0 0 6px rgba(201, 182, 143, 0.32), 0 14px 36px rgba(0, 0, 0, 0.45);
            border-radius: 10px;
            padding: 1.6rem 1.75rem;
            height: 100%;
        }
        .tki-rug-card .kicker {
            font-family: var(--mono);
            font-size: 0.71rem;
            letter-spacing: 0.18em;
            text-transform: uppercase;
            color: var(--accent-parchment);
            margin-bottom: 0.55rem;
        }
        .tki-rug-card h4 {
            font-size: 1.25rem !important;
            margin: 0 0 0.65rem 0 !important;
            color: var(--fg) !important;
        }
        .tki-rug-card p {
            font-size: 0.9rem;
            line-height: 1.65;
            color: rgba(241, 236, 226, 0.86);
            margin-bottom: 0.55rem;
        }

        .tki-brass-card {
            background:
                radial-gradient(circle at 22% 18%, rgba(255, 224, 165, 0.22) 0%, rgba(194, 162, 94, 0.08) 45%, rgba(28, 23, 17, 0.96) 100%),
                linear-gradient(135deg, #2a2216 0%, #191510 100%);
            border: 1px solid rgba(194, 162, 94, 0.55);
            box-shadow: inset 0 1px 0 rgba(255, 233, 185, 0.24), 0 14px 36px rgba(0, 0, 0, 0.45);
            border-radius: 10px;
            padding: 1.6rem 1.75rem;
            height: 100%;
        }
        .tki-brass-card .kicker {
            font-family: var(--mono);
            font-size: 0.71rem;
            letter-spacing: 0.18em;
            text-transform: uppercase;
            color: var(--accent-lamp);
            margin-bottom: 0.55rem;
        }
        .tki-brass-card h4 {
            font-size: 1.25rem !important;
            margin: 0 0 0.65rem 0 !important;
            color: var(--fg) !important;
        }
        .tki-brass-card p {
            font-size: 0.9rem;
            line-height: 1.62;
            color: rgba(241, 236, 226, 0.88);
            margin-bottom: 0.5rem;
        }

        /* ================================================================
           CALLOUTS, SEARCH RESULTS & ARCHIVE COVER CARDS (A List Style)
           ================================================================ */
        .tki-callout {
            display: flex;
            gap: 0.78rem;
            align-items: flex-start;
            border-radius: 10px;
            padding: 0.95rem 1.15rem;
            margin: 0.75rem 0 1.05rem 0;
            font-size: 0.89rem;
            line-height: 1.6;
            backdrop-filter: blur(8px);
        }
        .tki-callout-info {
            background: rgba(109, 163, 255, 0.10);
            border: 1px solid rgba(109, 163, 255, 0.30);
            color: rgba(241, 236, 226, 0.92);
        }
        .tki-callout-warn {
            background: rgba(240, 154, 73, 0.11);
            border: 1px solid rgba(240, 154, 73, 0.34);
            color: rgba(241, 236, 226, 0.92);
        }
        .tki-callout-success {
            background: rgba(61, 74, 71, 0.42);
            border: 1px solid rgba(134, 239, 172, 0.32);
            color: rgba(241, 236, 226, 0.92);
        }

        /* Editorial Search Result Card */
        .tki-result {
            background: var(--bg-elevated);
            border: 1px solid var(--border-hairline);
            border-left: 3px solid var(--accent-color, var(--accent-brass));
            border-radius: 10px;
            padding: 1.05rem 1.25rem;
            margin-bottom: 0.85rem;
            transition: border-color 200ms var(--out), background-color 200ms var(--out);
        }
        .tki-result:hover {
            border-color: rgba(241, 236, 226, 0.28);
            background: var(--bg-elevated-2);
        }
        .tki-result-top {
            display: flex;
            flex-wrap: wrap;
            align-items: center;
            justify-content: space-between;
            gap: 0.5rem;
            margin-bottom: 0.5rem;
        }
        .tki-rank-chip {
            font-family: var(--mono);
            font-weight: 600;
            font-size: 0.78rem;
            background: var(--fg);
            color: var(--fg-on-light);
            padding: 0.16rem 0.52rem;
            border-radius: 5px;
            font-variant-numeric: tabular-nums;
        }
        .tki-doc-chip {
            font-family: var(--mono);
            font-size: 0.76rem;
            font-weight: 500;
            color: rgba(241, 236, 226, 0.86);
            background: rgba(241, 236, 226, 0.07);
            border: 1px solid var(--border-hairline);
            padding: 0.14rem 0.5rem;
            border-radius: 5px;
        }
        .tki-cat-chip {
            font-family: var(--mono);
            font-size: 0.72rem;
            font-weight: 500;
            text-transform: uppercase;
            letter-spacing: 0.08em;
            color: var(--accent-parchment);
            background: rgba(201, 182, 143, 0.12);
            border: 1px solid rgba(201, 182, 143, 0.30);
            padding: 0.14rem 0.52rem;
            border-radius: 999px;
        }
        .tki-score-box {
            font-family: var(--mono);
            font-variant-numeric: tabular-nums;
            font-size: 0.8rem;
            font-weight: 500;
            color: var(--fg);
            background: rgba(11, 10, 9, 0.75);
            border: 1px solid var(--border-hairline);
            padding: 0.18rem 0.62rem;
            border-radius: 6px;
        }
        .tki-result-title {
            font-size: 1.05rem;
            font-weight: 600;
            color: var(--fg);
            line-height: 1.4;
            margin: 0.25rem 0 0.5rem 0;
        }
        .tki-result-title a {
            color: var(--fg);
            text-decoration: none;
            transition: color 180ms var(--out);
        }
        .tki-result-title a:hover {
            color: var(--accent-lamp);
            text-decoration: underline;
            text-underline-offset: 0.2em;
        }
        .tki-snippet {
            font-size: 0.9rem;
            line-height: 1.65;
            color: var(--fg-body);
            background: rgba(11, 10, 9, 0.55);
            border-left: 1.5px solid var(--border-tether);
            padding: 0.65rem 0.95rem;
            border-radius: 0 8px 8px 0;
            margin: 0.45rem 0 0.6rem 0;
            max-width: 72ch;
        }
        .tki-snippet-label {
            font-family: var(--mono);
            font-size: 0.68rem;
            text-transform: uppercase;
            letter-spacing: 0.12em;
            color: var(--fg-muted);
            margin-bottom: 0.28rem;
            display: block;
        }
        .tki-result-foot {
            display: flex;
            flex-wrap: wrap;
            align-items: center;
            justify-content: space-between;
            gap: 0.5rem;
            font-size: 0.79rem;
            color: var(--fg-muted);
        }

        /* Cotton-Paper Archive Cover Card (Mode Sampul / A List ala library.jjangik.kr) */
        .tki-cover-card {
            background: linear-gradient(160deg, #1b1815 0%, #141210 100%);
            border: 1px solid rgba(241, 236, 226, 0.16);
            border-top: 3px solid var(--cover-accent, var(--accent-brass));
            border-radius: 8px;
            padding: 1rem 1.05rem 0.85rem 1.05rem;
            min-height: 215px;
            display: flex;
            flex-direction: column;
            justify-content: space-between;
            margin-bottom: 0.85rem;
            box-shadow: 0 10px 28px rgba(0, 0, 0, 0.36);
            transition: transform 220ms var(--out), border-color 220ms var(--out);
        }
        .tki-cover-card:hover {
            transform: translateY(-3px);
            border-color: rgba(201, 182, 143, 0.48);
        }
        .tki-cover-rule {
            width: 28px;
            height: 1px;
            background: rgba(241, 236, 226, 0.45);
            margin: 0.55rem 0;
        }
        .tki-cover-foot {
            display: flex;
            justify-content: space-between;
            align-items: baseline;
            padding-top: 0.55rem;
            border-top: 1px solid rgba(241, 236, 226, 0.09);
            font-family: var(--mono);
            font-size: 0.7rem;
            color: var(--fg-muted);
            letter-spacing: 0.08em;
        }

        /* Compact Side-by-Side Comparison Item */
        .tki-cmp-item {
            background: var(--bg-elevated);
            border: 1px solid var(--border-hairline);
            border-radius: 8px;
            padding: 0.72rem 0.82rem;
            margin-bottom: 0.6rem;
            font-size: 0.84rem;
            line-height: 1.48;
            transition: border-color 180ms var(--out);
        }
        .tki-cmp-item:hover {
            border-color: rgba(241, 236, 226, 0.3);
        }

        /* Badges, Pills & Tokens */
        .tki-badge {
            display: inline-flex;
            align-items: center;
            gap: 0.38rem;
            font-size: 0.77rem;
            font-weight: 600;
            padding: 0.18rem 0.62rem;
            border-radius: 999px;
            border: 1px solid;
            white-space: nowrap;
        }
        .tki-dot {
            width: 7px;
            height: 7px;
            border-radius: 50%;
            display: inline-block;
        }
        .tki-rel-pill {
            display: inline-flex;
            align-items: center;
            gap: 0.3rem;
            font-size: 0.74rem;
            font-weight: 600;
            padding: 0.15rem 0.55rem;
            border-radius: 999px;
            white-space: nowrap;
        }
        .tki-rel-yes {
            color: #86EFAC;
            background: rgba(21, 128, 61, 0.22);
            border: 1px solid rgba(134, 239, 172, 0.42);
        }
        .tki-rel-no {
            color: #FCA5A5;
            background: rgba(185, 28, 28, 0.22);
            border: 1px solid rgba(252, 165, 165, 0.40);
        }
        .tki-rel-unknown {
            color: #D6D1C7;
            background: rgba(241, 236, 226, 0.08);
            border: 1px solid rgba(241, 236, 226, 0.20);
        }
        .tki-token-wrap {
            display: flex;
            flex-wrap: wrap;
            gap: 0.38rem;
            margin-top: 0.38rem;
        }
        .tki-token {
            font-family: var(--mono);
            font-size: 0.77rem;
            background: rgba(201, 182, 143, 0.12);
            color: #F1ECE2;
            border: 1px solid rgba(201, 182, 143, 0.32);
            padding: 0.16rem 0.54rem;
            border-radius: 5px;
        }

        /* Framed Archival Print (for matplotlib fig_evaluasi.png on dark wall) */
        .tki-framed-print {
            background: #f1ece2;
            padding: 0.85rem;
            border-radius: 8px;
            border: 6px solid #2e241b;
            box-shadow: 0 14px 34px rgba(0, 0, 0, 0.52);
        }

        /* Status box in sidebar drawer */
        .tki-status-box {
            border-radius: 9px;
            padding: 0.75rem 0.9rem;
            font-size: 0.8rem;
            line-height: 1.5;
            margin: 0.65rem 0;
        }
        .tki-status-live {
            background: rgba(61, 74, 71, 0.45);
            border: 1px solid rgba(134, 239, 172, 0.35);
            color: #E7F5EC;
        }
        .tki-status-snapshot {
            background: rgba(240, 154, 73, 0.14);
            border: 1px solid rgba(240, 154, 73, 0.38);
            color: #FDE6CC;
        }

        /* Inline code styling on dark surfaces */
        code {
            font-family: var(--mono) !important;
            background: rgba(241, 236, 226, 0.09) !important;
            color: #FFC994 !important;
            padding: 0.12em 0.38em !important;
            border-radius: 4px !important;
            font-size: 0.86em !important;
        }

        /* Respect reduced motion (WCAG / UI Pro Max) */
        @media (prefers-reduced-motion: reduce) {
            *, *::before, *::after {
                transition-duration: 0.01ms !important;
                animation-duration: 0.01ms !important;
            }
            .stApp::before {
                display: none !important;
            }
            .tki-spine.is-active, .tki-cover-card:hover {
                transform: none !important;
            }
        }
        </style>
        """,
        unsafe_allow_html=True,
    )


def inject_notebook_search_css() -> None:
    """Inject stylesheet Buku Jurnal Terbuka (kertas krem dot-grid di meja walnut) untuk Mode Live E5."""
    st.markdown(
        """
        <style>
        @import url('https://fonts.googleapis.com/css2?family=Fira+Code:wght@400;500;600&family=Kalam:wght@400;700&family=Lora:ital,wght@0,400;0,600;0,700;1,400&family=Patrick+Hand&display=swap');

        :root {
            --paper: #f6efe0;
            --paper-edge: #eae0cc;
            --paper-note: #efe4cc;
            --book-ink: #221b15;
            --book-ink-2: #4b3e33;
            --book-muted: #5c4d40;
            --sketch-line: #3d3127;
            --leather: #452e20;
            --leather-trim: #72503a;
            --accent-amber: #8c5222;
            --accent-tab: #e3b378;

            --hand: "Kalam", "Patrick Hand", cursive;
            --hand-body: "Patrick Hand", "Kalam", cursive;
            --book-serif: "Lora", Georgia, serif;
            --mono: "Fira Code", ui-monospace, SFMono-Regular, Menlo, monospace;
            --out: cubic-bezier(0.33, 1, 0.68, 1);
        }

        html, body, [class*="css"] {
            font-family: var(--book-serif);
            color: var(--book-ink);
            -webkit-font-smoothing: antialiased;
        }

        /* Sembunyikan chrome standar Streamlit */
        header[data-testid="stHeader"],
        footer,
        #MainMenu,
        section[data-testid="stSidebar"],
        div[data-testid="stToolbar"],
        div[data-testid="stDecoration"] {
            display: none !important;
            visibility: hidden !important;
        }

        /* Latar Meja Kayu Walnut + Pendar Lampu Meja Kanan Atas */
        .stApp {
            background-color: #21150e !important;
            background-image:
                radial-gradient(52% 48% at 82% 8%, rgba(255, 206, 148, 0.34) 0%, rgba(210, 148, 86, 0.14) 36%, rgba(33, 21, 14, 0) 74%),
                repeating-linear-gradient(180deg, rgba(255, 220, 180, 0.025) 0px, rgba(255, 220, 180, 0.025) 2px, rgba(0, 0, 0, 0.08) 2px, rgba(0, 0, 0, 0.08) 6px),
                linear-gradient(155deg, #2b1c13 0%, #3d281b 48%, #20140d 100%) !important;
            background-attachment: fixed !important;
        }

        /* Kontainer Buku Catatan Bersampul Kulit dengan Kertas Krem Dot-Grid */
        .block-container {
            max-width: 1180px !important;
            margin: 1.8rem auto 3rem auto !important;
            padding: 2rem 2.35rem 2.6rem 2.35rem !important;
            background-color: var(--paper) !important;
            background-image: radial-gradient(rgba(96, 76, 56, 0.24) 1px, transparent 1px) !important;
            background-size: 18px 18px !important;
            border: 10px solid var(--leather) !important;
            border-radius: 14px !important;
            box-shadow:
                inset 0 0 0 2px var(--leather-trim),
                inset 0 0 36px rgba(74, 48, 22, 0.14),
                0 28px 65px rgba(0, 0, 0, 0.72),
                0 8px 20px rgba(0, 0, 0, 0.5) !important;
            color: var(--book-ink) !important;
            position: relative;
            overflow: visible;
            animation: nbBookUnfold 640ms cubic-bezier(0.22, 1, 0.36, 1) both;
        }
        /* Sapuan bayangan membalik lembar kertas saat memasuki Meja Live E5 */
        .block-container::after {
            content: "";
            position: absolute;
            inset: 0;
            border-radius: 5px;
            pointer-events: none;
            z-index: 20;
            background: linear-gradient(90deg, rgba(45, 28, 14, 0) 0%, rgba(255, 250, 238, 0.42) 45%, rgba(45, 28, 14, 0.26) 56%, rgba(45, 28, 14, 0) 100%);
            animation: nbLeafSweep 720ms cubic-bezier(0.38, 0.04, 0.22, 1) forwards;
        }
        @keyframes nbBookUnfold {
            0% { opacity: 0; transform: perspective(2200px) rotateY(-12deg) rotateX(8deg) scale(0.95) translateY(16px); }
            60% { opacity: 1; transform: perspective(2200px) rotateY(1.2deg) rotateX(-1deg) scale(1.004) translateY(-1px); }
            100% { opacity: 1; transform: perspective(2200px) rotateY(0deg) rotateX(0deg) scale(1) translateY(0); }
        }
        @keyframes nbLeafSweep {
            0%   { opacity: 0.9; transform: translateX(42%); }
            100% { opacity: 0; transform: translateX(-52%); }
        }

        /* Halaman Kosong di Awal Sebelum User Mencari */
        .nb-blank-sheet {
            min-height: 290px;
            display: flex;
            flex-direction: column;
            align-items: center;
            justify-content: center;
            text-align: center;
            padding: 2rem 1.4rem;
            margin: 0.9rem 0 1rem 0;
        }
        .nb-blank-title {
            font-family: var(--hand);
            font-size: 1.45rem;
            font-weight: 700;
            color: rgba(61, 49, 39, 0.78);
            margin-top: 0.55rem;
        }
        .nb-blank-sub {
            font-family: var(--hand-body);
            font-size: 1.04rem;
            color: rgba(92, 77, 64, 0.88);
            max-width: 44ch;
            margin-top: 0.25rem;
            line-height: 1.45;
        }
        .nb-resting-pen {
            filter: drop-shadow(3px 6px 5px rgba(45, 28, 14, 0.22));
            animation: nbPenRest 3.4s ease-in-out infinite alternate;
        }
        @keyframes nbPenRest {
            0%   { transform: translateY(0px) rotate(-1.5deg); }
            100% { transform: translateY(-4px) rotate(1.5deg); }
        }

        /* Animasi Tangan & Pena Menulis di Kertas Kosong saat Menunggu Hasil */
        .nb-writing-loader {
            min-height: 310px;
            display: flex;
            flex-direction: column;
            align-items: center;
            justify-content: center;
            text-align: center;
            padding: 1.4rem 1.25rem;
            margin: 0.85rem 0 1.1rem 0;
        }
        .nb-writing-title {
            font-family: var(--hand);
            font-size: 1.38rem;
            font-weight: 700;
            color: var(--book-ink);
            margin-top: 0.35rem;
        }
        .nb-writing-sub {
            font-family: var(--hand-body);
            font-size: 1.02rem;
            color: var(--book-ink-2);
            margin-top: 0.2rem;
        }
        .nb-pen-mover {
            transform-box: fill-box;
            animation: nbHandWritePage 1.2s cubic-bezier(0.35, 0.05, 0.25, 1) infinite;
        }
        .nb-wp-head  { stroke-dasharray: 185; stroke-dashoffset: 185; animation: nbWpDraw 1.2s ease-out infinite; }
        .nb-wp-curve { stroke-dasharray: 190; stroke-dashoffset: 190; animation: nbWpDraw2 1.2s ease-out infinite; }
        .nb-ink-1    { stroke-dasharray: 245; stroke-dashoffset: 245; animation: nbInkDraw1 1.2s ease-out infinite; }
        .nb-ink-2    { stroke-dasharray: 225; stroke-dashoffset: 225; animation: nbInkDraw2 1.2s ease-out infinite; }
        .nb-ink-3    { stroke-dasharray: 195; stroke-dashoffset: 195; animation: nbInkDraw3 1.2s ease-out infinite; }
        .nb-spark    { animation: nbSpark 0.55s ease-in-out infinite alternate; }
        @keyframes nbHandWritePage {
            0%   { transform: translate(75px, 24px) rotate(-5deg); }
            20%  { transform: translate(235px, 26px) rotate(3deg); }
            30%  { transform: translate(42px, 98px) rotate(-6deg); }
            48%  { transform: translate(152px, 74px) rotate(4deg); }
            58%  { transform: translate(262px, 92px) rotate(-3deg); }
            66%  { transform: translate(42px, 152px) rotate(-5deg); }
            80%  { transform: translate(265px, 154px) rotate(3deg); }
            90%  { transform: translate(48px, 182px) rotate(-4deg); }
            100% { transform: translate(235px, 184px) rotate(3deg); }
        }
        @keyframes nbWpDraw {
            0%   { stroke-dashoffset: 185; }
            24%  { stroke-dashoffset: 0; }
            100% { stroke-dashoffset: 0; }
        }
        @keyframes nbWpDraw2 {
            0%, 22% { stroke-dashoffset: 190; }
            52%     { stroke-dashoffset: 0; }
            100%    { stroke-dashoffset: 0; }
        }
        @keyframes nbInkDraw1 {
            0%, 54% { stroke-dashoffset: 245; }
            78%     { stroke-dashoffset: 0; }
            100%    { stroke-dashoffset: 0; }
        }
        @keyframes nbInkDraw2 {
            0%, 68% { stroke-dashoffset: 225; }
            90%     { stroke-dashoffset: 0; }
            100%    { stroke-dashoffset: 0; }
        }
        @keyframes nbInkDraw3 {
            0%, 80% { stroke-dashoffset: 195; }
            98%     { stroke-dashoffset: 0; }
            100%    { stroke-dashoffset: 0; }
        }
        @keyframes nbSpark {
            0%   { opacity: 0.35; transform: scale(0.85); }
            100% { opacity: 1; transform: scale(1.2); }
        }

        /* Animasi Lembaran Baru & Penggambaran Langsung Grafik & Hasil */
        .nb-sketch-grid {
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(280px, 1fr));
            gap: 1rem;
            margin: 0.65rem 0 1rem 0;
            animation: nbPageTurnIn 440ms cubic-bezier(0.22, 1, 0.36, 1) both;
        }
        .nb-draw-curve {
            stroke-dasharray: 560;
            stroke-dashoffset: 560;
            animation: nbCurveDraw 680ms 100ms cubic-bezier(0.25, 0.8, 0.25, 1) forwards;
        }
        .nb-draw-bar {
            transform-box: fill-box;
            transform-origin: bottom;
            transform: scaleY(0);
            animation: nbBarGrow 420ms calc(160ms + var(--bi, 0) * 90ms) cubic-bezier(0.22, 1, 0.36, 1) forwards;
        }
        .tki-result, .tki-cmp-item {
            animation: nbRowWriteIn 440ms cubic-bezier(0.22, 1, 0.36, 1) both;
        }
        @keyframes nbCurveDraw { to { stroke-dashoffset: 0; } }
        @keyframes nbBarGrow { to { transform: scaleY(1); } }
        @keyframes nbRowWriteIn {
            0%   { opacity: 0.15; clip-path: inset(0 100% 0 0); }
            100% { opacity: 1; clip-path: inset(0 0 0 0); }
        }
        .nb-sketch-card {
            background: #fffcf5;
            border: 1.6px solid #3d3127;
            border-radius: 16px 4px 15px 5px / 5px 15px 4px 16px;
            padding: 0.85rem 1rem 0.65rem 1rem;
            box-shadow: 2.5px 3.5px 0 rgba(61, 49, 39, 0.18);
        }
        .nb-sketch-card h4 {
            margin: 0 0 0.35rem 0 !important;
            font-family: var(--hand) !important;
            font-size: 1.08rem !important;
            color: var(--book-ink) !important;
        }
        @keyframes nbPageTurnIn {
            0%   { opacity: 0; transform: perspective(1400px) rotateY(-8deg) translateX(12px); }
            100% { opacity: 1; transform: perspective(1400px) rotateY(0deg) translateX(0); }
        }

        /* Pita pembatas buku di sudut kiri atas kontainer buku */
        .block-container::before {
            content: "MEJA PENJAGA · LIVE E5";
            position: absolute;
            top: -28px;
            left: 34px;
            background: #e3b378;
            color: #221b15;
            font-family: var(--hand);
            font-size: 0.88rem;
            font-weight: 700;
            letter-spacing: 0.03em;
            padding: 4px 16px 5px 16px;
            border: 1.5px solid #2c1d14;
            border-bottom: none;
            border-radius: 9px 9px 0 0;
            box-shadow: inset 0 2px 4px rgba(255, 255, 255, 0.4), 0 -4px 12px rgba(0, 0, 0, 0.35);
        }

        /* Header Meja Penjaga di dalam halaman buku */
        .nb-desk-head {
            padding-bottom: 0.85rem;
            margin-bottom: 0.4rem;
            border-bottom: 2px dashed rgba(61, 49, 39, 0.35);
        }
        .nb-title {
            font-family: var(--hand);
            font-size: clamp(1.5rem, 2.5vw, 1.95rem);
            font-weight: 700;
            color: var(--book-ink);
            line-height: 1.12;
        }
        .nb-sub {
            font-family: var(--hand-body);
            font-size: 1.02rem;
            color: var(--book-ink-2);
            margin-top: 0.2rem;
        }

        /* Tipografi umum buku */
        h1, h2, h3, h4 {
            font-family: var(--hand) !important;
            color: var(--book-ink) !important;
            letter-spacing: -0.01em;
        }
        p, li, .stMarkdown, label, [data-testid="stWidgetLabel"] p {
            color: var(--book-ink) !important;
        }
        [data-testid="stWidgetLabel"] p {
            font-family: var(--hand) !important;
            font-size: 1rem !important;
            font-weight: 700 !important;
            color: var(--book-ink) !important;
        }
        .stCaption, [data-testid="stCaptionContainer"] p {
            font-family: var(--hand-body) !important;
            font-size: 0.94rem !important;
            color: var(--book-muted) !important;
        }

        /* Fokus keyboard jelas (WCAG AA/AAA) */
        button:focus-visible, a:focus-visible, input:focus-visible, select:focus-visible, textarea:focus-visible {
            outline: 2.5px solid #6e3d1e !important;
            outline-offset: 2px !important;
        }

        /* Tombol bergaya kertas & stempel tinta — kompatibel Streamlit 1.35 s.d. 1.65+ */
        [data-testid="stButton"] button,
        .stButton button,
        button[data-testid="stBaseButton-secondary"],
        button[kind="secondary"] {
            min-height: 44px !important;
            border-radius: 9px !important;
            background: #fffaf0 !important;
            background-color: #fffaf0 !important;
            color: #221b15 !important;
            border: 1.8px solid #3d3127 !important;
            box-shadow: 2px 3px 0 rgba(61, 49, 39, 0.28) !important;
            font-family: var(--hand-body) !important;
            font-size: 1rem !important;
            font-weight: 700 !important;
            letter-spacing: 0.01em !important;
            transition: background-color 180ms var(--out), transform 180ms var(--out), box-shadow 180ms var(--out) !important;
            cursor: pointer !important;
        }
        [data-testid="stButton"] button:hover,
        .stButton button:hover,
        button[data-testid="stBaseButton-secondary"]:hover,
        button[kind="secondary"]:hover {
            background: #f0e2c6 !important;
            background-color: #f0e2c6 !important;
            border-color: #221b15 !important;
            color: #16100a !important;
            transform: translateY(-1px) !important;
            box-shadow: 2.5px 4px 0 rgba(61, 49, 39, 0.36) !important;
        }
        [data-testid="stButton"] button[data-testid="stBaseButton-primary"],
        button[data-testid="stBaseButton-primary"],
        .stButton button[kind="primary"],
        button[kind="primary"] {
            background: #e3b378 !important;
            background-color: #e3b378 !important;
            color: #221b15 !important;
            border: 1.8px solid #3d3127 !important;
            box-shadow: 2px 3px 0 #3d3127 !important;
        }
        [data-testid="stButton"] button[data-testid="stBaseButton-primary"]:hover,
        button[data-testid="stBaseButton-primary"]:hover,
        .stButton button[kind="primary"]:hover,
        button[kind="primary"]:hover {
            background: #d69c56 !important;
            background-color: #d69c56 !important;
            color: #16100a !important;
            transform: translateY(-1px) !important;
        }
        [data-testid="stButton"] button p,
        [data-testid="stButton"] button span,
        [data-testid="stButton"] button [data-testid="stMarkdownContainer"],
        [data-testid="stButton"] button [data-testid="stMarkdownContainer"] p,
        button[data-testid="stBaseButton-secondary"] p,
        button[data-testid="stBaseButton-primary"] p {
            color: #221b15 !important;
            -webkit-text-fill-color: #221b15 !important;
            font-family: var(--hand-body) !important;
            font-size: 1rem !important;
            font-weight: 700 !important;
        }

        /* Input Teks, Selectbox, MultiSelect — paksa latar kertas krem & tinta gelap (Streamlit 1.65+) */
        [data-testid="stTextInput"] [data-baseweb="input"],
        [data-testid="stTextArea"] [data-baseweb="textarea"] {
            background: #fffcf5 !important;
            background-color: #fffcf5 !important;
            border: 1.8px solid #3d3127 !important;
            border-radius: 9px !important;
            box-shadow: 2px 2.5px 0 rgba(61, 49, 39, 0.18) !important;
        }
        [data-testid="stTextInput"] [data-baseweb="base-input"],
        [data-testid="stTextInput"] [data-baseweb="input"] > div,
        [data-testid="stTextArea"] [data-baseweb="base-input"] {
            background: #fffcf5 !important;
            background-color: #fffcf5 !important;
            border: none !important;
            box-shadow: none !important;
        }
        [data-testid="stTextInput"] input,
        [data-testid="stTextArea"] textarea,
        div[data-baseweb="input"] input,
        div[data-baseweb="base-input"] input,
        div[data-baseweb="base-input"] textarea {
            background: #fffcf5 !important;
            background-color: #fffcf5 !important;
            color: #221b15 !important;
            -webkit-text-fill-color: #221b15 !important;
            caret-color: #221b15 !important;
            font-family: var(--book-serif) !important;
            font-size: 0.96rem !important;
        }
        [data-testid="stTextInput"] input::placeholder,
        div[data-baseweb="input"] input::placeholder {
            color: #6e5f52 !important;
            -webkit-text-fill-color: #6e5f52 !important;
            opacity: 1 !important;
        }
        [data-testid="stTextInput"] [data-testid="InputInstructions"] {
            color: #5c4d40 !important;
        }

        [data-testid="stSelectbox"] [data-baseweb="select"] > div,
        [data-testid="stMultiSelect"] [data-baseweb="select"] > div,
        div[data-baseweb="select"] > div {
            background: #fffcf5 !important;
            background-color: #fffcf5 !important;
            border: 1.8px solid #3d3127 !important;
            border-radius: 9px !important;
            color: #221b15 !important;
            box-shadow: 2px 2.5px 0 rgba(61, 49, 39, 0.18) !important;
        }
        [data-testid="stSelectbox"] [data-baseweb="select"] > div > div,
        [data-testid="stMultiSelect"] [data-baseweb="select"] > div > div {
            background: transparent !important;
            background-color: transparent !important;
            border: none !important;
            box-shadow: none !important;
            color: #221b15 !important;
        }
        [data-testid="stSelectbox"] [data-baseweb="select"] input,
        [data-testid="stMultiSelect"] [data-baseweb="select"] input {
            color: #221b15 !important;
            -webkit-text-fill-color: #221b15 !important;
            caret-color: #221b15 !important;
        }
        div[data-baseweb="select"] span,
        div[data-baseweb="select"] div,
        div[data-baseweb="select"] svg {
            color: #221b15 !important;
            fill: #3d3127 !important;
        }
        /* Dropdown popover / menu (penting karena config.toml base=dark) */
        div[data-baseweb="popover"],
        div[data-baseweb="popover"] > div,
        ul[data-baseweb="menu"],
        ul[role="listbox"] {
            background: #fffaf0 !important;
            background-color: #fffaf0 !important;
            color: #221b15 !important;
            border: 1.5px solid #3d3127 !important;
            border-radius: 9px !important;
        }
        ul[role="listbox"] li,
        ul[data-baseweb="menu"] li,
        li[role="option"] {
            color: #221b15 !important;
            background: transparent !important;
            background-color: transparent !important;
            font-family: var(--book-serif) !important;
        }
        ul[role="listbox"] li:hover,
        ul[role="listbox"] li[aria-selected="true"],
        li[role="option"]:hover,
        li[role="option"][aria-selected="true"] {
            background: #ecdab9 !important;
            background-color: #ecdab9 !important;
            color: #221b15 !important;
        }
        /* MultiSelect tag chips */
        span[data-baseweb="tag"] {
            background: #e8cfa3 !important;
            background-color: #e8cfa3 !important;
            color: #221b15 !important;
            border: 1.3px solid #3d3127 !important;
            border-radius: 6px !important;
        }
        span[data-baseweb="tag"] span,
        span[data-baseweb="tag"] svg {
            color: #221b15 !important;
            fill: #221b15 !important;
            -webkit-text-fill-color: #221b15 !important;
        }
        /* Slider ticks & values */
        div[data-testid="stSlider"] [data-testid="stTickBarMin"],
        div[data-testid="stSlider"] [data-testid="stTickBarMax"],
        div[data-testid="stThumbValue"] {
            color: #3d3127 !important;
            font-family: var(--mono) !important;
        }
        /* Expander bergaya kotak catatan lipat */
        div[data-testid="stExpander"] {
            background: #efe4cc !important;
            background-color: #efe4cc !important;
            border: 1.6px solid #3d3127 !important;
            border-radius: 10px !important;
            box-shadow: 2px 3px 0 rgba(61, 49, 39, 0.2) !important;
        }
        div[data-testid="stExpander"] summary,
        div[data-testid="stExpander"] summary p,
        div[data-testid="stExpander"] summary svg {
            color: #221b15 !important;
            fill: #221b15 !important;
            font-family: var(--hand) !important;
            font-size: 1.02rem !important;
            font-weight: 700 !important;
        }

        /* Section Header, Glass Hint Pill & Callouts versi Kertas Buku */
        .tki-section-head {
            display: flex;
            align-items: center;
            gap: 0.6rem;
            margin: 0.75rem 0 0.55rem 0;
            padding-bottom: 0.45rem;
            border-bottom: 2px solid #3d3127;
        }
        .tki-section-head h2 {
            margin: 0 !important;
            font-family: var(--hand) !important;
            font-size: 1.45rem !important;
            font-weight: 700 !important;
            color: var(--book-ink) !important;
        }

        .tki-glass-pill {
            display: inline-flex;
            align-items: center;
            gap: 0.5rem;
            background: #efe4cc;
            border: 1.5px dashed #6e3d1e;
            border-radius: 8px;
            padding: 0.55rem 0.95rem;
            font-family: var(--hand-body);
            font-size: 0.98rem;
            color: #221b15;
            box-shadow: 2px 3px 0 rgba(61, 49, 39, 0.16);
            line-height: 1.45;
        }

        .tki-callout {
            display: flex;
            gap: 0.72rem;
            align-items: flex-start;
            border-radius: 8px;
            padding: 0.85rem 1.05rem;
            margin: 0.7rem 0 0.95rem 0;
            font-family: var(--book-serif);
            font-size: 0.89rem;
            line-height: 1.58;
            color: #221b15;
            box-shadow: 2px 3px 0 rgba(61, 49, 39, 0.16);
        }
        .tki-callout-info {
            background: #e5eef5;
            border: 1.5px solid #3d6387;
            border-left: 4px solid #295480;
        }
        .tki-callout-warn {
            background: #f5e5cf;
            border: 1.5px solid #9c5b22;
            border-left: 4px solid #8c4a14;
        }
        .tki-callout-success {
            background: #e2eedf;
            border: 1.5px solid #3c7344;
            border-left: 4px solid #1e5929;
        }

        /* Kartu Catatan & Kartu Hasil Pencarian di atas Kertas Dot-Grid */
        .tki-card {
            background: #fbf6ea;
            border: 1.6px solid #3d3127;
            border-radius: 9px;
            padding: 1rem 1.2rem;
            margin-bottom: 0.9rem;
            box-shadow: 2px 3px 0 rgba(61, 49, 39, 0.18);
            color: #221b15;
        }

        .tki-result {
            background: #fffcf5;
            border: 1.6px solid #3d3127;
            border-left: 5px solid var(--accent-color, #8c5222);
            border-radius: 9px;
            padding: 1rem 1.2rem;
            margin-bottom: 0.85rem;
            box-shadow: 2.5px 3.5px 0 rgba(61, 49, 39, 0.2);
            transition: transform 180ms var(--out), box-shadow 180ms var(--out);
        }
        .tki-result:hover {
            transform: translateY(-1px);
            box-shadow: 3px 5px 0 rgba(61, 49, 39, 0.28);
        }
        .tki-result-top {
            display: flex;
            flex-wrap: wrap;
            align-items: center;
            justify-content: space-between;
            gap: 0.5rem;
            margin-bottom: 0.45rem;
        }
        .tki-rank-chip {
            font-family: var(--mono);
            font-weight: 600;
            font-size: 0.78rem;
            background: #3d3127;
            color: #f6efe0;
            padding: 0.16rem 0.54rem;
            border-radius: 5px;
            font-variant-numeric: tabular-nums;
        }
        .tki-doc-chip {
            font-family: var(--mono);
            font-size: 0.76rem;
            font-weight: 600;
            color: #3d3127;
            background: #efe4cc;
            border: 1.3px solid #6e5f52;
            padding: 0.14rem 0.5rem;
            border-radius: 5px;
        }
        .tki-cat-chip {
            font-family: var(--mono);
            font-size: 0.71rem;
            font-weight: 600;
            text-transform: uppercase;
            letter-spacing: 0.06em;
            color: #4a280d;
            background: #f0dbb8;
            border: 1.2px solid #9c5d26;
            padding: 0.12rem 0.52rem;
            border-radius: 999px;
        }
        .tki-score-box {
            font-family: var(--mono);
            font-variant-numeric: tabular-nums;
            font-size: 0.79rem;
            font-weight: 600;
            color: #221b15;
            background: #f3e8d2;
            border: 1.3px solid #3d3127;
            padding: 0.16rem 0.6rem;
            border-radius: 6px;
        }
        .tki-result-title {
            font-family: var(--hand);
            font-size: 1.22rem;
            font-weight: 700;
            color: #221b15;
            line-height: 1.32;
            margin: 0.22rem 0 0.48rem 0;
        }
        .tki-result-title a {
            color: #221b15;
            text-decoration: none;
        }
        .tki-result-title a:hover {
            color: #6e3d1e;
            text-decoration: underline;
            text-underline-offset: 3px;
        }
        .tki-snippet {
            font-family: var(--book-serif);
            font-size: 0.9rem;
            line-height: 1.62;
            color: #2c241d;
            background: #f6efe0;
            border-left: 3px solid #8c5222;
            padding: 0.6rem 0.9rem;
            border-radius: 0 7px 7px 0;
            margin: 0.42rem 0 0.55rem 0;
            max-width: 76ch;
        }
        .tki-snippet-label {
            font-family: var(--mono);
            font-size: 0.69rem;
            font-weight: 600;
            text-transform: uppercase;
            letter-spacing: 0.08em;
            color: #5c4d40;
            margin-bottom: 0.25rem;
            display: block;
        }
        .tki-result-foot {
            display: flex;
            flex-wrap: wrap;
            align-items: center;
            justify-content: space-between;
            gap: 0.5rem;
            font-family: var(--hand-body);
            font-size: 0.88rem;
            color: #5c4d40;
        }

        /* Kartu Adu Metode Side-by-Side */
        .tki-cmp-item {
            background: #fffcf5;
            border: 1.5px solid #3d3127;
            border-radius: 8px;
            padding: 0.75rem 0.85rem;
            margin-bottom: 0.65rem;
            font-family: var(--book-serif);
            font-size: 0.84rem;
            line-height: 1.48;
            color: #221b15;
            box-shadow: 2px 2.5px 0 rgba(61, 49, 39, 0.16);
        }

        /* Badges, Pills & Tokens (WCAG AA/AAA di atas #f6efe0) */
        .tki-badge {
            display: inline-flex;
            align-items: center;
            gap: 0.38rem;
            font-family: var(--hand-body);
            font-size: 0.9rem;
            font-weight: 700;
            padding: 0.14rem 0.65rem;
            border-radius: 999px;
            border: 1.5px solid;
            white-space: nowrap;
        }
        .tki-dot {
            width: 8px;
            height: 8px;
            border-radius: 50%;
            display: inline-block;
        }
        .tki-rel-pill {
            display: inline-flex;
            align-items: center;
            gap: 0.28rem;
            font-family: var(--mono);
            font-size: 0.72rem;
            font-weight: 600;
            padding: 0.14rem 0.55rem;
            border-radius: 999px;
            white-space: nowrap;
        }
        .tki-rel-yes {
            color: #1a4722;
            background: #cfe3c8;
            border: 1.3px solid #2e6b38;
        }
        .tki-rel-no {
            color: #7a1f16;
            background: #f2d0c9;
            border: 1.3px solid #a83c32;
        }
        .tki-rel-unknown {
            color: #3d3127;
            background: #e8dec9;
            border: 1.3px solid #7a6a58;
        }
        .tki-token-wrap {
            display: flex;
            flex-wrap: wrap;
            gap: 0.36rem;
            margin-top: 0.38rem;
        }
        .tki-token {
            font-family: var(--mono);
            font-size: 0.77rem;
            font-weight: 500;
            background: #efe4cc;
            color: #221b15;
            border: 1.3px solid #6e5f52;
            padding: 0.14rem 0.52rem;
            border-radius: 5px;
        }

        /* Inline code pada kertas krem */
        code {
            font-family: var(--mono) !important;
            background: #ece0c7 !important;
            color: #5a2b0c !important;
            border: 1px solid rgba(110, 61, 30, 0.25) !important;
            padding: 0.1em 0.36em !important;
            border-radius: 4px !important;
            font-size: 0.85em !important;
        }

        @media (max-width: 760px) {
            .block-container {
                margin: 0.8rem 0.6rem 2rem 0.6rem !important;
                padding: 1.35rem 1.1rem 1.8rem 1.1rem !important;
                border-width: 6px !important;
            }
            .block-container::before {
                left: 16px;
                font-size: 0.78rem;
            }
        }

        @media (prefers-reduced-motion: reduce) {
            *, *::before, *::after {
                transition-duration: 0.01ms !important;
                animation-duration: 0.01ms !important;
            }
            .tki-result:hover, .stButton > button:hover {
                transform: none !important;
            }
        }
        </style>
        """,
        unsafe_allow_html=True,
    )


def render_blank_notebook_page() -> str:
    """Tampilan kertas buku kosong dengan garis panduan pensil samar sebelum user mencari."""
    return """
    <div class="nb-blank-sheet" aria-live="polite" style="padding:1.25rem 0.5rem;">
        <div style="font-family:var(--hand);font-size:1.7rem;font-weight:700;color:#221b15;margin-bottom:0.2rem;">
            Results &amp; Overview
        </div>
        <svg viewBox="0 0 200 10" width="180" height="8" aria-hidden="true" style="margin-bottom:1rem;">
            <path d="M4 6 Q 60 2, 120 5 T 196 4" fill="none" stroke="#3d3127" stroke-width="2" stroke-linecap="round"/>
            <path d="M18 8.5 Q 95 6.5, 178 7.5" fill="none" stroke="#8a6c4c" stroke-width="1.1" stroke-linecap="round"/>
        </svg>
        <div style="width:100%;max-width:740px;opacity:0.24;pointer-events:none;" aria-hidden="true">
            <div style="display:grid;grid-template-columns:1fr 1fr;gap:1.2rem;margin-bottom:1rem;">
                <svg viewBox="0 0 280 118" width="100%" style="display:block;">
                    <line x1="24" y1="100" x2="266" y2="100" stroke="#6e5f52" stroke-width="1.4"/>
                    <line x1="24" y1="100" x2="24" y2="14" stroke="#6e5f52" stroke-width="1.4"/>
                    <line x1="24" y1="68" x2="260" y2="68" stroke="#8a7968" stroke-width="0.9" stroke-dasharray="3 4"/>
                    <line x1="24" y1="36" x2="260" y2="36" stroke="#8a7968" stroke-width="0.9" stroke-dasharray="3 4"/>
                </svg>
                <svg viewBox="0 0 280 118" width="100%" style="display:block;">
                    <line x1="24" y1="100" x2="266" y2="100" stroke="#6e5f52" stroke-width="1.4"/>
                    <line x1="24" y1="100" x2="24" y2="14" stroke="#6e5f52" stroke-width="1.4"/>
                    <line x1="24" y1="68" x2="260" y2="68" stroke="#8a7968" stroke-width="0.9" stroke-dasharray="3 4"/>
                    <line x1="24" y1="36" x2="260" y2="36" stroke="#8a7968" stroke-width="0.9" stroke-dasharray="3 4"/>
                </svg>
            </div>
            <div style="border:1.4px solid #6e5f52;border-radius:6px;overflow:hidden;">
                <div style="height:26px;border-bottom:1.4px solid #6e5f52;background:rgba(194,162,94,0.16);"></div>
                <div style="height:28px;border-bottom:1px solid #8a7968;"></div>
                <div style="height:28px;border-bottom:1px solid #8a7968;"></div>
                <div style="height:28px;"></div>
            </div>
        </div>
        <div class="nb-blank-sub" style="margin-top:0.9rem;">
            Lembar hasil masih kosong — ketik kata kunci di atas (lalu tekan <strong>Enter</strong>) atau pilih contoh query cepat untuk melihat pena menuliskan grafik sketsa dan daftar berita di buku ini.
        </div>
    </div>
    """


def render_writing_notebook_loader(query: str, method_label: str) -> str:
    """Animasi SVG pena tinta hitam-emas (tanpa tangan) menulis langsung di kertas kosong."""
    q_short = query.strip()
    if len(q_short) > 64:
        q_short = q_short[:64] + "…"
    return f"""
    <div class="nb-writing-loader" role="status" aria-live="polite">
        <svg viewBox="0 0 360 236" width="355" height="232" aria-hidden="true" style="overflow:visible;">
            <defs>
                <linearGradient id="nbGoldNib" x1="0%" y1="100%" x2="100%" y2="0%">
                    <stop offset="0%" stop-color="#f7e5a8"/>
                    <stop offset="52%" stop-color="#cfa345"/>
                    <stop offset="100%" stop-color="#87611a"/>
                </linearGradient>
                <linearGradient id="nbBarrel" x1="0%" y1="0%" x2="100%" y2="100%">
                    <stop offset="0%" stop-color="#474340"/>
                    <stop offset="35%" stop-color="#1f1c1a"/>
                    <stop offset="100%" stop-color="#0d0b0a"/>
                </linearGradient>
            </defs>
            <path class="nb-wp-head" d="M84 30 Q 170 24, 256 30" fill="none" stroke="#3d3127" stroke-width="2.4" stroke-linecap="round"/>
            <path class="nb-wp-curve" d="M36 108 L36 58 M36 108 L152 108 M44 70 Q 76 72, 94 90 T 146 101" fill="none" stroke="#3d3127" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
            <line x1="186" y1="108" x2="304" y2="108" stroke="#3d3127" stroke-width="1.8" stroke-linecap="round"/>
            <rect x="202" y="62" width="22" height="46" rx="2" fill="#d29b68" fill-opacity="0.72" stroke="#3d3127" stroke-width="1.4"/>
            <rect x="234" y="76" width="22" height="32" rx="2" fill="#e8cd70" fill-opacity="0.76" stroke="#3d3127" stroke-width="1.4"/>
            <rect x="266" y="86" width="22" height="22" rx="2" fill="#e49876" fill-opacity="0.76" stroke="#3d3127" stroke-width="1.4"/>
            <path class="nb-ink-1" d="M36 148 Q 95 142, 155 148 T 296 146" fill="none" stroke="#2c2117" stroke-width="2.2" stroke-linecap="round"/>
            <path class="nb-ink-2" d="M36 174 Q 100 169, 165 175 T 278 173" fill="none" stroke="#5a3316" stroke-width="2.1" stroke-linecap="round"/>
            <path class="nb-ink-3" d="M36 200 Q 92 195, 154 201 T 242 199" fill="none" stroke="#2c2117" stroke-width="2.1" stroke-linecap="round"/>
            <!-- Sleek Black-and-Gold Fountain Pen ONLY (NO HAND!) -->
            <g class="nb-pen-mover">
                <g transform="rotate(-36)">
                    <path d="M0 0 L19 -6.5 L24 -5 L24 5 L19 6.5 Z" fill="url(#nbGoldNib)" stroke="#2b1e0a" stroke-width="1.2" stroke-linejoin="round"/>
                    <line x1="0.8" y1="0" x2="13" y2="0" stroke="#2b1e0a" stroke-width="1"/>
                    <circle cx="13.5" cy="0" r="1.2" fill="#2b1e0a"/>
                    <path d="M23 -5.4 L48 -7.4 L48 7.4 L23 5.4 Z" fill="#252220" stroke="#110f0d" stroke-width="1.1"/>
                    <rect x="46.5" y="-7.7" width="3.8" height="15.4" rx="1" fill="url(#nbGoldNib)" stroke="#2b1e0a" stroke-width="0.8"/>
                    <path d="M50 -7.7 L128 -8.8 C136 -8.8, 140 -4.8, 140 0 C140 4.8, 136 8.8, 128 8.8 L50 7.7 Z" fill="url(#nbBarrel)" stroke="#0e0c0a" stroke-width="1.1"/>
                    <path d="M54 -4.5 L124 -5.3" stroke="rgba(255,255,255,0.28)" stroke-width="2" stroke-linecap="round"/>
                    <rect x="92" y="-8.3" width="3.2" height="16.6" fill="url(#nbGoldNib)"/>
                    <path d="M98 -8.3 L130 -8.3 L130 -11.4 L99 -10.9" fill="none" stroke="url(#nbGoldNib)" stroke-width="2.1" stroke-linecap="round"/>
                </g>
            </g>
        </svg>
        <div class="nb-writing-title">Pena sedang menuliskan hasil ke buku catatan...</div>
        <div class="nb-writing-sub">Menyusun sketsa grafik &amp; peringkat <strong>{html.escape(method_label)}</strong> untuk <em>“{html.escape(q_short)}”</em></div>
    </div>
    """


def render_hand_drawn_search_charts(hits: list, method: str) -> str:
    """Dua grafik SVG bergaya gambar tangan (kurva skor & komposisi kategori/relevansi)."""
    if not hits:
        return ""

    # 1. Sketsa Kurva Skor Peringkat
    w1, h1, pl, pr, pt, pb = 340, 152, 32, 18, 22, 26
    vals = [float(h.score) for h in hits]
    min_v, max_v = min(vals), max(vals)
    span = max(max_v - min_v, 1e-4)
    pts: list[tuple[float, float, object]] = []
    for i, hit in enumerate(hits):
        x = pl + ((w1 - pl - pr) / 2.0 if len(hits) == 1 else (i / (len(hits) - 1)) * (w1 - pl - pr))
        y = pt + (1.0 - (float(hit.score) - min_v) / span) * (h1 - pt - pb - 14) + 6
        pts.append((x, y, hit))

    poly = " ".join(f"{x:.1f},{y:.1f}" for x, y, _ in pts)
    area = f"{pts[0][0]:.1f},{h1 - pb} {poly} {pts[-1][0]:.1f},{h1 - pb}"
    dots = "".join(
        f'<g><title>#{i + 1} {html.escape(str(hit.doc_id))}: {float(hit.score):.4f}</title>'
        f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{4.5 if i == 0 else 3.5}" '
        f'fill="{"#e59356" if i == 0 else "#3d3127"}" stroke="#fffcf5" stroke-width="1.3"/></g>'
        for i, (x, y, hit) in enumerate(pts)
    )
    pk_x, pk_y, pk_hit = pts[0]

    # 2. Sketsa Batang Kategori & Relevansi
    pol_n = sum(1 for h in hits if str(h.category).lower() == "politik")
    huk_n = sum(1 for h in hits if str(h.category).lower() == "hukum")
    rel_y = sum(1 for h in hits if h.is_relevant is True)
    rel_n = sum(1 for h in hits if h.is_relevant is False)
    bar_items = [
        ("Politik", pol_n, "url(#nbHatchSage)"),
        ("Hukum", huk_n, "url(#nbHatchOchre)"),
        ("Relevan", rel_y, "url(#nbHatchGold)"),
        ("Non-GT", rel_n, "url(#nbHatchCoral)"),
    ]
    w2, h2, p2l, p2b, p2t = 320, 152, 28, 28, 22
    mx = max(1, *(v for _, v, _ in bar_items))
    bw, gap = 42, 22
    bars_svg = ""
    for i, (lbl, val, fill_pat) in enumerate(bar_items):
        bh = (val / mx) * (h2 - p2t - p2b - 12)
        bx = p2l + 18 + i * (bw + gap)
        by = h2 - p2b - bh
        bars_svg += (
            f'<g><title>{lbl}: {val}</title>'
            f'<rect class="nb-draw-bar" style="--bi:{i};" x="{bx}" y="{by:.1f}" width="{bw}" height="{max(bh, 3.0):.1f}" rx="2" '
            f'fill="{fill_pat}" stroke="#3d3127" stroke-width="1.4" filter="url(#nbSketchWobble)"/>'
            f'<text x="{bx + bw / 2:.1f}" y="{by - 5:.1f}" text-anchor="middle" '
            f'font-family="Fira Code,monospace" font-size="11" fill="#221b15">{val}</text>'
            f'<text x="{bx + bw / 2:.1f}" y="{h2 - 9}" text-anchor="middle" '
            f'font-family="Patrick Hand,cursive" font-size="13" fill="#4b3e33">{lbl}</text></g>'
        )

    return f"""
    <svg width="0" height="0" style="position:absolute;pointer-events:none;" aria-hidden="true">
      <defs>
        <filter id="nbSketchWobble" x="-6%" y="-6%" width="112%" height="112%">
          <feTurbulence type="fractalNoise" baseFrequency="0.032" numOctaves="2" seed="11" result="noise"/>
          <feDisplacementMap in="SourceGraphic" in2="noise" scale="1.55" xChannelSelector="R" yChannelSelector="G"/>
        </filter>
        <pattern id="nbHatchSage" width="7" height="7" patternUnits="userSpaceOnUse" patternTransform="rotate(35)">
          <rect width="7" height="7" fill="#9ab095" fill-opacity="0.80"/>
          <line x1="0" y1="0" x2="0" y2="7" stroke="#284d2a" stroke-width="1.2" stroke-opacity="0.32"/>
        </pattern>
        <pattern id="nbHatchOchre" width="7" height="7" patternUnits="userSpaceOnUse" patternTransform="rotate(-35)">
          <rect width="7" height="7" fill="#d29b68" fill-opacity="0.80"/>
          <line x1="0" y1="0" x2="0" y2="7" stroke="#6e3d17" stroke-width="1.2" stroke-opacity="0.32"/>
        </pattern>
        <pattern id="nbHatchGold" width="7" height="7" patternUnits="userSpaceOnUse" patternTransform="rotate(40)">
          <rect width="7" height="7" fill="#e8cd70" fill-opacity="0.82"/>
          <line x1="0" y1="0" x2="0" y2="7" stroke="#785c12" stroke-width="1.2" stroke-opacity="0.32"/>
        </pattern>
        <pattern id="nbHatchCoral" width="7" height="7" patternUnits="userSpaceOnUse" patternTransform="rotate(-42)">
          <rect width="7" height="7" fill="#e49876" fill-opacity="0.80"/>
          <line x1="0" y1="0" x2="0" y2="7" stroke="#7a2a19" stroke-width="1.2" stroke-opacity="0.32"/>
        </pattern>
      </defs>
    </svg>
    <div class="nb-sketch-grid">
      <div class="nb-sketch-card">
        <h4>Sketsa Kurva Skor Peringkat ({html.escape(method)})</h4>
        <svg viewBox="0 0 {w1} {h1}" width="100%" style="display:block;">
          <g filter="url(#nbSketchWobble)">
            <polygon points="{area}" fill="#e8cd70" fill-opacity="0.25"/>
            <line x1="{pl}" y1="{h1 - pb}" x2="{w1 - 10}" y2="{h1 - pb}" stroke="#3d3127" stroke-width="1.6"/>
            <path d="M{w1 - 15} {h1 - pb - 3.5} L{w1 - 8} {h1 - pb} L{w1 - 15} {h1 - pb + 3.5}" fill="none" stroke="#3d3127" stroke-width="1.6"/>
            <line x1="{pl}" y1="{h1 - pb}" x2="{pl}" y2="12" stroke="#3d3127" stroke-width="1.6"/>
            <path d="M{pl - 3.5} 17 L{pl} 10 L{pl + 3.5} 17" fill="none" stroke="#3d3127" stroke-width="1.6"/>
            <polyline class="nb-draw-curve" points="{poly}" fill="none" stroke="#3d3127" stroke-width="2" stroke-linejoin="round" stroke-linecap="round"/>
          </g>
          {dots}
          <text x="{min(pk_x + 12, w1 - 108):.1f}" y="{max(pk_y - 7, 17):.1f}" font-family="Patrick Hand,cursive" font-size="12.5" fill="#6e3d1e">Puncak #1 ({float(pk_hit.score):.3f})</text>
          <text x="{w1 / 2:.1f}" y="{h1 - 6}" text-anchor="middle" font-family="Patrick Hand,cursive" font-size="12.5" fill="#4b3e33">Peringkat #1 → #{len(hits)}</text>
        </svg>
      </div>
      <div class="nb-sketch-card">
        <h4>Sketsa Kategori &amp; Relevansi GT (Top-{len(hits)})</h4>
        <svg viewBox="0 0 {w2} {h2}" width="100%" style="display:block;">
          <g filter="url(#nbSketchWobble)">
            <line x1="{p2l}" y1="{h2 - p2b}" x2="{w2 - 10}" y2="{h2 - p2b}" stroke="#3d3127" stroke-width="1.6"/>
            <path d="M{w2 - 15} {h2 - p2b - 3.5} L{w2 - 8} {h2 - p2b} L{w2 - 15} {h2 - p2b + 3.5}" fill="none" stroke="#3d3127" stroke-width="1.6"/>
            <line x1="{p2l}" y1="{h2 - p2b}" x2="{p2l}" y2="12" stroke="#3d3127" stroke-width="1.6"/>
            <path d="M{p2l - 3.5} 17 L{p2l} 10 L{p2l + 3.5} 17" fill="none" stroke="#3d3127" stroke-width="1.6"/>
          </g>
          {bars_svg}
        </svg>
      </div>
    </div>
    """


def render_hand_drawn_compare_chart(summary_rows: list[tuple[str, int, int, float]]) -> str:
    """Grafik sketsa tangan perbandingan antar metode untuk tampilan Adu Metode."""
    if not summary_rows:
        return ""
    hatch_map = {
        "TF-IDF": "#94a4b3",
        "BM25": "#d29b68",
        "Semantic": "#7ea3c4",
        "Hybrid (RRF)": "#e59356",
    }
    w, row_h = 620, 34
    h = 28 + len(summary_rows) * row_h + 14
    max_val = max(1, *(max(rel, cnt) for _, cnt, rel, _ in summary_rows))
    bars = ""
    for i, (m_name, cnt, rel_cnt, ms) in enumerate(summary_rows):
        y = 22 + i * row_h
        col = hatch_map.get(m_name, "#c9b68f")
        bw_total = max(6.0, (cnt / max_val) * 320.0)
        bw_rel = max(0.0, (rel_cnt / max_val) * 320.0)
        lbl_right = f"{rel_cnt}/{cnt} GT · {ms:.1f} ms" if rel_cnt >= 0 else f"{cnt} hasil · {ms:.1f} ms"
        bars += (
            f'<text x="114" y="{y + 15}" text-anchor="end" font-family="Patrick Hand,cursive" font-size="14" fill="#221b15">{html.escape(m_name)}</text>'
            f'<rect x="122" y="{y + 2}" width="{bw_total:.1f}" height="18" rx="3" fill="{col}" fill-opacity="0.32" stroke="#3d3127" stroke-width="1.3" filter="url(#nbCmpWobble)"/>'
        )
        if bw_rel > 0:
            bars += (
                f'<rect x="122" y="{y + 2}" width="{bw_rel:.1f}" height="18" rx="3" fill="{col}" fill-opacity="0.88" stroke="#3d3127" stroke-width="1.3" filter="url(#nbCmpWobble)"/>'
            )
        bars += f'<text x="{130 + bw_total:.1f}" y="{y + 15}" font-family="Fira Code,monospace" font-size="11" fill="#221b15">{html.escape(lbl_right)}</text>'

    return f"""
    <div class="nb-sketch-card" style="margin:0.55rem 0 0.9rem 0;animation:nbPageTurnIn 440ms cubic-bezier(0.22,1,0.36,1) both;">
      <h4>Sketsa Perbandingan Hasil Adu Metode (Solid = Relevan GT · Transparan = Total Top-K)</h4>
      <svg viewBox="0 0 {w} {h}" width="100%" style="display:block;">
        <defs>
          <filter id="nbCmpWobble" x="-6%" y="-6%" width="112%" height="112%">
            <feTurbulence type="fractalNoise" baseFrequency="0.032" numOctaves="2" seed="14" result="noise"/>
            <feDisplacementMap in="SourceGraphic" in2="noise" scale="1.45" xChannelSelector="R" yChannelSelector="G"/>
          </filter>
        </defs>
        <line x1="122" y1="14" x2="122" y2="{h - 10}" stroke="#3d3127" stroke-width="1.6" filter="url(#nbCmpWobble)"/>
        {bars}
      </svg>
    </div>
    """
