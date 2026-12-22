import re

TOKEN_PATTERN = re.compile(r"[^\W_]+")
STOPWORDS = frozenset(
    "ada agar atau bagi dan dari dengan di jika ke karena oleh pada saat "
    "saya sebagai setelah sebelum sesuai untuk yang apakah bagaimana bisa boleh "
    "cara harus mana perlu sudah tersebut ini itu".split()
)
SPELLING = {
    "beda": "perbedaan",
    "daftar": "mendaftar",
    "berkas": "dokumen",
    "file": "dokumen",
    "hp": "ponsel",
    "memilih": "pilih",
    "mengunggah": "unggah",
    "mengisi": "isi",
    "unggahan": "unggah",
    "pendaftaran": "mendaftar",
    "wa": "whatsapp",
}


def tokenize(text: str) -> list[str]:
    """Gunakan aturan yang sama untuk isi dokumen dan kueri."""
    return [
        SPELLING.get(token, token)
        for token in TOKEN_PATTERN.findall(text.casefold())
        if token not in STOPWORDS
    ]
