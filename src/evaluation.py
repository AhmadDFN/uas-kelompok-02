import argparse
import csv
from collections import defaultdict
from pathlib import Path
from statistics import mean

from matplotlib.backends.backend_agg import FigureCanvasAgg
from matplotlib.figure import Figure

from src.model import SearchEngine, load_documents

SCENARIO_NAMES = {
    "kata_kunci": "Kata kunci",
    "parafrasa": "Parafrasa",
    "luar_cakupan": "Luar cakupan",
    "belum_tersedia": "Informasi belum tersedia",
}
NO_ANSWER_SCENARIOS = {"luar_cakupan", "belum_tersedia"}
METRICS = ("precision_at_5", "recall_at_5", "f1_at_5")
TOP_K = 5


def metrics_at_five(
    found_ids: list[str], relevant_ids: set[str],
) -> tuple[float, float, float] | None:
    if not relevant_ids:
        return None
    true_positives = len(set(found_ids[:TOP_K]) & relevant_ids)
    precision = true_positives / TOP_K
    recall = true_positives / len(relevant_ids)
    f1 = 2 * precision * recall / (precision + recall) if true_positives else 0.0
    return precision, recall, f1


def read_csv(path: Path) -> list[dict[str, str]]:
    with path.open(encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle))


def validate_inputs(
    queries: list[dict[str, str]], labels: list[dict[str, str]], doc_ids: set[str],
) -> dict[str, set[str]]:
    queries_by_id = {row["query_id"]: row for row in queries}
    if not queries:
        raise ValueError("Daftar kueri kosong.")
    if len(queries_by_id) != len(queries):
        raise ValueError("Ditemukan ID kueri ganda.")
    relevant = {query_id: set() for query_id in queries_by_id}
    for row in labels:
        query_id, doc_id = row["query_id"], row["doc_id"]
        if query_id not in relevant or doc_id not in doc_ids:
            raise ValueError(f"Pasangan relevansi tidak dikenal: {query_id}, {doc_id}")
        if doc_id in relevant[query_id]:
            raise ValueError(f"Pasangan relevansi ganda: {query_id}, {doc_id}")
        relevant[query_id].add(doc_id)
    for query_id, row in queries_by_id.items():
        scenario = row["skenario"]
        if scenario not in SCENARIO_NAMES or not row["query"].strip():
            raise ValueError(f"Kueri atau skenario tidak valid: {query_id}")
        if bool(relevant[query_id]) != (scenario not in NO_ANSWER_SCENARIOS):
            raise ValueError(f"Penilaian relevansi tidak sesuai skenario: {query_id}")
    return relevant


def write_csv(path: Path, fields: list[str], rows: list[dict]) -> None:
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fields)
        writer.writeheader()
        writer.writerows(rows)


def summarize(rows: list[dict]) -> dict:
    labeled = [row for row in rows if row["jumlah_relevan"]]
    return {
        "jumlah_kueri": len(rows),
        "kueri_berlabel": len(labeled),
        "tanpa_label_dengan_hasil": sum(
            row["jumlah_hasil"] > 0 for row in rows if not row["jumlah_relevan"]
        ),
        **{metric: round(mean(row[metric] for row in labeled), 6) if labeled else None
           for metric in METRICS},
    }


def plot_rankings(axes, scores_by_query: dict[str, list[float]]) -> None:
    for index, (query_id, scores) in enumerate(scores_by_query.items()):
        axes.scatter([index] * len(scores), scores, color="#147d72", alpha=0.7)
    axes.set_xticks(range(len(scores_by_query)), list(scores_by_query))
    axes.set(xlabel="Kueri dengan hasil", ylabel="Cosine Similarity", ylim=(0, 1.05),
             title="Skor hasil pencarian per kueri")
    axes.grid(axis="y", alpha=0.25)


def plot_metrics(axes, summaries: list[dict]) -> None:
    width = 0.24
    available = [row for row in summaries if row["kueri_berlabel"]]
    for offset, (metric, label, color) in enumerate(
        zip(METRICS, ("Precision@5", "Recall@5", "F1@5"),
            ("#0d7870", "#4273c9", "#b66c22"), strict=True)
    ):
        axes.bar([i + (offset - 1) * width for i in range(len(available))],
                 [row[metric] for row in available], width, label=label, color=color)
    axes.set_xticks(range(len(available)),
                    [SCENARIO_NAMES.get(row["skenario"], "Keseluruhan") for row in available])
    axes.set(ylabel="Rata-rata makro", ylim=(0, 1.05), title="Evaluasi pencarian PPDBM")
    axes.grid(axis="y", alpha=0.25)
    axes.legend()


