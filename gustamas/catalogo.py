"""Datos fijos del sistema: catálogo de 9 productos y opciones del menú."""

UMBRAL_STOCK_BAJO = 3
MENSAJE_OPCION_INVALIDA = "Elige un número del 1 al 5"

PRODUCTOS = {
    "Granola cero azúcar añadida": {"Grande (500 gr)": 31, "Mediana (200 gr)": 22},
    "Granola con Miel": {"Grande (500 gr)": 31, "Mediana (200 gr)": 22},
    "Granola de chocolate": {"Grande (500 gr)": 36, "Mediana (200 gr)": 25},
    "Granola de chocolate con stevia": {"Grande (500 gr)": 36, "Mediana (200 gr)": 25},
    "Granola con frutos rojos": {"Grande (500 gr)": 36, "Mediana (200 gr)": 25},
    "Granola con Stevia": {"Grande (500 gr)": 32, "Mediana (200 gr)": 23},
    "Brownie de granola sin harina": {"Unidad": 11},
    "Barra de cereal": {"Unidad": 12},
    "Granola KETO": {"Presentación (150 gr)": 25},
}

# número -> (vista, icono, título, descripción)
OPCIONES_MENU = {
    1: ("pedido", "🛒", "Nuevo Pedido", "Registra una venta, descuenta el stock y suma a los ingresos."),
    2: ("gasto", "🧾", "Registrar Gasto", "Anota la compra de insumos y súmala a los egresos."),
    3: ("stock", "📦", "Agregar Stock", "Suma un nuevo lote de bolsas al inventario."),
    4: ("cuentas", "📊", "Ver Cuentas", "Ingresos, egresos, ganancia neta y reporte de inventario."),
    5: ("salir", "🚪", "Salir", "Cierra el sistema de forma segura."),
}
