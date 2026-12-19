"""Control de vencimientos de pagos: clasifica los pendientes por
urgencia y calcula el desembolso de los próximos 7 y 30 días."""

import csv
import os
from datetime import date

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
HOY = date(2026, 1, 15)  # fecha de referencia del ejemplo


def clasificar(dias):
    if dias < 0:
        return "VENCIDO"
    if dias <= 7:
        return "ESTA SEMANA"
    if dias <= 30:
        return "ESTE MES"
    return "MÁS ADELANTE"


def main():
    with open(os.path.join(BASE, "datos_ejemplo", "pagos.csv"), encoding="utf-8") as f:
        pagos = [p for p in csv.DictReader(f) if p["estado"] == "pendiente"]
    filas = []
    for p in pagos:
        dias = (date.fromisoformat(p["vencimiento"]) - HOY).days
        filas.append(
            {**p, "dias": dias, "prioridad": clasificar(dias), "importe_num": float(p["importe"])}
        )
    filas.sort(key=lambda p: p["dias"])
    print(f"Pagos pendientes a {HOY.isoformat()}: {len(filas)}")
    for p in filas:
        print(
            f"  {p['prioridad']:14} {p['vencimiento']} ({p['dias']:+d} días) "
            f"{p['proveedor']:28} {p['importe_num']:>9.2f} EUR  {p['concepto']}"
        )
    for plazo in (7, 30):
        total = sum(p["importe_num"] for p in filas if p["dias"] <= plazo)
        print(f"Desembolso próximos {plazo} días (incl. vencidos): {total:.2f} EUR")
    os.makedirs(os.path.join(BASE, "salida"), exist_ok=True)
    destino = os.path.join(BASE, "salida", "vencimientos.csv")
    with open(destino, "w", newline="", encoding="utf-8") as f:
        esc = csv.writer(f)
        esc.writerow(["proveedor", "concepto", "importe", "vencimiento", "dias", "prioridad"])
        for p in filas:
            esc.writerow(
                [
                    p["proveedor"],
                    p["concepto"],
                    f"{p['importe_num']:.2f}",
                    p["vencimiento"],
                    p["dias"],
                    p["prioridad"],
                ]
            )
    print(f"Informe: {destino}")


if __name__ == "__main__":
    main()
