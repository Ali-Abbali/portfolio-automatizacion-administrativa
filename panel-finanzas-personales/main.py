"""Panel de finanzas personales: previsión de 6 meses con ingresos,
gastos fijos y pagos puntuales; marca meses críticos y el colchón."""

import csv
import os

BASE = os.path.dirname(os.path.abspath(__file__))
INGRESO_MENSUAL = 325.00
GASTOS_FIJOS = {"Alquiler": 243.00, "Cuota préstamo": 60.81}
PAGOS_PUNTUALES = {
    "2026-01": [("Ordenador (1/2)", 250.00)],
    "2026-02": [("Ordenador (2/2)", 250.00)],
}
MESES = ["2026-01", "2026-02", "2026-03", "2026-04", "2026-05", "2026-06"]


def main():
    filas, acumulado = [], 0.0
    for mes in MESES:
        puntuales = PAGOS_PUNTUALES.get(mes, [])
        salidas = sum(GASTOS_FIJOS.values()) + sum(i for _, i in puntuales)
        balance = INGRESO_MENSUAL - salidas
        acumulado += balance
        alerta = "CRÍTICO" if balance < 0 else "ok"
        detalle = ", ".join(nombre for nombre, _ in puntuales) or "-"
        filas.append(
            {
                "mes": mes,
                "ingresos": f"{INGRESO_MENSUAL:.2f}",
                "salidas": f"{salidas:.2f}",
                "balance": f"{balance:.2f}",
                "acumulado": f"{acumulado:.2f}",
                "alerta": alerta,
                "detalle": detalle,
            }
        )
        print(
            f"{mes}  ingresos {INGRESO_MENSUAL:7.2f}  salidas {salidas:7.2f}  "
            f"balance {balance:+8.2f}  acumulado {acumulado:+8.2f}  [{alerta}] {detalle}"
        )
    peor = min(float(f["acumulado"]) for f in filas)
    if peor < 0:
        print(f"Alerta: haría falta un colchón de {-peor:.2f} EUR para no quedar en negativo.")
    os.makedirs(os.path.join(BASE, "salida"), exist_ok=True)
    destino = os.path.join(BASE, "salida", "prevision.csv")
    with open(destino, "w", newline="", encoding="utf-8") as f:
        esc = csv.DictWriter(f, fieldnames=list(filas[0]))
        esc.writeheader()
        esc.writerows(filas)
    print(f"Informe: {destino}")


if __name__ == "__main__":
    main()
