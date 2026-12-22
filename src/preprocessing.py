import re

TOKEN_PATTERN = re.compile(r"[^\W_]+")
STOPWORDS = frozenset(
    "ada agar atau bagi dan dari dengan di jika ke karena oleh pada saat "
    "saya sebagai setelah sebelum sesuai untuk yang".split()
)


def tokenize(text: str) -> list[str]:
    """Gunakan aturan yang sama untuk isi dokumen dan kueri."""
    return [token for token in TOKEN_PATTERN.findall(text.casefold()) if token not in STOPWORDS]
