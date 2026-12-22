import csv
from dataclasses import dataclass
from pathlib import Path

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

from src.preprocessing import tokenize


@dataclass(frozen=True)
class Document:
    id: str
    judul: str
    isi: str
    kategori: str
    sumber: str
    periode: str
    status: str


@dataclass(frozen=True)
class SearchHit:
    document: Document
    score: float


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
        self.document_vectors = self.vectorizer.fit_transform(
            f"{document.judul} {document.isi}" for document in self.documents
        )

    def query_weights(self, query: str) -> dict[str, float]:
        query_vector = self.vectorizer.transform([query])
        feature_names = self.vectorizer.get_feature_names_out()
        return {
            str(feature_names[index]): float(weight)
            for index, weight in zip(query_vector.indices, query_vector.data, strict=True)
        }

    def search(self, query: str, limit: int = 5) -> list[SearchHit]:
        query_vector = self.vectorizer.transform([query])
        if query_vector.nnz == 0 or limit <= 0:
            return []
        scores = cosine_similarity(query_vector, self.document_vectors)[0]
        hits = [
            SearchHit(document, float(score))
            for document, score in zip(self.documents, scores, strict=True)
            if score > 0
        ]
        hits.sort(key=lambda hit: (-hit.score, hit.document.id))
        return hits[:limit]
