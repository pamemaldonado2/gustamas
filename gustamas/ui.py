"""Componentes visuales reutilizables."""
from pathlib import Path

import streamlit as st

RUTA_CSS = Path(__file__).resolve().parent.parent / "assets" / "styles.css"
ICONOS_AVISO = {"exito": "✅", "error": "⛔", "alerta": "⚠️"}


def cargar_estilos() -> None:
    css = RUTA_CSS.read_text(encoding="utf-8")
    st.markdown(f"<style>{css}</style>", unsafe_allow_html=True)


def formato_bs(valor: float) -> str:
    return f"Bs {valor:,.2f}"


def encabezado(icono: str, titulo: str, subtitulo: str) -> None:
    st.markdown(
        f'<div class="hero"><div class="hero-icono">{icono}</div><div>'
        f'<h1>{titulo}</h1><p>{subtitulo}</p></div></div>',
        unsafe_allow_html=True)


def mostrar_aviso(nivel: str, texto: str) -> None:
    st.markdown(
        f'<div class="aviso aviso-{nivel}"><span>{ICONOS_AVISO[nivel]}</span>'
        f'<div>{texto}</div></div>', unsafe_allow_html=True)


def tarjeta_kpi(etiqueta: str, valor: str, icono: str, variante: str = "") -> str:
    return (f'<div class="kpi {variante}"><div class="kpi-icono">{icono}</div>'
            f'<div class="kpi-etiqueta">{etiqueta}</div>'
            f'<div class="kpi-valor">{valor}</div></div>')


def tarjeta_opcion(numero: int, icono: str, titulo: str, descripcion: str) -> None:
    st.markdown(
        f'<div class="tarjeta-opcion"><div class="tarjeta-num">{numero}</div>'
        f'<div class="tarjeta-icono">{icono}</div><h3>{titulo}</h3>'
        f'<p>{descripcion}</p></div>', unsafe_allow_html=True)


def ancho_completo() -> dict:
    """Argumentos de ancho completo compatibles con distintas versiones de Streamlit."""
    partes = st.__version__.split(".")
    version = (int(partes[0]), int(partes[1]))
    return {"width": "stretch"} if version >= (1, 50) else {"use_container_width": True}
