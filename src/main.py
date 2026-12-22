from pathlib import Path

import streamlit as st

from src.model import SearchEngine, load_documents
from src.preprocessing import tokenize

DATASET = Path(__file__).resolve().parents[1] / "dataset" / "data.csv"


@st.cache_resource
def get_search_engine(dataset_path: Path, modified_at: int) -> SearchEngine:
    return SearchEngine(load_documents(dataset_path))


def main() -> None:
    st.set_page_config(page_title="Pencarian PPDBM Minsatama", page_icon="🔎", layout="centered")
    st.title("Pencarian Informasi PPDBM")
    st.caption("MIN 1 Kota Madiun · Demo UAS")

    with st.form("pencarian", border=False):
        query = st.text_input("Pertanyaan atau kata kunci", placeholder="Contoh: syarat KK akta")
        submitted = st.form_submit_button("Cari", type="primary")

    if not submitted:
        return
    if not query.strip():
        st.warning("Masukkan pertanyaan atau kata kunci.")
        return

    try:
        engine = get_search_engine(DATASET, DATASET.stat().st_mtime_ns)
    except (OSError, ValueError) as error:
        st.error(f"Data pencarian tidak dapat dibuka. {error}")
        return

    hits = engine.search(query)
    with st.expander("Lihat proses pencarian"):
        tokens = tokenize(query)
        st.write(f"**Token setelah preprocessing** · {', '.join(tokens) if tokens else 'Tidak ada'}")
        weights = engine.query_weights(query)
        if weights:
            st.write("**Bobot TF-IDF kueri setelah normalisasi L2**")
            st.table([
                {"Token": token, "Bobot": round(weight, 4)}
                for token, weight in sorted(weights.items())
            ])
            st.caption("Skor pada setiap hasil adalah Cosine Similarity dengan vektor kueri.")
        else:
            st.caption("Token kueri tidak cocok dengan kosakata korpus.")

    if not hits:
        st.info("Tidak ada kecocokan kata. Coba kata kunci lain tentang PPDBM.")
        return

    st.subheader(f"{len(hits)} hasil pencarian")
    for rank, hit in enumerate(hits, start=1):
        document = hit.document
        with st.container(border=True):
            st.markdown(f"**{rank}. {document.judul}**")
            st.caption(f"{document.periode} · {document.status.capitalize()} · "
                       f"Skor kemiripan {hit.score:.4f}")
            st.write(document.isi)
            if document.sumber.startswith(("https://", "http://")):
                st.markdown(f"[Lihat sumber]({document.sumber})")
            else:
                st.caption(document.sumber)


if __name__ == "__main__":
    main()
