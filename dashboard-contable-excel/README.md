# Dashboard contable en Excel

Libro Excel con movimientos y resumen mensual de ventas, gastos, resultado e IVA, con fórmulas vivas y gráfico.

[← Volver al índice](../README.md)

![Salida de ejemplo](../assets/dashboard-contable-excel.png)

## Problema

El resumen mensual contable se suele montar a mano desde los movimientos, con sumas que quedan obsoletas en cuanto se añade una fila.

## Qué hace

- Genera un libro con hoja de movimientos y hoja de resumen mensual.
- Ventas, gastos, resultado e IVA por mes calculados con fórmulas `SUMIFS` vivas sobre los movimientos.
- Totales del periodo y gráfico de barras de evolución mensual.

**Revisión humana:** Las cifras salen de los movimientos introducidos; la revisión contable y los ajustes siguen siendo manuales.

## Salida de ejemplo

Con los datos de ejemplo incluidos en la carpeta:

```text
Movimientos: 18 | Ventas base: 61300.00 EUR | Gastos base: 40550.00 EUR | Resultado: 20750.00 EUR
Excel generado: salida/dashboard_contable.xlsx
```

## Cómo ejecutarlo

En Windows, doble clic en `ejecutar.bat`, o desde una terminal en esta carpeta:

```bash
pip install openpyxl
python src/main.py
```

Requiere Python 3.11+. Sin claves ni servicios externos.

## Cómo funciona

1. Leer movimientos de ejemplo (CSV).
2. Crear hoja de movimientos y resumen mensual.
3. Insertar fórmulas SUMIFS, totales y gráfico.
4. Guardar `salida/dashboard_contable.xlsx`.

## Estructura

`src/main.py · datos_ejemplo/movimientos.csv · salida/dashboard_contable.xlsx` · `ejecutar.bat`

## Roadmap

- [ ] Comparativa con el ejercicio anterior
- [ ] Desglose de IVA por tipo
- [ ] Importación desde extracto bancario

---

Datos 100% ficticios. Proyecto personal desarrollado con apoyo de IA.
