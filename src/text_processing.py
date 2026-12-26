"""Prapemrosesan teks Tugas 2 (Klasik) dan Tugas 3 (Semantic Search).

Menjaga kesesuaian rumus dan aturan 100% identik dengan Tugas3_Semantic_Search.ipynb:
- Semantic Search: pembersihan ringan (hanya buang dateline ANTARA & URL; imbuhan & stopword tetap utuh).
- TF-IDF & BM25: case folding, normalisasi singkatan (ABBREV), stopword Sastrawi + NEWS_STOP (- 'tanpa'),
  serta stemming Sastrawi dengan dukungan stem_cache.json.
"""

from __future__ import annotations

import json
import re
from pathlib import Path

DATELINE_RE = re.compile(r"^\s*[A-Z][\w .,'/-]{0,60}\(ANTARA\)\s*[-–—]\s*")
URL_RE = re.compile(r"https?://\S+|www\.\S+")

NEWS_STOP = set(
    """kata ujar ucap tutur jelas mengatakan menyatakan menjelaskan katanya ujarnya ucapnya tuturnya jelasnya
    sebut menyebutkan senin selasa rabu kamis jumat sabtu minggu pihak pihaknya tersebut nya akan lebih satu tahun hari kali
    bahkan salah sejumlah banyak baik terus yakin sangat kita kami kamu beliau pak bapak ibu bu rp""".split()
)

# Fallback daftar stopword inti Bahasa Indonesia jika paket Sastrawi belum terpasang
_FALLBACK_ID_STOP = set(
    """yang untuk pada ke para namum menurut antara di dalam dan dari dengan atau sebagai oleh tidak ini itu
    adalah juga sudah saya kami kita mereka dia ia ada telah akan bisa dapat harus agar karena namun tetapi
    sedangkan jika bila bahwa seperti hingga sampai saat waktu setelah sebelum selama atas bawah tentang
    terhadap melalui secara masih hanya belum pun serta lah kah tah dong deh nih sih ya""".split()
)

ABBREV: dict[str, str] = {
    "karhutla": "kebakaran hutan lahan",
    "judol": "judi online",
    "daring": "online",
    "ojol": "ojek online",
    "napi": "narapidana",
    "wbp": "warga binaan pemasyarakatan",
    "ri": "indonesia",
    "pn": "pengadilan negeri",
    "ma": "mahkamah agung",
    "mk": "mahkamah konstitusi",
}


def clean_semantic_text(text: str) -> str:
    """Pembersihan ringan untuk Semantic Search: hanya membuang dateline ANTARA dan URL."""
    if not isinstance(text, str):
        return ""
    cleaned = URL_RE.sub(" ", DATELINE_RE.sub("", text)).replace("\xa0", " ")
    return re.sub(r"[ \t]+", " ", cleaned).strip()


class ClassicPreprocessor:
    """Prapemrosesan leksikal identik dengan Tugas 2 / Cell 12 Tugas 3."""

    def __init__(self, stem_cache_path: Path | None = None) -> None:
        self.sastrawi_available = False
        self._stemmer = None
        base_stop = set(_FALLBACK_ID_STOP)

        try:
            from Sastrawi.Stemmer.StemmerFactory import StemmerFactory
            from Sastrawi.StopWordRemover.StopWordRemoverFactory import (
                StopWordRemoverFactory,
            )

            self._stemmer = StemmerFactory().create_stemmer()
            base_stop = set(StopWordRemoverFactory().get_stop_words())
            self.sastrawi_available = True
        except ImportError:
            self.sastrawi_available = False

        self.stopwords = (base_stop | NEWS_STOP) - {"tanpa"}
        self.stem_cache: dict[str, str] = {}
        if stem_cache_path and stem_cache_path.exists():
            try:
                self.stem_cache = json.loads(stem_cache_path.read_text(encoding="utf-8"))
            except Exception:
                self.stem_cache = {}

    def stem(self, word: str) -> str:
        if word.isdigit():
            return word
        if word in self.stem_cache:
            return self.stem_cache[word]
        if self._stemmer is not None:
            stemmed = self._stemmer.stem(word)
            self.stem_cache[word] = stemmed
            return stemmed
        return word

    def preprocess(self, text: str) -> list[str]:
        """Pipeline prapemrosesan klasik persis seperti fungsi `preprocess` di notebook."""
        if not isinstance(text, str):
            return []
        t = URL_RE.sub(" ", DATELINE_RE.sub("", text)).replace("\xa0", " ")
        t = re.sub(r"[‘’“”\"'`]", " ", t)
        t = re.sub(r"(\d)[.,](\d)", r"\1\2", t).replace("-", " ")
        raw_tokens = re.findall(r"[a-z0-9]+", t.lower())
        expanded = [x for w in raw_tokens for x in ABBREV.get(w, w).split()]
        stemmed = [self.stem(w) for w in expanded if w not in self.stopwords and len(w) > 1]
        return [w for w in stemmed if w not in self.stopwords and len(w) > 1]

    def inspect_steps(self, query: str) -> dict[str, list[str]]:
        """Mengembalikan tahap-tahap prapemrosesan untuk visualisasi transparansi di UI."""
        t = URL_RE.sub(" ", DATELINE_RE.sub("", query)).replace("\xa0", " ")
        t = re.sub(r"[‘’“”\"'`]", " ", t)
        t = re.sub(r"(\d)[.,](\d)", r"\1\2", t).replace("-", " ")
        raw_tokens = re.findall(r"[a-z0-9]+", t.lower())
        expanded = [x for w in raw_tokens for x in ABBREV.get(w, w).split()]
        filtered = [w for w in expanded if w not in self.stopwords and len(w) > 1]
        final = [self.stem(w) for w in filtered]
        final = [w for w in final if w not in self.stopwords and len(w) > 1]
        return {
            "raw_tokens": raw_tokens,
            "expanded_abbrev": expanded,
            "final_terms": final,
        }
