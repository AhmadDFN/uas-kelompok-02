import unittest

from src.evaluation import confusion_counts, metrics_at_five, validate_inputs


class EvaluationTest(unittest.TestCase):
    def test_metrics_at_five(self):
        precision, recall, f1 = metrics_at_five(["D001", "D002"], {"D001", "D003"})
        self.assertAlmostEqual(precision, 1 / 5)
        self.assertAlmostEqual(recall, 1 / 2)
        self.assertAlmostEqual(f1, 2 / 7)
        self.assertEqual(metrics_at_five([], {"D001"}), (0.0, 0.0, 0.0))

    def test_no_relevant_documents(self):
        self.assertIsNone(metrics_at_five(["D001"], set()))

    def test_accepts_unanswered_ppdbm_as_a_distinct_scenario(self):
        queries = [{"query_id": "Q01", "skenario": "belum_tersedia", "query": "kuota"}]
        self.assertEqual(validate_inputs(queries, [], {"D001"}), {"Q01": set()})

    def test_confusion_matrix_counts_only_actual_documents(self):
        corpus = {"D001", "D002", "D003", "D004"}
        self.assertEqual(confusion_counts({"D001", "D002"}, {"D001", "D003"}, corpus),
                         {"tp": 1, "fp": 1, "fn": 1, "tn": 1})
        self.assertEqual(confusion_counts({"D002"}, set(), corpus),
                         {"tp": 0, "fp": 1, "fn": 0, "tn": 3})

    def test_rejects_unknown_and_duplicate_label_pairs(self):
        queries = [{"query_id": "Q01", "skenario": "kata_kunci", "query": "berkas"}]
        with self.assertRaisesRegex(ValueError, "Q01.*D999"):
            validate_inputs(queries, [{"query_id": "Q01", "doc_id": "D999"}], {"D001"})
        pair = {"query_id": "Q01", "doc_id": "D001"}
        with self.assertRaisesRegex(ValueError, "Q01.*D001"):
            validate_inputs(queries, [pair, pair], {"D001"})
