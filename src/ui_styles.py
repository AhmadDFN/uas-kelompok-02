import streamlit as st

def apply_styles() -> None:
    st.markdown(
        """
        <style>
        :root {
          --paper: #fff7ec;
          --paper-card: #fffdf8;
          --ink: #273c32;
          --muted: #4f6257;
          --forest: #185d48;
          --forest-dark: #124a39;
          --gold: #f2c94c;
          --line: #ded5c3;
          --soft-green: #edf2e9;
        }
        .stApp {
          color: var(--ink);
          background-color: var(--paper);
          background-image: radial-gradient(rgba(39, 60, 50, 0.055) 0.65px, transparent 0.65px);
          background-size: 8px 8px;
        }
        [data-testid="stHeader"] { display: none; }
        [data-testid="stToolbar"], #MainMenu, footer { visibility: hidden; }
        .block-container {
          max-width: 58rem;
          padding: 3rem clamp(1rem, 4vw, 2.5rem) 3.5rem;
        }
        h1, h2, h3, p, label { color: var(--ink); }
        h1 {
          max-width: 48rem;
          margin: 0.3rem 0 0.55rem !important;
          color: var(--ink);
          font-family: "Trebuchet MS", "Segoe UI", sans-serif;
          font-size: clamp(2.3rem, 6vw, 3.8rem) !important;
          font-weight: 800 !important;
          letter-spacing: -0.045em !important;
          line-height: 1.02 !important;
          text-wrap: balance;
        }
        h2 { margin-top: 0.7rem !important; font-size: 1.45rem !important; }
        h3 { font-size: 1.12rem !important; line-height: 1.35 !important; }
        .eyebrow, .section-index {
          color: var(--forest);
          font-size: 0.76rem;
          font-weight: 800;
          letter-spacing: 0.115em;
          line-height: 1.5;
          text-transform: uppercase;
        }
        .subtitle {
          max-width: 46rem;
          margin: 0 0 1rem;
          color: var(--muted);
          font-size: 1.06rem;
          line-height: 1.6;
        }
        .study-case {
          display: inline-flex;
          align-items: flex-start;
          gap: 0.65rem;
          max-width: 100%;
          border-left: 3px solid var(--gold);
          padding: 0.4rem 0.8rem;
          color: var(--ink);
          font-size: 0.96rem;
          line-height: 1.5;
        }
        .study-case strong { color: var(--forest); white-space: nowrap; }
        .group-strip {
          display: flex;
          flex-wrap: wrap;
          gap: 0.55rem 1rem;
          margin: 1rem 0 1.4rem;
          border-top: 1px solid var(--line);
          border-bottom: 1px solid var(--line);
          padding: 0.7rem 0;
          color: var(--muted);
          font-size: 0.86rem;
          font-weight: 650;
        }
        .st-key-search_panel {
          border: 1px solid #d5cbb7;
          border-top: 4px solid var(--forest);
          border-radius: 0.65rem;
          background: var(--paper-card);
          padding: 1.1rem 1.2rem 1rem;
          box-shadow: 0 4px 14px rgba(39, 60, 50, 0.055);
        }
        .st-key-search_panel [data-testid="stForm"] { border: 0; padding: 0; }
        [data-testid="stTextInput"] input {
          min-height: 3rem;
          border: 1px solid #9eaa9f;
          touch-action: manipulation;
          border-radius: 0.4rem;
          color: var(--ink);
          background: #fff;
          font-size: 1rem;
        }
        [data-testid="stTextInput"] input:focus {
          border-color: var(--forest);
          box-shadow: 0 0 0 0.2rem rgba(24, 93, 72, 0.16);
        }
        button[kind^="primary"] {
          min-height: 48px;
          border: 1px solid var(--forest-dark);
          border-radius: 0.4rem;
          background: var(--forest);
          color: #fff;
          font-weight: 750;
          transition: background-color 160ms ease, transform 160ms ease;
          touch-action: manipulation;
          -webkit-tap-highlight-color: rgba(24, 93, 72, 0.16);
        }
        button[kind^="primary"]:hover { background: var(--forest-dark); }
        button[kind="secondary"] {
          min-height: 48px;
          transition: background-color 160ms ease, border-color 160ms ease;
          touch-action: manipulation;
          -webkit-tap-highlight-color: rgba(24, 93, 72, 0.12);
          border: 1px solid #cfc4ad;
          border-radius: 0.4rem;
          background: var(--paper-card);
          color: var(--forest-dark);
          text-align: left;
        }
        button[kind="secondary"]:hover {
          border-color: var(--forest);
          background: var(--soft-green);
        }
        button:focus-visible, a:focus-visible, input:focus-visible {
          outline: 3px solid #77560a !important;
          outline-offset: 3px !important;
        }
        [data-testid="stVerticalBlockBorderWrapper"] {
          border-color: var(--line);
          border-radius: 0.55rem;
          background: var(--paper-card);
        }
        [data-testid="stMetric"] {
          border: 1px solid var(--line);
          border-radius: 0.5rem;
          background: var(--paper-card);
          padding: 0.75rem 0.85rem;
        }
        [data-testid="stMetricLabel"] p { color: var(--muted); }
        [data-testid="stMetricValue"] { color: var(--forest); font-variant-numeric: tabular-nums; }
        [data-testid="stCaptionContainer"] p { color: var(--muted); line-height: 1.5; }
        [data-testid="stMarkdownContainer"] p, [data-testid="stCaptionContainer"] p {
          overflow-wrap: anywhere;
        }
        [data-testid="stAlert"] { border-radius: 0.5rem; }
        .member-line {
          border-left: 2px solid var(--gold);
          margin: 0.45rem 0;
          padding: 0.35rem 0 0.35rem 0.8rem;
          line-height: 1.55;
        }
        a { color: #124a39; }
        @media (max-width: 640px) {
          .block-container { padding: 2rem 1rem 2.25rem; }
          .st-key-search_panel { padding: 0.95rem; }
          .study-case { display: block; }
          .study-case strong { display: block; margin-bottom: 0.15rem; }
          [data-testid="stMetric"] { padding: 0.6rem 0.45rem; }
          [data-testid="stMetricLabel"] p { font-size: 0.76rem; }
        }
        @media (prefers-reduced-motion: reduce) {
          *, *::before, *::after {
            scroll-behavior: auto !important;
            transition-duration: 0.01ms !important;
          }
        }
        </style>
        """,
        unsafe_allow_html=True,
    )
