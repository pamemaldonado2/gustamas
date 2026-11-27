"""Lógica de negocio pura (sin Streamlit). Implementa el diagrama de flujo."""
from dataclasses import dataclass, field
from datetime import datetime

from .catalogo import PRODUCTOS, UMBRAL_STOCK_BAJO


@dataclass
class Resultado:
    ok: bool
    mensaje: str
    alerta: str | None = None


def _inventario_inicial() -> dict:
    """Inventario en cero para las presentaciones de los 9 productos."""
    return {(prod, pres): 0 for prod, pr in PRODUCTOS.items() for pres in pr}


def _ahora() -> str:
    return datetime.now().strftime("%d/%m/%Y %H:%M")


def interpretar_opcion(texto: str) -> int | None:
    """Devuelve la opción (1-5) o None si es inválida."""
    texto = str(texto).strip()
    return int(texto) if texto in {"1", "2", "3", "4", "5"} else None


@dataclass
class Sistema:
    """Datos en sesión: inventario, ingresos, egresos, pedidos y gastos."""
    inventario: dict = field(default_factory=_inventario_inicial)
    ingresos: float = 0.0
    egresos: float = 0.0
    pedidos: list = field(default_factory=list)
    gastos: list = field(default_factory=list)

    # ---- consultas ----
    def precio(self, producto: str, presentacion: str) -> int:
        return PRODUCTOS[producto][presentacion]

    def stock(self, producto: str, presentacion: str) -> int:
        return self.inventario[(producto, presentacion)]

    @property
    def ganancia_neta(self) -> float:
        return self.ingresos - self.egresos

    @property
    def total_unidades(self) -> int:
        return sum(self.inventario.values())

    def reporte_inventario(self) -> list[dict]:
        return [
            {
                "Producto": prod,
                "Presentación": pres,
                "Stock": cant,
                "Estado": "Stock bajo" if cant <= UMBRAL_STOCK_BAJO else "Disponible",
            }
            for (prod, pres), cant in self.inventario.items()
        ]

    # ---- OPCIÓN 1: pedido ----
    def registrar_pedido(self, cliente, producto, presentacion, cantidad) -> Resultado:
        cantidad = int(cantidad)
        if cantidad <= 0:
            return Resultado(False, "Cantidad no válida.")
        disponible = self.stock(producto, presentacion)
        if cantidad > disponible:
            return Resultado(False, f"No alcanza el stock. Disponible: {disponible}.")

        precio = self.precio(producto, presentacion)
        total = precio * cantidad
        self.inventario[(producto, presentacion)] -= cantidad
        self.ingresos += total
        self.pedidos.append({
            "Fecha": _ahora(), "Cliente": (cliente or "").strip() or "No especificado",
            "Producto": producto, "Presentación": presentacion,
            "Cantidad": cantidad, "Precio unit. (Bs)": precio, "Total (Bs)": total,
        })

        restante = self.stock(producto, presentacion)
        alerta = None
        if restante <= UMBRAL_STOCK_BAJO:
            alerta = (f"ALERTA: Poco stock. Quedan {restante} de "
                      f"{producto} ({presentacion}). Se recomienda reponer.")
        return Resultado(True, f"Venta registrada. Total a cobrar: Bs {total:,.2f}", alerta)

    # ---- OPCIÓN 2: gasto ----
    def registrar_gasto(self, concepto, monto) -> Resultado:
        if not (concepto or "").strip():
            return Resultado(False, "Escribe qué se compró.")
        if monto is None or monto <= 0:
            return Resultado(False, "Monto no válido: debe ser mayor a 0 Bs.")
        self.egresos += float(monto)
        self.gastos.append({"Fecha": _ahora(), "Concepto": concepto.strip(),
                            "Monto (Bs)": float(monto)})
        return Resultado(True, "Gasto guardado correctamente.")

    # ---- OPCIÓN 3: stock ----
    def agregar_stock(self, producto, presentacion, cantidad) -> Resultado:
        cantidad = int(cantidad)
        if cantidad <= 0:
            return Resultado(False, "Cantidad no válida.")
        self.inventario[(producto, presentacion)] += cantidad
        return Resultado(True, "Inventario actualizado. Stock actual de "
                         f"{producto} ({presentacion}): {self.stock(producto, presentacion)}.")
