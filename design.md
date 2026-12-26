# `DESIGN.md` — Analisis Sistem Desain: Interaction Library (`https://library.jjangik.kr/`)

> **Sumber & Metode Audit:** Disusun dari inspeksi langsung situs live `https://library.jjangik.kr/` (*Interaction Library · Jungik Lee*) melalui Chrome DevTools (*computed styles*, aset jaringan `index.html`, `shelf.css?v=177`, `pretendard.css`, `interactions/_shared/stage.css`, `interactions/*/style.css`, `shelf.js?v=316`, `interactions/registry.js?v=92`, `marks.js?v=10`, `sound.js?v=4`, *accessibility snapshot*, serta pengujian desktop `1440×900` dan mobile `390×844`), lalu dievaluasi menggunakan standar **UI/UX Pro Max**. Seluruh nilai warna, tipografi, dimensi, dan perilaku gerak di bawah ini merupakan hasil observasi langsung tanpa fabrikasi token.

---

## 1. Identitas Visual & Konsep Utama

- **Produk & Kreator:** `Interaction Library · Jungik Lee` (di-host di Vercel) — portofolio kurasi berisi **11 prototipe mikro-interaksi** (`01 Drag` hingga `11 Strum`) yang ditampilkan sebagai buku catatan fisik di dalam ruang baca 3D interaktif.
- **Arah Estetika:** **Tactile Architectural Minimalism / Quiet Editorial Study** (selaras dengan kategori *Minimalism & Swiss Style* yang dipadukan dengan spasialitas WebGL). Alih-alih galeri gulir (*scrolling gallery*) konvensional, seluruh viewport adalah ruang Three.js *real-time* (`ACESFilmicToneMapping`, `PCFSoftShadowMap`) yang diterangi lampu gantung kerucut hangat dan cahaya jendela senja dingin, dilapisi HUD tipografi tipis (`Pretendard Variable`), *film grain* SVG halus (`opacity: 0.07; mix-blend-mode: overlay`), dan *vignette* tepi.
- **Motif Visual Khas (Signature Patterns):**
  1. **Metafora Diegetik (Konten Hidup di Objek Fisik):** Tidak ada modal HTML biasa untuk profil/kontak — sampel adalah buku kertas katun bertekstur dengan tinggi organik berbeda-beda; halaman **About** ditenun langsung ke karpet lantai charcoal; halaman **Contact** diukir di pelat belakang kuningan (*spun brushed brass*) sebuah jam meja analog aktif yang berputar 180° saat diklik.
  2. **Wordmark Dua-Bobot (Dual-Weight Contrast):** **Interaction** (`600` SemiBold) dipasangkan dengan **Library** (`300` Light) dalam satu keluarga huruf — muncul konsisten di dinding proyeksi 3D, tenunan karpet *About*, dan tautan `#mark` kiri bawah.
  3. **Garis Penunjuk Arsitektural (Hairline Callouts):** Garis vertikal `1px` warna gading hangat (`.tether` ke atas menuju kartu pratinjau live, `.label .line` ke bawah menuju judul & narasi) terinspirasi plakat museum dan gambar teknik arsitektur.
  4. **Ambient Micro-Life:** Partikel debu melayang halus di kerucut cahaya lampu, *kinetic mobile* kuningan (cakram coral, krem, charcoal), ranting kering dalam vas keramik hijau tua matte, bingkai cetak `Window Seat` (berkaitan dengan poster di sampel `02 Repel`), bola matte putih, kotak arsip, dan jam analog waktu nyata.
- **Dukungan Mode Terang / Gelap:**
  - **Single Dark-Ambient Experience:** Tidak menyediakan sakelar *light/dark mode* OS (emulasi `prefers-color-scheme: light` tidak mengubah warna latar `#0b0a09` / `#0d0b0a` maupun `<meta name="theme-color" content="#0d0b0a">`).
  - **Hook Pencahayaan Dinamis di Kode:** `:root` mengekspos variabel kontras adaptif (`--ink`, `--halo`, `--plate`, `--veil`) dan `shelf.js` mendefinisikan fisika pegas tali lampu (`Di.cord`, `Di.lamp`, `Di.pull`) beserta timing on/off (`Hi = { on: 0.22, off: 0.45 }`). *(Catatan: pemicu raycast langsung pada tali lampu 3D tidak diinspeksi melalui klik DOM biasa.)*

