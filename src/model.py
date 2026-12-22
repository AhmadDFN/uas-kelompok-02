import csv
from dataclasses import dataclass
from pathlib import Path

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

from src.preprocessing import tokenize

MIN_QUERY_COVERAGE = 0.5
MIN_COSINE_SCORE = 0.18
UNSUPPORTED_QUERY_TERMS = frozenset({"gelombang", "smp", "mts", "sma", "smk"})


@dataclass(frozen=True)
class Document:
    id: str
    judul: str
    isi: str
    kategori: str
    sumber: str
    periode: str
    status: str
    padanan_pertanyaan: str = ""


@dataclass(frozen=True)
class SearchHit:
    document: Document
    score: float
    guided: bool = False


def load_documents(path: Path) -> list[Document]:
    with path.open(encoding="utf-8", newline="") as handle:
        documents = [Document(**row) for row in csv.DictReader(handle)]
    if not documents:
        raise ValueError(f"Korpus kosong: {path}")
    if len({document.id for document in documents}) != len(documents):
        raise ValueError(f"ID dokumen ganda: {path}")
    return documents


class SearchEngine:
    def __init__(self, documents: list[Document]):
        self.documents = tuple(documents)
        self.vectorizer = TfidfVectorizer(
            analyzer=tokenize, norm="l2", smooth_idf=True, sublinear_tf=False,
        )
        texts = [f"{document.judul} {document.isi}" for document in self.documents]
        self.document_tokens = [set(tokenize(text)) for text in texts]
        self.document_vectors = self.vectorizer.fit_transform(texts)
        self.guides: dict[frozenset[str], int] = {}
        for index, document in enumerate(self.documents):
            for phrase in document.padanan_pertanyaan.split("|"):
                key = frozenset(tokenize(phrase))
                if key:
                    if self.guides.setdefault(key, index) != index:
                        raise ValueError(f"Padanan pertanyaan dipakai pada dua dokumen: {phrase}")

    def query_weights(self, query: str) -> dict[str, float]:
        query_vector = self.vectorizer.transform([query])
        feature_names = self.vectorizer.get_feature_names_out()
        return {
            str(feature_names[index]): float(weight)
            for index, weight in zip(query_vector.indices, query_vector.data, strict=True)
        }

    def search(self, query: str, limit: int = 5) -> list[SearchHit]:
        query_tokens = set(tokenize(query))
        if not query_tokens or query_tokens & UNSUPPORTED_QUERY_TERMS or limit <= 0:
            return []
        query_vector = self.vectorizer.transform([query])
        guided_index = self.guides.get(frozenset(query_tokens))
        if query_vector.nnz == 0 and guided_index is None:
            return []
        scores = cosine_similarity(query_vector, self.document_vectors)[0]
        if guided_index is not None:
            return [SearchHit(self.documents[guided_index], float(scores[guided_index]), guided=True)]
        hits = [
            SearchHit(document, float(score))
            for document, tokens, score in zip(
                self.documents, self.document_tokens, scores, strict=True
            )
            if score >= MIN_COSINE_SCORE
            and len(query_tokens & tokens) / len(query_tokens) >= MIN_QUERY_COVERAGE
        ]
        hits.sort(key=lambda hit: (-hit.score, hit.document.id))
        return hits[:limit]
