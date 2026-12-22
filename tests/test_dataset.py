import csv
import unittest
from collections import Counter
from pathlib import Path

DATASET = Path(__file__).resolve().parents[1] / "dataset"


def read(name):
    with (DATASET / name).open(encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle))


class DatasetTest(unittest.TestCase):
    def test_query_distribution(self):
        queries = read("queries.csv")
        self.assertEqual(len(queries), 15)
        self.assertEqual(len({row["query_id"] for row in queries}), 15)
        self.assertEqual(Counter(row["skenario"] for row in queries),
                         {"kata_kunci": 5, "parafrasa": 5, "luar_cakupan": 5})

    def test_relevance_references(self):
        documents = read("data.csv")
        queries = read("queries.csv")
        labels = read("relevance-judgments.csv")
        document_ids = {row["id"] for row in documents}
        pairs = {(row["query_id"], row["doc_id"]) for row in labels}
        self.assertEqual(len(document_ids), len(documents))
        self.assertEqual(len(pairs), len(labels))
        self.assertTrue(all(doc_id in document_ids for _, doc_id in pairs))
        self.assertEqual({query_id for query_id, _ in pairs},
                         {row["query_id"] for row in queries
                          if row["skenario"] != "luar_cakupan"})
