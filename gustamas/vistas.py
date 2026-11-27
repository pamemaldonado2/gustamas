"""Capa de presentación: pantallas de cada opción del menú."""
import altair as alt
import pandas as pd
import streamlit as st

from .catalogo import OPCIONES_MENU, PRODUCTOS, UMBRAL_STOCK_BAJO
from .estado import ejecutar_opcion, ir_a, procesar_opcion_escrita, reabrir_sistema, volver_al_menu
from .logica import Sistema
from .ui import (ancho_completo, encabezado, formato_bs, mostrar_aviso,
                 tarjeta_kpi, tarjeta_opcion)

VERDE, OLIVA, DORADO, AMBAR, ROJO = "#1F3A2B", "#6B7A3A", "#B8975A", "#C98A2B", "#B5483A"


# ------------------------- BARRA LATERAL -------------------------

def barra_lateral() -> None:
    with st.sidebar:
        st.markdown(
            '<div class="marca"><div class="marca-logo">🥣</div>'
            '<div class="marca-nombre">GUSTAMÁS</div>'
            '<div class="marca-lema">Granolas &amp; productos artesanales</div></div>',
            unsafe_allow_html=True)
        if not st.session_state.activo:
            return
        st.markdown('<div class="menu-titulo">MENÚ PRINCIPAL</div>', unsafe_allow_html=True)
        for numero, (vista, icono, titulo, _) in OPCIONES_MENU.items():
            activo = st.session_state.vista == vista
            st.button(f"{icono}  {numero}. {titulo}", key=f"nav_{numero}",
                      type="primary" if activo else "secondary",
                      on_click=ejecutar_opcion, args=(numero,))
        st.markdown('<div class="menu-titulo">ELEGIR POR NÚMERO</div>', unsafe_allow_html=True)
        st.text_input("Opción (1 al 5)", key="opcion_escrita", placeholder="Ej: 1",
                      on_change=procesar_opcion_escrita, label_visibility="collapsed")


# ------------------------- MENÚ PRINCIPAL -------------------------

def vista_menu(_: Sistema) -> None:
    encabezado("🌾", "Menú Principal", "¿Qué deseas hacer hoy? Elige una opción para continuar.")
    for nivel, texto in st.session_state.avisos:
        mostrar_aviso(nivel, texto)
    st.session_state.avisos = []

    numeros = list(OPCIONES_MENU)
    for fila in (numeros[:3], numeros[3:]):
        columnas = st.columns(3)
        for columna, numero in zip(columnas, fila):
            _, icono, titulo, descripcion = OPCIONES_MENU[numero]
            with columna:
                tarjeta_opcion(numero, icono, titulo, descripcion)
                st.button(f"Abrir opción {numero}", key=f"menu_{numero}",
                          on_click=ejecutar_opcion, args=(numero,))


# ------------------------- OPCIÓN 1: PEDIDO -------------------------

def _selector_producto(prefijo: str) -> tuple[str, str]:
    col1, col2 = st.columns(2)
    producto = col1.selectbox("Producto", list(PRODUCTOS), key=f"{prefijo}_producto")
    presentacion = col2.selectbox("Tamaño / presentación", list(PRODUCTOS[producto]),
                                  key=f"{prefijo}_pres_{producto}")
    return producto, presentacion


def vista_pedido(sistema: Sistema) -> None:
    encabezado("🛒", "Nuevo Pedido", "Registra una venta: se descuenta el stock y se suman los ingresos.")
    with st.container(border=True):
        cliente = st.text_input("Cliente", key="ped_cliente", placeholder="Nombre del cliente")
        producto, presentacion = _selector_producto("ped")
        cantidad = st.number_input("Cantidad", min_value=0, step=1, value=1, key="ped_cantidad")

        precio = sistema.precio(producto, presentacion)
        stock = sistema.stock(producto, presentacion)
        k1, k2, k3 = st.columns(3)
        k1.markdown(tarjeta_kpi("Precio unitario", formato_bs(precio), "🏷️"), unsafe_allow_html=True)
        k2.markdown(tarjeta_kpi("Stock disponible", str(stock), "📦"), unsafe_allow_html=True)
        k3.markdown(tarjeta_kpi("Total a cobrar", formato_bs(precio * cantidad), "💰", "dorado"),
                    unsafe_allow_html=True)
        st.write("")
        if st.button("Registrar pedido", type="primary", key="ped_enviar"):
            volver_al_menu(sistema.registrar_pedido(cliente, producto, presentacion, cantidad))
            st.rerun()


# ------------------------- OPCIÓN 2: GASTO -------------------------

def vista_gasto(sistema: Sistema) -> None:
    encabezado("🧾", "Registrar Gasto", "Anota los insumos comprados (coco, avena, miel...) y su monto.")
    with st.container(border=True):
        concepto = st.text_input("¿Qué se compró?", key="gas_concepto",
                                 placeholder="Ej: Coco, avena, miel")
        monto = st.number_input("Monto (Bs)", min_value=0.0, step=1.0, format="%.2f", key="gas_monto")
        if st.button("Registrar gasto", type="primary", key="gas_enviar"):
            volver_al_menu(sistema.registrar_gasto(concepto, monto))
            st.rerun()


