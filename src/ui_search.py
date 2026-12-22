import csv
from pathlib import Path

import streamlit as st

from src.model import SearchEngine, load_documents
from src.preprocessing import tokenize

PROJECT_ROOT = Path(__file__).resolve().parents[1]
DATASET = PROJECT_ROOT / "dataset" / "data.csv"
QUERIES_CSV = PROJECT_ROOT / "dataset" / "queries.csv"
JUDGMENTS_CSV = PROJECT_ROOT / "dataset" / "relevance-judgments.csv"
SUGGESTIONS = (
    "Bagaimana alur pendaftaran?",
    "Dokumen apa saja yang disiapkan?",
    "Pendaftaran kapan dibuka?",
    "OTP tidak terkirim, bagaimana?",
)
STATUS_LABELS = {
    "Konfirmasi pengelola — target periode": "Ketentuan periode",
    "Jadwal belum ditentukan — konfirmasi pengelola": "Jadwal belum ditentukan",
    "Coming soon — konfirmasi pengelola": "Portal dalam persiapan",
    "Domain PPDBM coming soon": "Portal dalam persiapan",
    "Informasi publik": "Informasi publik",
    "Ketentuan dikonfirmasi": "Ketentuan periode",
    "Kontak dikonfirmasi": "Kontak PTSP",
    "Panduan periode persiapan": "Panduan pendaftaran",
    "Periode dikonfirmasi": "Periode PPDBM",
}

def get_search_engine(dataset_path: Path, modified_at: int) -> SearchEngine:
    return SearchEngine(load_documents(dataset_path))


def read_rows(path: Path) -> list[dict[str, str]]:
    with path.open(encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle))


def read_project_counts() -> dict[str, int]:
    return {
        "documents": len(read_rows(DATASET)),
        "queries": len(read_rows(QUERIES_CSV)),
        "judgments": len(read_rows(JUDGMENTS_CSV)),
    }


def render_header() -> None:
    st.markdown('<div class="eyebrow">Proyek Ujian Akhir Semester · Kecerdasan Buatan Dasar</div>',
                unsafe_allow_html=True)
    st.title("Mini Search Engine")
    st.markdown(
        '<p class="subtitle">Representasi TF-IDF dan Cosine Similarity untuk menemukan '
        'dokumen yang relevan berdasarkan kueri.</p>',
        unsafe_allow_html=True,
    )
    st.markdown(
        '<div class="study-case"><strong>STUDI KASUS</strong>'
        '<span>Pencarian informasi PPDBM MIN 1 Kota Madiun · TA 2027/2028</span></div>',
        unsafe_allow_html=True,
    )
    st.markdown(
        '<div class="group-strip"><span>KELOMPOK 2</span><span>KELAS 5A</span>'
        '<span>Python · Streamlit lokal</span></div>',
        unsafe_allow_html=True,
    )


def render_project_counts() -> None:
    try:
        counts = read_project_counts()
        documents, queries, judgments = st.columns(3)
        documents.metric("Dokumen korpus", counts["documents"])
        queries.metric("Kueri uji", counts["queries"])
        judgments.metric("Label relevansi", counts["judgments"])
    except (OSError, csv.Error) as error:
        st.info(f"Ringkasan dataset tidak dapat dibuka: {error}")


def set_suggested_query(query: str) -> None:
    st.session_state.query_input = query
    st.session_state.has_searched = False


def render_search_form() -> bool:
    with st.container(key="search_panel", border=True):
        st.markdown('<div class="section-index">Masukkan query</div>', unsafe_allow_html=True)
        with st.form("uas_search", border=False):
            st.text_input(
                "Pertanyaan atau kata kunci",
                placeholder="Tulis pertanyaan, contoh: alur pendaftaran…",
                autocomplete="off",
                key="query_input",
                help="Gunakan kata kunci atau tulis pertanyaan dengan bahasa sehari-hari.",
            )
            return st.form_submit_button("Jalankan pencarian", type="primary", use_container_width=True)


def render_suggestions() -> None:
    st.markdown("**Contoh query**")
    first_row = st.columns(2)
    second_row = st.columns(2)
    for index, (column, query) in enumerate(zip((*first_row, *second_row), SUGGESTIONS, strict=True)):
        with column:
            st.button(
                query,
                key=f"suggest_{index}",
                use_container_width=True,
                on_click=set_suggested_query,
                args=(query,),
            )


def display_status(status: str) -> str:
    return STATUS_LABELS.get(status, "Informasi PPDBM")


def render_search_process(engine: SearchEngine, query: str) -> None:
    with st.expander("Lihat preprocessing dan bobot TF-IDF"):
        tokens = tokenize(query)
        st.markdown("**Token kueri setelah preprocessing**")
        st.code(" · ".join(tokens) if tokens else "Tidak ada token yang cocok", language=None)
        weights = engine.query_weights(query)
        if weights:
            st.markdown("**Bobot TF-IDF kueri setelah normalisasi L2**")
            st.dataframe(
                [{"Token": token, "Bobot": round(weight, 4)}
                 for token, weight in sorted(weights.items(), key=lambda item: -item[1])],
                hide_index=True,
                use_container_width=True,
            )
        st.caption(
            "Dokumen dan kueri memakai preprocessing serta vocabulary TF-IDF yang sama. "
            "Cosine Similarity membandingkan vektor kueri dengan tiap dokumen; skor lebih tinggi "
            "mendapat peringkat lebih atas."
        )


def render_results(engine: SearchEngine, query: str) -> None:
    if not query:
        st.warning("Tulis pertanyaan atau kata kunci sebelum menjalankan pencarian.")
        return

    hits = engine.search(query)
    st.markdown("## Dokumen hasil pencarian")
    if not hits:
        st.info("Belum ditemukan dokumen yang cukup sesuai di korpus.")
        st.write("Coba ubah kata kunci atau lihat kanal informasi resmi pada bagian bawah halaman.")
        return

    st.caption(f"{len(hits)} dokumen · ranking berdasarkan Cosine Similarity")
    for rank, hit in enumerate(hits, start=1):
        document = hit.document
        with st.container(border=True, key=f"result_{rank}"):
            st.markdown(f"### {rank:02d} · {document.judul}")
            status = display_status(document.status)
            faq = " · FAQ" if hit.guided else ""
            st.caption(f"{document.periode} · {status} · Cosine Similarity {hit.score:.4f}{faq}")
            st.markdown(document.isi)
    render_search_process(engine, query)