---

## 2. Sistem Warna & Token CSS

### A. CSS Custom Properties Inti (`:root` pada `shelf.css?v=177`)

| Token | Nilai Eksak | Fungsi |
| :--- | :--- | :--- |
| `--fg` | `#f1ece2` | Warna teks/foreground utama (gading hangat / *warm parchment*) |
| `--ink` | `241, 236, 226` | Tuple RGB dari `#f1ece2` untuk komposisi `rgba(var(--ink), α)` |
| `--halo` | `0, 0, 0` | Tuple RGB `#000000` untuk *text-shadow halo* & latar pelat keterbacaan |
| `--plate` | `0` | Pengali opasitas pelat belakang `.label .words` & `.step-hint` (default `0`) |
| `--veil` | `1` | Pengali opasitas lapisan `.vignette` (default `1`) |

### B. Permukaan, Latar Belakang & Overlay

| Peran | Nilai Eksak (Hex / RGBA) | Selector / Sumber |
| :--- | :--- | :--- |
| Latar dasar halaman | `#0b0a09` | `html, body`, `.curtain:before` |
| Latar kanvas WebGL & theme-color | `#0d0b0a` | `scene.background`, `<meta name="theme-color">` |
| Vignette viewport | `radial-gradient(120% 90% at 45% 42%, #0000 45%, rgba(0,0,0,0.5)), linear-gradient(180deg, #0000 72%, rgba(8,6,5,0.72))` | `.vignette` (diskalakan `--veil`) |
| Tombol kontras tinggi & kursor | `#ffffff` (hover: `#ecebe7`) | `#close`, `.cursor-tag:before` |
| Teks gelap di permukaan putih | `#161412` | `#close`, `.cursor-tag span` |
| Pil kaca buram gelap (*frosted pill*) | `#0c0c0e9e` (`rgba(12, 12, 14, 0.62)`) + `backdrop-filter: blur(8px)` | `.in-hint:before`, `.cursor-tag.is-back:before` |
| Panel teks aksesibel (*Plain-Words*) | `#120f0cf0` (`rgba(18, 15, 12, 0.94)`) | `section#plain` (`.plain`) |
| Pelat belakang `.step-hint` | `rgba(18, 15, 12, calc(0.62 * var(--plate, 0)))` | `.step-hint` |
| Stage `01 Drag` | `#111111` (teks `#ffffff`, overlay `linear-gradient(to top, #0000008c, #0000001a 40%, #0000000d)`, loader track `#ffffff26`, fill `#ffffff`, `%` `#ffffff66`) | `.i2dg` (`infinite-2d-grid/style.css`) |
| Stage `02 Repel` | `#0d0d0f` (teks `#f0eee8`, hint `#0d0d0fb8`) | `.cwk` (`cursor-wake/style.css`) |
| Stage `03 Skew` | `#0c0c0e` (teks `#f0eee8`, hint `#f0eee899`) | `.vrl` (`velocity-reel/style.css`) |
| Default stage bersama | Teks `#f0eee8`, hint `#f0eee89e` | `.ixs` (`_shared/stage.css`) |

### C. Hirarki Opasitas Tinta Gading (`#f1ece2` / `rgb(241, 236, 226)`)

Pengendalian kontras dilakukan lewat skala opasitas satu warna tinta hangat agar tidak pernah terasa "abu-abu mati":

| Level | Nilai | Penggunaan |
| :--- | :--- | :--- |
| `100%` | `#f1ece2` | Menu aktif & garis bawah `::after`, ikon view aktif, `#labelName`, tautan `.plain a` |
| `92%` | `#f1ece2eb` | Label `.cursor-tag.is-back span` |
| `88%` | `#f1ece2e0` | Teks pil petunjuk `.in-hint` |
| `86%` | `#f1ece2db` | Judul `.curtain p`, teks isi `.plain` |
| `82%` | `rgba(241, 236, 226, 0.82)` | Wordmark kiri bawah `.mark` |
| `80%` | `rgba(241, 236, 226, 0.80)` | Deskripsi `.label p` (override aktif), garis `1px` `.label .line`, `.tether`, `.link` |
| `72%` | `#f1ece2b8` | Petunjuk langkah `.step-hint` |
| `70%` | `rgba(241, 236, 226, 0.70)` | Tombol `.menu button` default (`About`, `Contact`) |
| `62%` | `rgba(241, 236, 226, 0.62)` | Deklarasi dasar `.label p` (ditimpa menjadi `0.80` di bawahnya) |
| `50%` | `#f1ece280` | Subjudul huruf kapital `.plain h2` |
| `46%` | `#f1ece275` | Penghitung persentase `.curtain i` |
| `35%` | `opacity: 0.35` | Ikon tombol view tidak aktif (`.views button`) |

