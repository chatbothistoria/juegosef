from pathlib import Path

import streamlit as st
import streamlit.components.v1 as components


st.set_page_config(
    page_title="EduJuegos EF",
    page_icon="🏃",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# Oculta elementos propios de Streamlit para que la app HTML se vea lo más parecida posible
# a cuando se abre directamente en el navegador.
st.markdown(
    """
    <style>
    .block-container {
        padding-top: 0rem !important;
        padding-bottom: 0rem !important;
        padding-left: 0rem !important;
        padding-right: 0rem !important;
        max-width: 100% !important;
    }
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    header {visibility: hidden;}
    div[data-testid="stVerticalBlock"] {
        gap: 0rem;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

HTML_FILE = Path(__file__).parent / "EduJuegos.html"

if not HTML_FILE.exists():
    st.error("No se encuentra el archivo EduJuegos.html junto a app.py.")
    st.stop()

html = HTML_FILE.read_text(encoding="utf-8")

# La funcionalidad de EduJuegos se mantiene dentro del HTML original.
# Streamlit solo lo muestra dentro de un componente HTML.
components.html(
    html,
    height=1200,
    scrolling=True,
)
