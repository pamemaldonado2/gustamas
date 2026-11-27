# 🥣 GUSTAMÁS · Sistema de Gestión

Control de pedidos, gastos, ingresos e inventario para el emprendimiento artesanal de Luis y Adriana Cortez.
Implementado en **Python + Streamlit** siguiendo el diagrama de flujo y la arquitectura en 3 capas de la presentación (SIS-111).

## Ejecutar
```bash
pip install -r requirements.txt
streamlit run app.py
```

## Estructura
```
app.py                 # Punto de entrada (INICIO y ciclo del menú)
requirements.txt
assets/styles.css      # Identidad visual (verde oscuro, oliva, beige, crema, dorado)
gustamas/
  catalogo.py          # Datos: 9 productos con precios y opciones del menú
  logica.py            # Lógica de negocio pura (validaciones, cálculos, alertas)
  estado.py            # Datos en sesión y navegación del menú
  ui.py                # Componentes visuales reutilizables
  vistas.py            # Pantallas de las opciones 1 a 5
tests/test_logica.py   # Pruebas de los caminos del diagrama
```

## Correspondencia con el diagrama de flujo
| Diagrama | Implementación |
|---|---|
| Cargar datos iniciales (9 productos, inventario e ingresos/egresos en 0) | `inicializar_estado()` + `Sistema` |
| ¿Sigue usando el sistema? SÍ → menú / NO → despedida y fin | `st.session_state.activo` |
| Opción 1 Pedido: valida stock, calcula total, descuenta, suma ingresos, alerta si quedan ≤ 3 | `Sistema.registrar_pedido` |
| Opción 2 Gasto: monto > 0, suma a egresos | `Sistema.registrar_gasto` |
| Opción 3 Stock: cantidad > 0, suma al inventario | `Sistema.agregar_stock` |
| Opción 4 Cuentas: Ganancia = Ingresos − Egresos + reporte de inventario | `vista_cuentas` |
| Opción 5 Salir | `vista_despedida` |
| Otra opción → «Elige un número del 1 al 5» | Campo «Elegir por número» del menú lateral |
| Toda opción (también los errores) vuelve al menú | `volver_al_menu()` |

## Pruebas
```bash
python -m pytest tests
```

> Los datos viven en la sesión del navegador (como indica la arquitectura): se reinician al recargar la página.