### D. Border, Ring, Shadow & Legibility Halo

- **Bayangan tombol `#close` & `.cursor-tag`:** `0 0 0 1px #0000000f, 0 2px 10px #00000029`
- **Cincin tepi `.cursor-tag.is-back:before`:** `0 0 0 1px #f1ece214`
- **Kartu pratinjau live mengambang (`.tile.is-card`, `.card-back`):**
  `0 calc(18px / var(--k, .2)) calc(50px / var(--k, .2)) rgba(0, 0, 0, calc(.55 * var(--sh, 1))), 0 0 0 calc(1px / var(--k, .2)) rgba(241, 236, 226, calc(.14 * var(--sh, 1)))`
- **Text-Shadow Pelindung Keterbacaan di Atas 3D:**
  - `.menu button`, `.mark`: `0 1px 12px rgba(0, 0, 0, 0.7)`
  - `.row`: `0 1px 12px rgba(0, 0, 0, 0.6)`
  - `.label h2`, `.label p`: `0 1px 14px rgba(0, 0, 0, 0.9), 0 0 3px rgba(0, 0, 0, 0.7)`
  - `.step-hint`: `0 1px 10px rgba(0, 0, 0, 0.9), 0 0 2px rgba(0, 0, 0, 0.8)`
  - `body.has-opening .curtain i`: `0 1px 10px rgba(0, 0, 0, 0.8)`
- **Focus Ring Keyboard:** `#close:focus-visible { outline: 2px solid #fff; outline-offset: 3px; }`

### E. Palet Material Arsitektur Ruang 3D (`shelf.js` objek `ee`)

| Material / Cahaya | Kode Hex Eksak | Karakter Visual |
| :--- | :--- | :--- |
| Dinding plaster atas (`ee.wall`) | `#74736b` (dasar), `#5c5b54` (bayangan), `#8b8a82` (sorotan) | Abu-abu zaitun plaster hangat |
| Panel wainscoting bawah (`ee.dado`) | `#3d4a47`, `#35413e` | Hijau hutan-slate redup |
| Rak kayu walnut (`ee.wood`) | `#463829`, `#1a120b`, `#75614a`; panel belakang (`ee.woodBack`): `#2a2018`, `#0f0906`, `#433527`; celah: `#1a100a` | Kayu walnut gelap hangat |
| Lantai papan kayu (`ee.floor`) | `#3a2c23`, `#150e0a`, `#57453a`; celah (`ee.floorGap`): `#0b0807` | Papan kayu tua |
| Karpet lantai (`ee.rug`) | `#46454a`, `#2c2b2f` (anyaman charcoal), `#c9b68f` (lis emas antik) | Tekstil anyaman hangat |
| Pencahayaan ruang | Lampu gantung (`ee.lamp`): `#ffc994` (power `46`), pendar `#ffb884` (`34`); pantulan kayu (`ee.bounce`): `#d79a68` (`26`); langit (`ee.sky`): `#9fb0cf` / `#33261c` (`0.9`); kaca jendela (`ee.pane`): `#8fb0ee` (`0.085`); *cool fill* (`ee.fill`): `#7f9fd6` (`0.85`) | Kontras hangat lampu vs dingin senja |
| Detail kuningan & kertas | Kuningan (`ee.gilt`): `#c2a25e`; krem (`ee.cream`): `#d5cdbc`; teks dinding (`ee.words.ink`): `#d6cdb9`; pinggir halaman: `#e9e1cf` & garis `#b9ad95`; serat kertas: `#ececec` + bintik `#6b4a22`, `#4a3418`, `#ffffff` | Aksen alat tulis museum |
| Buku referensi dekoratif (`ee.books`, 13 warna) | `#2f2620`, `#1f272c`, `#33201c`, `#262d23`, `#3f3524`, `#18181b`, `#3b332b`, `#272c3f`, `#45403a`, `#3d2a1f`, `#221e1b`, `#33291f`, `#2b2f28` | Warna arsip gelap & tenang |
| 11 Buku Interaktif (`So`) | `#a98a5a` (ochre hangat), `#97784b` (tan antik) teramati langsung; buku 03–11 secara visual membentuk spektrum alat tulis hangat (*ochre, oatmeal, terracotta peach, vanilla, sage pucat, marigold, stone white, honey amber, alabaster, melon, chamomile*). | *(Catatan: literal hex untuk indeks 03–11 terpotong di tengah pratinjau `shelf.js` sehingga tidak direka-reka.)* |

