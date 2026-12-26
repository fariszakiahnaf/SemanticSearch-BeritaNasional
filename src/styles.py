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

        /* Tombol bergaya kertas & stempel tinta (target sentuh >= 44px) */
        .stButton > button {
            min-height: 44px !important;
            border-radius: 9px !important;
            font-family: var(--hand-body) !important;
            font-size: 0.98rem !important;
            font-weight: 600 !important;
            letter-spacing: 0.01em !important;
            transition: background-color 180ms var(--out), transform 180ms var(--out), box-shadow 180ms var(--out) !important;
            cursor: pointer !important;
        }
        .stButton > button[kind="primary"] {
            background-color: #e3b378 !important;
            color: #221b15 !important;
            border: 1.8px solid #3d3127 !important;
            box-shadow: 2px 3px 0 #3d3127 !important;
        }
        .stButton > button[kind="primary"]:hover {
            background-color: #d99f5b !important;
            color: #16100a !important;
            transform: translateY(-1px) !important;
        }
        .stButton > button[kind="secondary"] {
            background-color: #fffaf0 !important;
            color: #221b15 !important;
            border: 1.6px solid #3d3127 !important;
            box-shadow: 1.5px 2px 0 rgba(61, 49, 39, 0.35) !important;
        }
        .stButton > button[kind="secondary"]:hover {
            background-color: #f0e3ca !important;
            border-color: #221b15 !important;
            color: #16100a !important;
            transform: translateY(-1px) !important;
        }
        .stButton > button p {
            color: inherit !important;
            font-family: var(--hand-body) !important;
            font-size: 0.98rem !important;
            font-weight: 600 !important;
        }

        /* Input, Selectbox, MultiSelect, Slider & Checkbox bergaya sketsa buku */
        div[data-baseweb="input"] > div,
        div[data-baseweb="select"] > div,
        div[data-baseweb="base-input"] > textarea {
            background-color: #fffcf5 !important;
            border: 1.8px solid #3d3127 !important;
            color: #221b15 !important;
            border-radius: 8px !important;
            box-shadow: 2px 2px 0 rgba(61, 49, 39, 0.16) !important;
        }
        div[data-baseweb="input"] input,
        div[data-baseweb="base-input"] textarea {
            color: #221b15 !important;
            -webkit-text-fill-color: #221b15 !important;
            font-family: var(--book-serif) !important;
            font-size: 0.96rem !important;
        }
        div[data-baseweb="input"] input::placeholder {
            color: #6e5f52 !important;
            -webkit-text-fill-color: #6e5f52 !important;
        }
        div[data-baseweb="select"] span,
        div[data-baseweb="select"] div,
        div[data-baseweb="select"] svg {
            color: #221b15 !important;
            fill: #221b15 !important;
        }
        /* Dropdown popover / menu (penting karena config.toml base=dark) */
        div[data-baseweb="popover"],
        ul[data-baseweb="menu"],
        ul[role="listbox"] {
            background-color: #fffaf0 !important;
            color: #221b15 !important;
            border: 1.5px solid #3d3127 !important;
            border-radius: 8px !important;
        }
        ul[role="listbox"] li,
        ul[data-baseweb="menu"] li {
            color: #221b15 !important;
            background-color: transparent !important;
            font-family: var(--book-serif) !important;
        }
        ul[role="listbox"] li:hover,
        ul[role="listbox"] li[aria-selected="true"] {
            background-color: #ecdab9 !important;
            color: #221b15 !important;
        }
        /* MultiSelect tag chips */
        span[data-baseweb="tag"] {
            background-color: #e8d5b3 !important;
            color: #221b15 !important;
            border: 1px solid #3d3127 !important;
            border-radius: 6px !important;
        }
        span[data-baseweb="tag"] span,
        span[data-baseweb="tag"] svg {
            color: #221b15 !important;
            fill: #221b15 !important;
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