# ------------------------- OPCIÓN 3: STOCK -------------------------

def vista_stock(sistema: Sistema) -> None:
    encabezado("📦", "Agregar Stock", "Suma las bolsas nuevas de un lote al inventario actual.")
    with st.container(border=True):
        producto, presentacion = _selector_producto("stk")
        cantidad = st.number_input("Cantidad de bolsas nuevas", min_value=0, step=1, value=1,
                                   key="stk_cantidad")
        st.markdown(tarjeta_kpi("Stock actual", str(sistema.stock(producto, presentacion)), "📦"),
                    unsafe_allow_html=True)
        st.write("")
        if st.button("Agregar al inventario", type="primary", key="stk_enviar"):
            volver_al_menu(sistema.agregar_stock(producto, presentacion, cantidad))
            st.rerun()


# ------------------------- OPCIÓN 4: CUENTAS -------------------------

def _grafico_balance(sistema: Sistema):
    df = pd.DataFrame({"Concepto": ["Ingresos", "Egresos", "Ganancia neta"],
                       "Bs": [sistema.ingresos, sistema.egresos, sistema.ganancia_neta]})
    return (alt.Chart(df).mark_bar(cornerRadiusTopLeft=8, cornerRadiusTopRight=8, size=56)
            .encode(x=alt.X("Concepto", sort=None, title=None, axis=alt.Axis(labelAngle=0)),
                    y=alt.Y("Bs", title="Bolivianos (Bs)"),
                    color=alt.Color("Concepto", legend=None, scale=alt.Scale(
                        domain=["Ingresos", "Egresos", "Ganancia neta"], range=[OLIVA, AMBAR, VERDE])),
                    tooltip=["Concepto", "Bs"])
            .properties(height=280).configure_view(strokeWidth=0))


def _grafico_stock(reporte: pd.DataFrame):
    df = reporte.assign(Item=reporte["Producto"] + " · " + reporte["Presentación"])
    return (alt.Chart(df).mark_bar(cornerRadiusTopRight=6, cornerRadiusBottomRight=6)
            .encode(y=alt.Y("Item", sort=None, title=None), x=alt.X("Stock", title="Bolsas / unidades"),
                    color=alt.Color("Estado", legend=alt.Legend(title=None, orient="bottom"),
                                    scale=alt.Scale(domain=["Disponible", "Stock bajo"], range=[OLIVA, AMBAR])),
                    tooltip=["Producto", "Presentación", "Stock", "Estado"])
            .properties(height=max(300, 24 * len(df))).configure_view(strokeWidth=0))


def vista_cuentas(sistema: Sistema) -> None:
    encabezado("📊", "Balance y Reporte de Stock", "Ganancia neta = Ingresos − Egresos.")
    columnas = st.columns(4)
    kpis = [("Total vendido", formato_bs(sistema.ingresos), "💵", ""),
            ("Total gastado", formato_bs(sistema.egresos), "🧾", ""),
            ("Ganancia neta", formato_bs(sistema.ganancia_neta), "📈", "dorado"),
            ("Bolsas que quedan", str(sistema.total_unidades), "📦", "")]
    for columna, (etiqueta, valor, icono, variante) in zip(columnas, kpis):
        columna.markdown(tarjeta_kpi(etiqueta, valor, icono, variante), unsafe_allow_html=True)

    reporte = pd.DataFrame(sistema.reporte_inventario())
    st.write("")
    g1, g2 = st.columns(2)
    with g1.container(border=True):
        st.subheader("Balance económico")
        st.altair_chart(_grafico_balance(sistema), **ancho_completo())
    with g2.container(border=True):
        st.subheader("Inventario por producto")
        st.altair_chart(_grafico_stock(reporte), **ancho_completo())

    st.subheader("Reporte de inventario")
    reporte["Estado"] = reporte["Estado"].map(
        {"Disponible": "🟢 Disponible", "Stock bajo": f"🟠 Stock bajo (≤ {UMBRAL_STOCK_BAJO})"})
    st.dataframe(reporte, hide_index=True, **ancho_completo())

    if sistema.pedidos:
        st.subheader("Pedidos registrados")
        st.dataframe(pd.DataFrame(sistema.pedidos), hide_index=True, **ancho_completo())
    if sistema.gastos:
        st.subheader("Gastos registrados")
        st.dataframe(pd.DataFrame(sistema.gastos), hide_index=True, **ancho_completo())
    st.button("← Volver al menú principal", key="cuentas_volver", on_click=ir_a, args=("menu",))


# ------------------------- OPCIÓN 5: SALIR -------------------------

def vista_despedida(_: Sistema | None = None) -> None:
    st.markdown(
        '<div class="despedida"><div class="hero-icono">🌿</div><h1>¡Hasta pronto!</h1>'
        '<p>Gracias por utilizar el Sistema de Gestión GUSTAMÁS.<br>'
        'El sistema se ha cerrado de forma segura.</p></div>', unsafe_allow_html=True)
    st.button("Volver a abrir el sistema", type="primary", key="reabrir", on_click=reabrir_sistema)


VISTAS = {"menu": vista_menu, "pedido": vista_pedido, "gasto": vista_gasto,
          "stock": vista_stock, "cuentas": vista_cuentas}