---

## 3. Sistem Tipografi

- **Keluarga Huruf Tunggal (Single-Family System):** **`Pretendard Variable`** (v1.3.9, SIL OFL, self-hosted di `/fonts/pretendard/pretendard.css`), rentang bobot variabel `45–920`, dengan `font-display: block` agar layar pembuka tidak pernah mengalami *FOUT* (*Flash of Unstyled Text*). Dipecah menjadi 92 irisan `unicode-range` `.woff2` (hanya 6 subset dimuat sesuai karakter aktif: `subset.91` preloaded + `71, 87, 79, 82, 88`).
- **Token Font (`:root`):**
  ```css
  --sans: "Pretendard Variable", "Helvetica Neue", Helvetica, Arial, sans-serif;
  --serif: var(--sans);
  --serif-weight: 600;
  --serif-slant: 300;
  ```
  - Smoothing global: `-webkit-font-smoothing: antialiased`
  - Fallback pada stage sampel: `infinite-2d-grid` memakai `var(--sans, "Outfit", system-ui, sans-serif)`; `cursor-wake`, `velocity-reel`, dan `_shared/stage.css` memakai `var(--sans, "Space Mono", monospace)`.

### Skala Tipografi Eksak

| Elemen / Peran | Ukuran Desktop | Mobile / Narrow | Weight | Line-Height | Letter-Spacing | Catatan |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| Judul Tirai Pembuka (`.curtain p`) | `22px` | `22px` | `600` | `1` | `-0.02em` | `#f1ece2db` |
| Judul Callout Buku (`.label h2`) | `19px` | `17px` (`<=760px`) | `500` | `normal` (`~22.67px`) | `-0.02em` (`-0.38px`) | Dual black halo shadow |
| Wordmark Brand (`.mark`) | `18px` | `16px` (`<=760px`) | `600` (`<b>`) / `300` (`<span>`) | `1.04` (`18.72px` / `16.64px`) | `-0.03em` (`-0.54px` / `-0.48px`) | Grid tumpuk 2 baris |
| Judul Panel Aksesibel (`.plain h1`) | `18px` | `18px` | `600` | `1.55` (`27.9px`) | `normal` | `margin-bottom: 0.5em` |
| Judul Kartu Foto (`01 Drag`) | `16px` | `13px` (`<=768px`), `12px` (`<=480px`) | `500` | inherited | `-0.2px` | `.i2dg .grid-item-title` |
| Deskripsi Callout Buku (`.label p`) | `15px` | `14px` (`<=760px`) | `400` | `1.5` | `normal` | `text-wrap: pretty`; margin atas `0.7rem` (`0.4rem` mobile) |
| Navigasi Atas (`.menu`) | `14px` | `14px` | `500` | `normal` | `-0.01em` (`-0.14px`) | `padding: 0.35em 0` |
| Isi Panel Aksesibel (`.plain`) | `14px` | `14px` | `400` | `1.55` (`21.7px`) | `normal` | Tautan bergaris bawah (`text-underline-offset: 0.18em`) |
| Pil Petunjuk & Kursor (`.in-hint`, `.step-hint`, `.cursor-tag span`) | `13px` | `12px` (`<=760px` pada `.in-hint`) | `500` | `1.5` (pil) / `1` (kursor) | `normal` | `white-space: pre-line` pada `.step-hint` |
| Header Seksi `.plain h2` | `11px` | `11px` | `600` | `1.55` (`17.05px`) | `0.18em` (`1.98px`) | `uppercase`, `#f1ece280` |
| Micro-Hint & Tag Stage | `11px` | `10px` (`<=768px`), `9px` (tag) | `500` / `400` | inherited | `0.14em` / `1px` | `uppercase` |
| Counter Progres (`.curtain i`) | `10.5px` | `10.5px` | `500` | `1` | `0.26em` | `font-variant-numeric: tabular-nums`, `#f1ece275` |

