"""Dashboard contable en Excel desde movimientos CSV: hoja de datos y
resumen mensual con fórmulas SUMIFS vivas y gráfico de barras."""

import csv
import os

from openpyxl import Workbook
from openpyxl.chart import BarChart, Reference
from openpyxl.styles import Font, PatternFill

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MESES = ["2026-01", "2026-02", "2026-03", "2026-04", "2026-05", "2026-06"]


def cabecera(hoja):
    for celda in hoja[1]:
        celda.font = Font(bold=True, color="FFFFFF")
        celda.fill = PatternFill("solid", fgColor="1F4E79")


def main():
    with open(os.path.join(BASE, "datos_ejemplo", "movimientos.csv"), encoding="utf-8") as f:
        movimientos = list(csv.DictReader(f))
    libro = Workbook()
    datos = libro.active
    datos.title = "Movimientos"
    datos.append(["Fecha", "Mes", "Tipo", "Concepto", "Base", "IVA", "Total"])
    for m in movimientos:
        datos.append(
            [
                m["fecha"],
                m["fecha"][:7],
                m["tipo"],
                m["concepto"],
                float(m["base"]),
                float(m["iva"]),
                float(m["base"]) + float(m["iva"]),
            ]
        )
    cabecera(datos)
    for columna, ancho in zip("ABCDEFG", [12, 10, 10, 34, 12, 10, 12]):
        datos.column_dimensions[columna].width = ancho
    n = len(movimientos) + 1
    resumen = libro.create_sheet("Resumen")
    resumen.append(
        [
            "Mes",
            "Ventas (base)",
            "Gastos (base)",
            "Resultado",
            "IVA repercutido",
            "IVA soportado",
            "IVA a ingresar",
        ]
    )
    cabecera(resumen)
    for i, mes in enumerate(MESES, start=2):
        resumen.cell(row=i, column=1, value=mes)
        resumen.cell(
            row=i,
            column=2,
            value=f'=SUMIFS(Movimientos!$E$2:$E${n},Movimientos!$B$2:$B${n},$A{i},Movimientos!$C$2:$C${n},"venta")',
        )
        resumen.cell(
            row=i,
            column=3,
            value=f'=SUMIFS(Movimientos!$E$2:$E${n},Movimientos!$B$2:$B${n},$A{i},Movimientos!$C$2:$C${n},"gasto")',
        )
        resumen.cell(row=i, column=4, value=f"=B{i}-C{i}")
        resumen.cell(
            row=i,
            column=5,
            value=f'=SUMIFS(Movimientos!$F$2:$F${n},Movimientos!$B$2:$B${n},$A{i},Movimientos!$C$2:$C${n},"venta")',
        )
        resumen.cell(
            row=i,
            column=6,
            value=f'=SUMIFS(Movimientos!$F$2:$F${n},Movimientos!$B$2:$B${n},$A{i},Movimientos!$C$2:$C${n},"gasto")',
        )
        resumen.cell(row=i, column=7, value=f"=E{i}-F{i}")
    fila_total = len(MESES) + 2
    resumen.cell(row=fila_total, column=1, value="TOTAL").font = Font(bold=True)
    for col in range(2, 8):
        letra = chr(64 + col)
        celda = resumen.cell(
            row=fila_total, column=col, value=f"=SUM({letra}2:{letra}{fila_total - 1})"
        )
        celda.font = Font(bold=True)
    for fila in resumen.iter_rows(min_row=2, max_row=fila_total, min_col=2, max_col=7):
        for celda in fila:
            celda.number_format = '#,##0.00 "EUR"'
    for columna, ancho in zip("ABCDEFG", [10, 16, 16, 14, 18, 16, 16]):
        resumen.column_dimensions[columna].width = ancho
    grafico = BarChart()
    grafico.title = "Ventas vs gastos por mes (base imponible)"
    grafico.add_data(
        Reference(resumen, min_col=2, max_col=3, min_row=1, max_row=len(MESES) + 1),
        titles_from_data=True,
    )
    grafico.set_categories(Reference(resumen, min_col=1, min_row=2, max_row=len(MESES) + 1))
    resumen.add_chart(grafico, f"A{fila_total + 2}")
    os.makedirs(os.path.join(BASE, "salida"), exist_ok=True)
    destino = os.path.join(BASE, "salida", "dashboard_contable.xlsx")
    libro.save(destino)
    ventas = sum(float(m["base"]) for m in movimientos if m["tipo"] == "venta")
    gastos = sum(float(m["base"]) for m in movimientos if m["tipo"] == "gasto")
    print(
        f"Movimientos: {len(movimientos)} | Ventas base: {ventas:.2f} EUR | "
        f"Gastos base: {gastos:.2f} EUR | Resultado: {ventas - gastos:.2f} EUR"
    )
    print(f"Excel generado: {destino}")


if __name__ == "__main__":
    main()
