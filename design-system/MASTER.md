# Design System: Semantic Library — Quiet Editorial Study

Diadaptasi dari [design.md](file:///d:/Kuliah/Semester%207/Temu%20Kembali%20Informasi/project_webSystemInfor/design.md) (`https://library.jjangik.kr/`) dan dikalibrasi mengikuti standar aksesibilitas **UI/UX Pro Max** untuk aplikasi web penelitian **Tugas 3 – Temu Kembali Informasi (Kelompok 16)**.

## Visual Direction
- **Konsep:** *Tactile Architectural Minimalism / Quiet Editorial Study* (Single Dark Study Mode).
- **Wordmark:** **Semantic** (`600` SemiBold) **Library** (`300` Light) — satu keluarga huruf `Pretendard Variable` + `Fira Code` (`tabular-nums`).
- **Motif Khas:** Pendar lampu meja hangat (`#ffc994`), film grain SVG ultra-halus (`opacity: 0.035`), rak buku walnut 4 metode (`01`–`04`) + garis penunjuk vertikal `1px`, pil kaca buram (`blur(8px)`), kartu manifesto charcoal (*About*), pelat kuningan Kelompok 16 (*Contact*), dan kartu sampul kertas arsip (*A List*) untuk korpus 300 berita.

## Color Tokens (WCAG AA >= 4.5:1 Terverifikasi di `#141210`)
- **Canvas / Surface:** `#0B0A09` (canvas), `#141210` (elevated card/plot), `#1C1916` (hover), `#242327` (rug card), `#2E241B` (walnut shelf).
- **Warm Ivory Ink:** `#F1ECE2` (`100%`), `rgba(241,236,226,0.88)` (body), `0.74` (secondary), `0.56` (uppercase label).
- **Architectural Accents:** `#C2A25E` (gilt brass), `#C9B68F` (antique parchment), `#FFC994` (pendant warmth), `#3D4A47` (dado slate-forest).
- **Research Methods (Dark-Calibrated):**
  - `TF-IDF`: `#A8B3BE`
  - `BM25`: `#C9B68F`
  - `Semantic`: `#6DA3FF`
  - `Hybrid (RRF)`: `#F09A49`

## Accessibility & Anti-Regression Safeguards
- Nol emoji sebagai ikon UI (100% inline SVG, termasuk ikon `shelf-view` dan `list-view`).
- Target sentuh minimum `44px` (`min-height: 44px` pada tombol navigasi, view switcher, dan preset).
- Focus ring keyboard jelas (`2px solid #F1ECE2; outline-offset: 2px`).
- Tanpa WebGL berat (waktu muat cepat di Streamlit Cloud) & tanpa kliping teks (`height: auto`, `max-width: 72ch`).
- Mendukung penuh `@media (prefers-reduced-motion: reduce)`.