---

## 4. Arsitektur Tata Letak, Grid & Spasi

- **Viewport Spasial Terkunci (Zero Document Scroll):** `html, body { height: 100%; overflow: hidden; touch-action: none; }`. Tidak ada guliran vertikal dokumen, tidak ada sidebar tradisional, dan tidak ada footer HTML. Seluruh antarmuka memakai HUD sudut (*corner anchors*) di atas kanvas `100vw × 100vh`.
- **Skala Lapisan `z-index`:**
  1. `#room` (`fixed; inset: 0`) — kanvas WebGL 3D *full-bleed*
  2. `.vignette` & `.grain` (`fixed; pointer-events: none`) — lapisan atmosfer & film grain
  3. `main#page` & `#tiles` (`fixed; inset: 0`) — label callout, garis tether, dan panggung interaksi live
  4. `.in-hint` (`z-index: 4`) — pil petunjuk interaksi bawah-tengah
  5. `#close` (`z-index: 5`) — tombol tutup melingkar kanan-atas di dalam stage
  6. `nav.menu`, `#views`, `a#mark` (`z-index: 6`) — navigasi sudut persisten
  7. `.cursor-tag` (`z-index: 8`) — lencana kursor melingkar `68px × 68px`
  8. `.curtain` (`z-index: 30`) — tirai pembuka / loading
  9. `section#plain` (`z-index: 40`) — direktori teks aksesibel yang muncul saat fokus keyboard
- **Geometri & Ritme Spasi HUD Sudut:**
  - **Kiri Atas (`nav.menu` — `About`, `Contact`):** `left: 32px; top: 24px` (`<=760px`: `20px / 16px`), `display: flex; gap: 1.7em` (`23.8px`).
  - **Kanan Atas (`#views` — `The shelf` / `A list`):** sepasang tombol ikon `36px × 30px` (`display: grid; place-items: center`).
  - **Kiri Bawah (`a#mark`):** `left: 32px; bottom: 28px` (`<=760px`: `20px / 20px`); disembunyikan rapi saat mode `A list`.
  - **Kanan Atas Stage (`#close`):** `top: 22px; right: 28px; width: 44px; height: 44px` (memenuhi standar sentuh `>=44px`).
  - **Bawah Tengah (`.in-hint`, `.step-hint`):** `left: 50%; bottom: 28px` (`<=760px`: `22px`), `max-width: calc(100vw - 40px)`, padding `0.55em 1.2em` / `0.55em 1.5em`.
  - **Callout Buku (`.label`):** `width: min(25em, 70vw)` (`400px` pada `1440px`), `.line` `1px × 11vh`, `.words` `margin: 0.5rem 0 0 -1rem; padding: 0.6rem 1rem 0.9rem`.
  - **Panel Aksesibel (`#plain`):** `left: 32px; top: 64px; width: min(30em, calc(100vw - 64px)); max-height: calc(100vh - 96px); padding: 18px 20px`.
- **Dua Mode Grid Browsing:**
  1. **The Shelf (Default):** 11 punggung buku interaktif tersusun linear kiri-ke-kanan pada kompartemen rak kiri atas.
  2. **A List (`.rows.is-covers`):** Galeri sampul 3D horizontal di atas ruang rak yang diredupkan (`dim: 0.92`). Pada `1440×900`, tombol `button.row` memiliki *pitch* konstan `716.1px` (`x = 86.4px, 802.5px, 1518.7px`), lebar `477px`, jarak horizontal `~239px`, dan tinggi organik berbeda per buku (`704px`, `738px`, `691px`, rasio potret `~2:3`). Di `390×844`, 1 sampul utama memenuhi kiri-tengah dengan tepi sampul berikutnya mengintip di sisi kanan (*peek affordance*).
