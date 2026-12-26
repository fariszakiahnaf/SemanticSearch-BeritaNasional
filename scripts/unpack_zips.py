"""Helper CLI untuk mengekstrak hasil_tugas3.zip dan data_tugas3.zip ke folder proyek.

Pemakaian:
    python scripts/unpack_zips.py path/ke/hasil_tugas3.zip path/ke/data_tugas3.zip
atau taruh kedua file ZIP di root folder proyek lalu jalankan:
    python scripts/unpack_zips.py
"""

from __future__ import annotations

import sys
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA_DIR = ROOT / "data"
OUTPUT_DIR = ROOT / "output"

DATA_FILES = {
    "dataset_berita_nasional.csv",
    "queries.csv",
    "queries_parafrase.csv",
    "stem_cache.json",
}
OUTPUT_FILES = {
    "embeddings_dokumen.npy",
    "metadata_dokumen.csv",
    "evaluasi_per_query.csv",
    "evaluasi_rata2.csv",
    "sensitivitas.csv",
    "menang_kalah.csv",
    "irisan_skor.csv",
    "dokumen_perlu_diperiksa.csv",
    "top10_semua_metode.csv",
    "fig_evaluasi.png",
    "info.json",
}


def extract_archive(zip_path: Path) -> list[str]:
    DATA_DIR.mkdir(exist_ok=True)
    OUTPUT_DIR.mkdir(exist_ok=True)
    extracted: list[str] = []

    with zipfile.ZipFile(zip_path, "r") as zf:
        for member in zf.infolist():
            if member.is_dir():
                continue
            name = Path(member.filename).name
            if not name or name.startswith("."):
                continue

            if name in OUTPUT_FILES or member.filename.startswith("output/"):
                target = OUTPUT_DIR / name
            elif name in DATA_FILES or member.filename.startswith("data/"):
                target = DATA_DIR / name
            else:
                continue

            with zf.open(member) as src, open(target, "wb") as dst:
                dst.write(src.read())
            extracted.append(str(target.relative_to(ROOT)))

    return extracted


def main() -> None:
    if len(sys.argv) > 1:
        candidates = [Path(arg).expanduser().resolve() for arg in sys.argv[1:]]
    else:
        candidates = sorted(ROOT.glob("*.zip"))

    if not candidates:
        print("Tidak ada file .zip ditemukan. Berikan path file ZIP sebagai argumen.")
        sys.exit(1)

    total = 0
    for zp in candidates:
        if not zp.exists():
            print(f"[SKIP] Tidak ditemukan: {zp}")
            continue
        files = extract_archive(zp)
        print(f"[OK] {zp.name} -> {len(files)} berkas diekstrak:")
        for f in files:
            print(f"     - {f}")
        total += len(files)

    print(f"\nSelesai. Total berkas terpasang: {total}")


if __name__ == "__main__":
    main()
