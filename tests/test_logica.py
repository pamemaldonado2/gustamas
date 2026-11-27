"""Pruebas de la lógica según el diagrama de flujo (ejecutar: python -m pytest)."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from gustamas.catalogo import PRODUCTOS  # noqa: E402
from gustamas.logica import Sistema, interpretar_opcion  # noqa: E402

P, G = "Granola con Miel", "Grande (500 gr)"


def test_carga_inicial():
    s = Sistema()
    assert len(PRODUCTOS) == 9 and s.ingresos == 0 and s.egresos == 0
    assert s.total_unidades == 0 and len(s.inventario) == 15


def test_pedido_sin_stock():
    s = Sistema()
    r = s.registrar_pedido("Ana", P, G, 1)
    assert not r.ok and s.ingresos == 0


def test_pedido_con_stock_y_alerta():
    s = Sistema()
    s.agregar_stock(P, G, 5)
    r = s.registrar_pedido("Ana", P, G, 2)
    assert r.ok and r.alerta and s.stock(P, G) == 3 and s.ingresos == 62


def test_pedido_sin_alerta():
    s = Sistema()
    s.agregar_stock(P, G, 10)
    assert s.registrar_pedido("", P, G, 2).alerta is None


def test_gasto():
    s = Sistema()
    assert not s.registrar_gasto("Coco", 0).ok
    assert s.registrar_gasto("Coco", 40).ok and s.egresos == 40


def test_stock_invalido_y_valido():
    s = Sistema()
    assert not s.agregar_stock(P, G, 0).ok
    assert s.agregar_stock(P, G, 4).ok and s.stock(P, G) == 4


def test_ganancia_y_opciones():
    s = Sistema()
    s.agregar_stock(P, G, 5)
    s.registrar_pedido("A", P, G, 1)
    s.registrar_gasto("Miel", 11)
    assert s.ganancia_neta == 20
    assert interpretar_opcion("3") == 3 and interpretar_opcion("7") is None
    assert interpretar_opcion("abc") is None