- **Sistem Border Radius:** `0.9px` (bilah SVG ikon), `6px` (`.label .words`, `.rows.is-covers .row`), `8px` (`#plain`), `10px` efektif layar (`.tile.is-card` via `calc(var(--r, 10px) / var(--k, .2))`), `100px` / `40px` / `28px` (ubin foto `01 Drag` di desktop/tablet/mobile), `50%` (`#close`, `.cursor-tag`), `999px` (pil `.in-hint`, `.step-hint`).

---

## 5. Komponen Inti, Ikonografi & Bahasa Gerak (Motion System)

### A. Ikonografi (100% Vektor SVG & Canvas — Nol Emoji)
- **`The shelf` (`20×20` SVG):** 3 persegi panjang vertikal membulat menyerupai punggung buku (`width: 3.4`, tinggi `12.3 / 14.22 / 11.01`, `rx: 0.9`, solid `currentColor`).
- **`A list` (`20×20` SVG):** 3 bilah horizontal membulat (`14 × 3`, `rx: 0.9`, solid `currentColor`).
- **Tombol `#close` (`24×24` SVG dirender `27×27px`):** Silang tipis (`stroke-width: 2; stroke-linecap: round`). Hover mengubah latar `#fff → #ecebe7` dan memutar ikon `90deg` memakai kurva pegas 29-titik `linear(...)` (`0.5s`, fallback `cubic-bezier(.34,1.56,.64,1)`).
- **Audio (`#sound` & `sound.js`):** Ikon gelombang sinus `28×12` SVG + Web Audio API (efek *book-riffle*, *page-turn*, *close-book* MP3), saat ini nonaktif/tersembunyi di UI live.
- **Ilustrasi Gestur (`marks.js`):** Penunjuk tangan putih Canvas 2D dengan jejak gerak halus untuk 10 gestur (`drag`, `move`, `scroll`, `sideways`, `hold`, `circle`, `throw`, `draw`, `pinch`, `pass`).

### B. Bahasa Gerak & Kurva Easing
- **Token Easing CSS:**
  - `--out: cubic-bezier(.33, 1, .68, 1)` (`0.2s–0.7s`) — masuk & umpan balik responsif
  - `--in-out: cubic-bezier(.65, 0, .35, 1)` (`1s–1.3s`) — transisi kamera & tirai ruang
- **Mesin Animasi:** GSAP `3.12.5` + `Observer` + solver pegas kustom (`shelf.js` `Di`) untuk paralaks kamera, tarikan buku, ayunan tali lampu, *kinetic mobile*, dan sisiran karpet.
- **Koreografi Komponen:**
  - `.menu button:after`: garis bawah `1px` dengan `scaleX(0) → scaleX(1)` (`transform-origin: left`, `0.2s var(--out)`).
  - `.label`: garis `.line` tumbuh vertikal (`0.7s`), lalu `h2` (`delay: 0.3s`) dan `p` (`delay: 0.4s`) muncul naik dari `translateY(6px)`.
  - `.cursor-tag`: lencana melingkar `68px` berskala `0 → 1` (`0.3s var(--out)`), menggantikan kursor sistem (`cursor: none !important`) saat aktif.

### C. Enam Tampilan Sekunder & Status Interaktif
1. **Buku Terpilih / Pratinjau (`ArrowRight` di rak):** Buku meluncur maju; `.tether` `1px` ke atas menambat kartu pratinjau live interaktif (`.tile.is-card`) di atas lis rak; `.label .line` ke bawah menampilkan judul & narasi editorial.
2. **Stage Fullscreen `#drag` (*Infinite 2D Grid*):** Dinding `#111` berisi ubin foto `500×500px` (`border-radius: 100px`) dengan inersia geser 2D, tombol `#close` kanan-atas, dan pil kaca *"Drag in any direction · let go, and it glides on"* yang otomatis memudar setelah dipakai (`body.is-in.is-used`).
3. **Stage Fullscreen `#repel` (*Cursor Wake*):** Dinding `#0d0d0f` grid `6×3` berisi 18 poster bergaya risograph (*Quiet Hours* series: `Salt`, `Understudy`, `The Orchard`, `Window Seat`, dsb.) dengan pil *"Move to push · rest to open"* dan keluar mulus lewat `Esc`.
4. **Tampilan `About`:** Kamera 3D menukik *top-down* ke karpet lantai charcoal yang menenun manifesto & hak cipta langsung di tekstur kain (`rug/words.png` lanskap / `rug/words-tall.png` potret).
5. **Tampilan `Contact`:** Kamera memperbesar jam meja kuningan yang berputar 180° (`2.5 turns`, `2.2s`) memperlihatkan ukiran `"Hello."`, bio singkat, dan `jjangikk@gmail.com`.
6. **Mode `A list` & Panel Aksesibel `#plain`:** Sampul kertas katun berbintik (judul kiri-atas, subjudul, garis pendek, indeks `01`–`11` kiri-bawah, imprint `INTERACTION LIBRARY` kanan-bawah) + overlay `#plain` berbasis fokus keyboard (`Tab`) yang menyediakan tautan `#hash` langsung ke semua 11 sampel, About, dan `mailto:`.

