"""GUSTAMÁS · Sistema de Gestión. Ejecutar con: streamlit run app.py"""
import streamlit as st

st.set_page_config(page_title="Gustamás | Gestión", page_icon="🥣", layout="wide")

from gustamas.estado import inicializar_estado  # noqa: E402
from gustamas.ui import cargar_estilos  # noqa: E402
from gustamas.vistas import VISTAS, barra_lateral, vista_despedida  # noqa: E402


def main() -> None:
    cargar_estilos()
    inicializar_estado()                 # INICIO: datos iniciales en cero
    barra_lateral()
    if not st.session_state.activo:      # ¿quiere seguir usando el sistema? NO
        vista_despedida()
        return
    VISTAS[st.session_state.vista](st.session_state.sistema)


main()
