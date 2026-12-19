"""Concilia facturas emitidas con recibos bancarios por referencia y,
en su defecto, por importe único. Lo ambiguo o con diferencia de
importe queda para revisión manual: nunca se fuerza un cruce dudoso."""

import csv
import os
from collections import defaultdict

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def leer(nombre):
    with open(os.path.join(BASE, "datos_ejemplo", nombre), encoding="utf-8") as f:
        return list(csv.DictReader(f))


def conciliar(facturas, recibos):
    """Devuelve (filas, recibos_huerfanos). Función pura, testeable."""
    por_ref = {r["referencia"]: r for r in recibos if r["referencia"]}
    por_importe = defaultdict(list)
    for r in recibos:
        por_importe[round(float(r["importe"]), 2)].append(r)
    usados, filas = set(), []
    for fac in facturas:
        importe = round(float(fac["importe"]), 2)
        recibo, estado, nota = None, "", ""
        candidato = por_ref.get(fac["numero"])
        if candidato and candidato["id"] not in usados:
            recibo = candidato
            if round(float(candidato["importe"]), 2) == importe:
                estado = "CONCILIADA"
            else:
                estado = "REVISAR"
                nota = (
                    f"Referencia ok, importe distinto: {importe:.2f} "
                    f"vs {float(candidato['importe']):.2f}"
                )
        else:
            libres = [r for r in por_importe[importe] if r["id"] not in usados]
            if len(libres) == 1:
                recibo, estado, nota = libres[0], "CONCILIADA", "Cruzada por importe único"
            elif len(libres) > 1:
                estado, nota = "REVISAR", f"{len(libres)} recibos con el mismo importe"
            else:
                estado, nota = "SIN RECIBO", "Sin recibo que la cubra"
        if recibo:
            usados.add(recibo["id"])
        filas.append(
            {
                "factura": fac["numero"],
                "cliente": fac["cliente"],
                "importe": f"{importe:.2f}",
                "estado": estado,
                "recibo": recibo["id"] if recibo else "",
                "nota": nota,
            }
        )
    huerfanos = [r for r in recibos if r["id"] not in usados]
    return filas, huerfanos


def main():
    filas, huerfanos = conciliar(leer("facturas.csv"), leer("recibos.csv"))
    os.makedirs(os.path.join(BASE, "salida"), exist_ok=True)
    destino = os.path.join(BASE, "salida", "resultado.csv")
    with open(destino, "w", newline="", encoding="utf-8") as f:
        esc = csv.DictWriter(f, fieldnames=list(filas[0]))
        esc.writeheader()
        esc.writerows(filas)
    resumen = defaultdict(int)
    for fila in filas:
        resumen[fila["estado"]] += 1
    print(f"Facturas procesadas: {len(filas)}")
    for estado, n in sorted(resumen.items()):
        print(f"  {estado}: {n}")
    print(f"Recibos sin factura asociada: {len(huerfanos)}")
    for r in huerfanos:
        print(f"  - {r['id']} {r['concepto']} {float(r['importe']):.2f} EUR")
    print(f"Informe: {destino}")


if __name__ == "__main__":
    main()