---

## 6. Evaluasi UI/UX Pro Max (Kekuatan & Temuan Audit)

Evaluasi berikut memetakan observasi langsung terhadap prioritas **UI/UX Pro Max** (Accessibility → Touch → Performance → Style → Layout → Typography → Animation):

| Prioritas UI/UX Pro Max | Penilaian | Kekuatan Teramati | Temuan / Area Perbaikan |
| :--- | :--- | :--- | :--- |
| **1. Accessibility (CRITICAL)** | Sangat Baik (dengan catatan) | Pola `section#plain` (*focus-within reveal*) adalah praktik terbaik *fallback* kanvas WebGL; `role="img"` + `aria-label`, `aria-live="polite"`, `aria-pressed`, navigasi `Arrow`/`Esc`, `focus-visible` `2px solid #fff`, dukungan `prefers-reduced-motion`. | 1) Saat `#plain` terbuka (`top: 64px; max-height: calc(100vh - 96px); z-index: 40`), tepi bawahnya menimpa `#mark` (`bottom: 28px; z-index: 6`).<br>2) Teks taupe pada karpet gelap *About* dan tombol view nonaktif (`opacity: 0.35`) memiliki kontras editorial rendah.<br>3) Pastikan loop kamera Three.js & *dust motes* juga berhenti penuh saat `prefers-reduced-motion: reduce`. |
| **2. Touch & Interaction (CRITICAL)** | Baik | `#close` berukuran `44×44px`; perangkat sentuh otomatis mengganti copy hint (*"Tap the page to open it..."*); gestur drag/scroll terisolasi bersih (`touch-action: none`). | Target tombol `#views` (`36×30px`) masih di bawah rekomendasi sentuh minimum `44×44px` di layar mobile. |
| **3. Performance (HIGH)** | Perlu Perhatian | Menggunakan `font-display: block` terpecah 92 irisan `unicode-range`, tirai progres `.curtain`, serta hook `html.lite` untuk mematikan `.grain`. | Muatan awal mencapai **163 permintaan jaringan** (Three.js, GSAP, 6 irisan font, 11 modul sampel, 60+ `.webp`) dengan beban GPU WebGL cukup berat; pertimbangkan *lazy-load* aset sampel hanya saat buku dipilih/dibuka. |
| **4. Style Selection (HIGH)** | Luar Biasa | Koherensi material ekstrem (nol emoji, satu keluarga huruf, satu tinta gading, palet alat tulis hangat yang tak bertabrakan dengan warna panggung sampel). | — (referensi kelas atas untuk arah seni *quiet editorial*). |
| **5. Layout & Responsive (HIGH)** | Baik (1 bug minor) | Adaptasi kamera 3D di `390×844` membingkai 11 punggung buku tanpa *horizontal scroll*, mengganti tekstur karpet ke `words-tall.png`, dan memberi *peek* sampul berikutnya di `A list`. | **Bug teramati di `1440×900`:** setelah keluar dari `#drag` (`Esc`) lalu menarik buku dengan `ArrowRight`, `div#label` jatuh di `top: 771.88px` dengan tinggi `173.35px` (`bottom: 945.23px`), memotong baris terakhir deskripsi di bawah batas `900px`. Perlu *clamping* vertikal (`min(y, 100vh - height - 24px)`). |
| **6. Typography & Color (MEDIUM)** | Sangat Baik | `Pretendard Variable` dengan kontras bobot `600` vs `300`, `text-wrap: pretty`, `tabular-nums` pada counter, dan *text-shadow* halus yang menjaga keterbacaan di atas tekstur 3D. | Hindari menaruh teks kecil `< 12px` di luar label aksen uppercase (`11px` `.plain h2` masih wajar sebagai kicker). |
| **7. Animation & Discoverability (MEDIUM)** | Sangat Baik | Easing konsisten (`--out`, `--in-out`), kurva pegas 29-titik yang taktil, serta umpan balik progresif (`.in-hint` menghilang begitu user mulai berinteraksi). | Pintasan keyboard (`ArrowLeft`/`ArrowRight`) dan interaksi properti 3D bersifat eksploratif tanpa petunjuk awal (*signifier*) ringan. |

