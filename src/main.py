import streamlit as st

from src.ui_search import (
    DATASET,
    get_search_engine,
    render_header,
    render_project_counts,
    render_results,
    render_search_form,
    render_suggestions,
)
from src.ui_sections import render_evaluation, render_help_links, render_team
from src.ui_styles import apply_styles

def main() -> None:
    st.set_page_config(
        page_title="Mini Search Engine · Proyek UAS Kecerdasan Buatan",
        layout="centered",
        initial_sidebar_state="collapsed",
    )
    apply_styles()
    render_header()
    render_project_counts()

    if "query_input" not in st.session_state:
        st.session_state.query_input = ""
    if "has_searched" not in st.session_state:
        st.session_state.has_searched = False
    if "searched_query" not in st.session_state:
        st.session_state.searched_query = ""

    st.markdown("## Pencarian dokumen")
    submitted = render_search_form()
    render_suggestions()
    if submitted:
        st.session_state.searched_query = st.session_state.query_input.strip()
        st.session_state.has_searched = True

    if st.session_state.has_searched:
        try:
            engine = get_search_engine(DATASET, DATASET.stat().st_mtime_ns)
            render_results(engine, st.session_state.searched_query)
        except (OSError, ValueError) as error:
            st.error(f"Data korpus tidak dapat dibuka. {error}")

    st.divider()
    render_evaluation()
    st.divider()
    render_team()
    st.divider()
    render_help_links()



if __name__ == "__main__":
    main()
