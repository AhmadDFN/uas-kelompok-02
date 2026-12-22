import csv
from pathlib import Path
from statistics import mean

import streamlit as st

from src.ui_search import read_rows

PROJECT_ROOT = Path(__file__).resolve().parents[1]
EVALUATION_CSV = PROJECT_ROOT / "results" / "hasil-pengujian.csv"
EVALUATION_IMAGE = PROJECT_ROOT / "results" / "visualisasi.png"
OFFICIAL_SITE = "https://min1kotamadiun.sch.id/"
PTSP_WHATSAPP = "https://wa.me/6285195915994"
TEAM_MEMBERS = (
    ("Ahmad Dany FN", "2605101063L"),
    ("Anjar Priyo Tri Jatmiko", "2605101065L"),
    ("Yehoshua Yohan Ary Anando", "2605101068L"),
)

def read_evaluation_summary(path: Path) -> dict[str, float | int]:
    rows = read_rows(path)
    labeled = [row for row in rows if row["jumlah_relevan"] != "0"]
    if not labeled:
        raise ValueError("Belum ada kueri berlabel di hasil evaluasi.")
    return {
        "queries": len(rows),
        "labeled": len(labeled),
        "precision": mean(float(row["precision_at_5"]) for row in labeled),
        "recall": mean(float(row["recall_at_5"]) for row in labeled),
        "f1": mean(float(row["f1_at_5"]) for row in labeled),
    }


def render_evaluation() -> None:
    with st.expander("Metode dan evaluasi retrieval"):
        st.markdown(
            "**Alur metode** · Preprocessing → TF-IDF → Vector Space Model → "
            "Cosine Similarity → ranking dokumen."
        )
        st.write(
            "Relevance judgment dipakai untuk menghitung Precision@5, Recall@5, dan F1@5. "
            "Tabel hasil per kueri, ranking, confusion matrix, dan grafik tersimpan di folder `results/`."
        )
        try:
            summary = read_evaluation_summary(EVALUATION_CSV)
            st.caption(
                f"Set evaluasi · {summary['queries']} kueri · "
                f"{summary['labeled']} kueri dengan relevance judgment"
            )
            precision, recall, f1 = st.columns(3)
            precision.metric("Precision@5", f"{summary['precision']:.3f}")
            recall.metric("Recall@5", f"{summary['recall']:.3f}")
            f1.metric("F1@5", f"{summary['f1']:.3f}")
            if EVALUATION_IMAGE.exists():
                st.image(
                    str(EVALUATION_IMAGE),
                    caption="Skor Cosine Similarity dan ringkasan metrik per skenario.",
                    use_container_width=True,
                )
        except (OSError, ValueError, KeyError, csv.Error) as error:
            st.info(f"Hasil evaluasi belum dapat dibuka: {error}")


def render_team() -> None:
    st.markdown('<div class="section-index">Tim proyek · kelas 5A</div>', unsafe_allow_html=True)
    st.markdown("## Kelompok 2")
    for number, (name, nim) in enumerate(TEAM_MEMBERS, start=1):
        st.markdown(
            f'<div class="member-line"><strong>{number:02d} · {name}</strong>'
            f'<br><span>NIM {nim}</span></div>',
            unsafe_allow_html=True,
        )


def render_help_links() -> None:
    st.markdown("## Sumber informasi studi kasus")
    st.caption("Pencarian ini merupakan proyek UAS lokal. Untuk informasi terbaru, periksa sumber resmi madrasah.")
    website, contact = st.columns(2)
    with website:
        st.link_button("Website MIN 1 Kota Madiun", OFFICIAL_SITE, use_container_width=True)
    with contact:
        st.link_button("WhatsApp PTSP", PTSP_WHATSAPP, use_container_width=True)
    st.caption("Portal PPDBM: ppdbm.min1kotamadiun.sch.id · masih dalam persiapan")