---

## 7. Blueprint Token Siap Pakai (Adaptasi Gaya *Interaction Library*)

Jika gaya **Quiet Editorial Study** dari `https://library.jjangik.kr/` ingin diadaptasi ke aplikasi web (termasuk tema gelap opsional atau redesign **TKI Semantic Search Studio** di Streamlit), berikut token inti yang dapat langsung dipakai:

```css
:root {
  /* Palette: Warm Obsidian & Parchment Ivory */
  --bg-canvas: #0b0a09;
  --bg-stage: #0d0b0a;
  --surface-panel: rgba(18, 15, 12, 0.94);
  --surface-glass: rgba(12, 12, 14, 0.62);
  --surface-high-contrast: #ffffff;
  --surface-high-contrast-hover: #ecebe7;

  /* Ink Hierarchy (Warm Ivory #f1ece2) */
  --ink-rgb: 241, 236, 226;
  --fg-primary: #f1ece2;
  --fg-body: rgba(var(--ink-rgb), 0.86);
  --fg-secondary: rgba(var(--ink-rgb), 0.72);
  --fg-muted: rgba(var(--ink-rgb), 0.50);
  --fg-on-light: #161412;

  /* Architectural Accents (Derived from Study Room) */
  --accent-brass: #c2a25e;       /* Gilt brass highlight */
  --accent-ochre: #a98a5a;       /* Warm stationery accent */
  --accent-dado: #3d4a47;        /* Muted slate-forest surface */
  --accent-lamp: #ffc994;        /* Soft warm highlight */
  --border-hairline: rgba(var(--ink-rgb), 0.16);
  --border-tether: rgba(var(--ink-rgb), 0.80);

  /* Typography */
  --font-sans: "Pretendard Variable", "Fira Sans", -apple-system, BlinkMacSystemFont, sans-serif;
  --weight-strong: 600;
  --weight-regular: 400;
  --weight-light: 300;

  /* Radii & Motion */
  --radius-card: 10px;
  --radius-panel: 8px;
  --radius-pill: 999px;
  --ease-out: cubic-bezier(0.33, 1, 0.68, 1);
  --ease-in-out: cubic-bezier(0.65, 0, 0.35, 1);
  --shadow-floating: 0 18px 50px rgba(0, 0, 0, 0.55), 0 0 0 1px rgba(241, 236, 226, 0.14);
}
```

### Prinsip Utama yang Bisa Diadopsi ke Proyek Web Kita
1. **Satu Warna Tinta Hangat + Skala Opasitas (`#f1ece2` 100% / 86% / 72% / 50%)** — jauh lebih elegan dan harmonis dibanding mencampur banyak kode abu-abu dingin.
2. **Dual-Weight Wordmark (`600` + `300`)** — memberi identitas editorial kuat tanpa menambah bobot unduhan font kedua (mis. **Semantic** `600` + **Search** `300`).
3. **Garis `1px` Arsitektural & Pil Kaca Buram (`backdrop-filter: blur(8px)`)** — membingkai informasi metadata dan petunjuk penggunaan tanpa membuat antarmuka terasa penuh kotak berat.
4. **Aksesibilitas Tanpa Kompromi** — selalu sediakan *focus-visible* kontras tinggi (`2px solid #fff`), ukuran sentuh `>=44px`, hormati `prefers-reduced-motion`, dan hindari pemotongan tepi bawah viewport (*clamping*).