def plot_evaluation(rows: list[dict], summaries: list[dict], output_dir: Path) -> None:
    scores_by_query = defaultdict(list)
    for row in rows:
        scores_by_query[row["query_id"]].append(row["score"])
    figure = Figure(figsize=(10, 8), layout="constrained")
    FigureCanvasAgg(figure)
    ranking_axes, metric_axes = figure.subplots(2, 1)
    plot_rankings(ranking_axes, scores_by_query)
    plot_metrics(metric_axes, summaries)
    figure.savefig(output_dir / "visualisasi.png", dpi=150)


def confusion_counts(
    found_ids: set[str], relevant_ids: set[str], doc_ids: set[str],
) -> dict[str, int]:
    return {
        "tp": len(found_ids & relevant_ids),
        "fp": len(found_ids - relevant_ids),
        "fn": len(relevant_ids - found_ids),
        "tn": len(doc_ids - (found_ids | relevant_ids)),
    }


def evaluate(dataset_dir: Path, output_dir: Path) -> list[dict]:
    documents = load_documents(dataset_dir / "data.csv")
    queries = read_csv(dataset_dir / "queries.csv")
    labels = read_csv(dataset_dir / "relevance-judgments.csv")
    doc_ids = {document.id for document in documents}
    relevant_by_id = validate_inputs(queries, labels, doc_ids)
    engine = SearchEngine(documents)
    rankings = []
    results = []
    confusion_rows = []
    for query in queries:
        query_id = query["query_id"]
        relevance = relevant_by_id[query_id]
        hits = engine.search(query["query"], limit=TOP_K)
        found = [hit.document.id for hit in hits]
        counts = confusion_counts(set(found), relevance, doc_ids)
        confusion_rows.append({"query_id": query_id, "skenario": query["skenario"], **counts})
        metrics = metrics_at_five(found, relevance)
        if relevance:
            status = "kueri_berlabel"
        else:
            status = "hasil_tanpa_label" if found else "arahan_website_ptsp"
        results.append({
            **query, "jumlah_hasil": len(found), "jumlah_relevan": len(relevance),
            "true_positives": counts["tp"], "status": status,
            **dict(zip(METRICS, metrics or (None, None, None), strict=True)),
        })
        rankings.extend(
            {"query_id": query_id, "doc_id": hit.document.id, "peringkat": rank,
             "score": hit.score, "relevan": int(hit.document.id in relevance)}
            for rank, hit in enumerate(hits, start=1)
        )

    summaries = [
        {"skenario": scenario, **summarize([row for row in results if row["skenario"] == scenario])}
        for scenario in SCENARIO_NAMES
    ]
    summaries.append({"skenario": "keseluruhan", **summarize(results)})
    output_dir.mkdir(parents=True, exist_ok=True)
    write_csv(output_dir / "hasil-prediksi.csv",
              ["query_id", "doc_id", "peringkat", "score", "relevan"], rankings)
    write_csv(output_dir / "hasil-pengujian.csv", list(results[0]), results)
    fields = ["tp", "fp", "fn", "tn"]
    totals = {field: sum(row[field] for row in confusion_rows) for field in fields}
    confusion_rows.append({"query_id": "TOTAL", "skenario": "semua", **totals})
    write_csv(output_dir / "confusion-matrix.csv", ["query_id", "skenario", *fields], confusion_rows)
    plot_evaluation(rankings, summaries, output_dir)
    return summaries


def main() -> None:
    parser = argparse.ArgumentParser(description="Evaluasi pencarian PPDBM Minsatama")
    parser.add_argument("--dataset-dir", type=Path, default=Path("dataset"))
    parser.add_argument("--output-dir", type=Path, default=Path("results"))
    args = parser.parse_args()
    overall = evaluate(args.dataset_dir, args.output_dir)[-1]
    print(f"{overall['jumlah_kueri']} kueri dievaluasi. Hasil tersimpan di {args.output_dir}.")


if __name__ == "__main__":
    main()
