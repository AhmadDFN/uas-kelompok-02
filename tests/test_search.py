import math
import unittest

from src.model import Document, SearchEngine
from src.preprocessing import tokenize


def document(identifier, title, body=""):
    return Document(identifier, title, body, "uji", "simulasi", "demo", "simulasi")


class SearchTest(unittest.TestCase):
    def test_tokenizer_keeps_negation(self):
        self.assertEqual(tokenize("Belum dan TIDAK, 2026!"), ["belum", "tidak", "2026"])

    def test_query_without_matches(self):
        engine = SearchEngine([document("D001", "Unggah berkas")])
        self.assertEqual(engine.search("   "), [])
        self.assertEqual(engine.search("termometer"), [])

    def test_shared_word_alone_does_not_answer_an_unrelated_query(self):
        engine = SearchEngine([document("D001", "jadwal wawancara")])
        self.assertEqual(engine.search("jadwal pertandingan sepak bola"), [])

    def test_pending_policy_and_other_school_levels_use_fallback(self):
        engine = SearchEngine([document("D001", "program unggulan"),
                               document("D002", "cara daftar Kota Madiun")])
        self.assertEqual(engine.search("gelombang pendaftaran berikutnya"), [])
        self.assertEqual(engine.search("cara daftar SMP Kota Madiun"), [])

    def test_query_weights_use_the_fitted_vocabulary(self):
        engine = SearchEngine([document("D001", "unggah berkas")])
        self.assertEqual(engine.query_weights("kirim unggah dan"), {"unggah": 1.0})
        self.assertEqual(engine.query_weights("kirim"), {})

    def test_rank_ignores_zero_and_breaks_ties_by_id(self):
        engine = SearchEngine([document("D002", "unggah"), document("D001", "unggah"),
                               document("D003", "jadwal")])
        hits = engine.search("unggah")
        self.assertEqual([hit.document.id for hit in hits], ["D001", "D002"])
        self.assertTrue(all(hit.score > 0 for hit in hits))

    def test_manual_example(self):
        engine = SearchEngine([document("D001", "unggah berkas"), document("D002", "unggah"),
                               document("D003", "jadwal")])
        hits = engine.search("unggah")
        self.assertEqual([hit.document.id for hit in hits], ["D002", "D001"])
        idf_unggah = 1 + math.log(4 / 3)
        idf_dokumen = 1 + math.log(2)
        self.assertAlmostEqual(hits[0].score, 1, delta=1e-9)
        self.assertAlmostEqual(hits[1].score, idf_unggah / math.hypot(idf_unggah, idf_dokumen),
                               delta=1e-9)
