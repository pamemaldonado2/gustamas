"""Estado de sesión y navegación del menú (ciclo continuo hasta Salir)."""
import streamlit as st

from .catalogo import MENSAJE_OPCION_INVALIDA, OPCIONES_MENU
from .logica import Resultado, Sistema, interpretar_opcion


def inicializar_estado() -> None:
    """INICIO: carga catálogo, inventario e ingresos/egresos en 0."""
    st.session_state.setdefault("sistema", Sistema())
    st.session_state.setdefault("activo", True)      # ¿sigue usando el sistema?
    st.session_state.setdefault("vista", "menu")
    st.session_state.setdefault("avisos", [])


def agregar_aviso(nivel: str, texto: str) -> None:
    st.session_state.avisos.append((nivel, texto))


def ir_a(vista: str) -> None:
    st.session_state.vista = vista


def volver_al_menu(resultado: Resultado | None = None) -> None:
    """Todas las opciones terminan regresando al menú principal."""
    if resultado:
        if resultado.ok:
            agregar_aviso("exito", resultado.mensaje)
            if resultado.alerta:
                agregar_aviso("alerta", resultado.alerta)
        else:
            agregar_aviso("error", resultado.mensaje)
    ir_a("menu")


def ejecutar_opcion(numero: int) -> None:
    """Evalúa la opción elegida (1-5)."""
    vista = OPCIONES_MENU[numero][0]
    if vista == "salir":
        st.session_state.activo = False
    else:
        ir_a(vista)


def procesar_opcion_escrita() -> None:
    """Opción escrita a mano: si no es 1-5 muestra el aviso del diagrama."""
    texto = st.session_state.get("opcion_escrita", "")
    st.session_state.opcion_escrita = ""
    if not texto.strip():
        return
    numero = interpretar_opcion(texto)
    if numero is None:
        agregar_aviso("error", MENSAJE_OPCION_INVALIDA)
        ir_a("menu")
    else:
        ejecutar_opcion(numero)


def reabrir_sistema() -> None:
    st.session_state.activo = True
    ir_a("menu")
