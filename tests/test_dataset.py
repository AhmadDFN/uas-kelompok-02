import csv
import unittest
from collections import Counter
from pathlib import Path

from src.model import SearchEngine, load_documents

DATASET = Path(__file__).resolve().parents[1] / "dataset"


def read(name):
    with (DATASET / name).open(encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle))


class DatasetTest(unittest.TestCase):
    def test_common_questions_lead_to_the_right_ppdbm_guide(self):
        engine = SearchEngine(load_documents(DATASET / "data.csv"))
        cases = {
            "saya bingung alur mendaftar bagaimana ?": "M31",
            "pendaftaran kapan": "M32",
            "cara bikin akun": "M02",
            "OTP tidak terkirim": "M04",
            "apa itu OTP?": "M33",
        }
        for query, expected in cases.items():
            with self.subTest(query=query):
                self.assertEqual([hit.document.id for hit in engine.search(query)], [expected])

    def test_query_distribution(self):
        queries = read("queries.csv")
        self.assertEqual(len(queries), 65)
        self.assertEqual(len({row["query_id"] for row in queries}), 65)
        self.assertEqual(Counter(row["skenario"] for row in queries),
                         {"kata_kunci": 10, "parafrasa": 52, "luar_cakupan": 3})

    def test_new_2027_2028_policy_answers_are_retrieved_directly(self):
        engine = SearchEngine(load_documents(DATASET / "data.csv"))
        cases = {
            "berapa daya tampung kelas unggulan dan reguler?": "M44",
            "anak dari luar kota boleh daftar, ada zonasi tidak?": "M45",
            "wawancara reguler dan unggulan berapa kali?": "M47",
            "dokumen pendaftaran apa saja yang disiapkan?": "M30",
            "berapa batas ukuran file berkas pendaftaran?": "M51",
            "kalau data salah setelah dikirim bisa diedit sendiri?": "M52",
            "bagaimana bukti bahwa pendaftaran sudah disetujui?": "M18",
            "website ppdbm sudah bisa dibuka belum?": "M54",
        }
        for query, expected in cases.items():
            with self.subTest(query=query):
                hits = engine.search(query)
                self.assertEqual([hit.document.id for hit in hits], [expected])
                self.assertTrue(hits[0].guided)

    def test_relevance_references(self):
        documents = read("data.csv")
        queries = read("queries.csv")
        labels = read("relevance-judgments.csv")
        document_ids = {row["id"] for row in documents}
        self.assertEqual(len(documents), 48)
        pairs = {(row["query_id"], row["doc_id"]) for row in labels}
        self.assertEqual(len(document_ids), len(documents))
        self.assertEqual(len(pairs), len(labels))
        self.assertTrue(all(doc_id in document_ids for _, doc_id in pairs))
        self.assertEqual({query_id for query_id, _ in pairs},
                         {row["query_id"] for row in queries
                          if row["skenario"] in {"kata_kunci", "parafrasa"}})
