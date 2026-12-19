"""Conciliador de facturas y recibos (datos ficticios).

Regla de cruce: importe exacto + fecha del recibo dentro de 10 días
de la factura. Si hay más de un candidato, es DUDOSO y va a revisión
manual. Nunca se fuerza un cruce.

TODO Ali: este esqueleto funciona; tu trabajo es entenderlo, romperlo
con casos nuevos y mejorarlo. Pistas en el plan de portfolio.
"""
import csv
import os
from datetime import date

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MARGEN_DIAS = 10


def leer_csv(ruta):
    with open(ruta, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def a_centimos(importe):
    return round(float(importe) * 100)


def a_fecha(texto):
    return date.fromisoformat(texto)


def conciliar(facturas, recibos):
    usados = set()
    resultado = []
    for factura in facturas:
        importe = a_centimos(factura["importe"])
        fecha = a_fecha(factura["fecha"])
        candidatos = [
            i for i, recibo in enumerate(recibos)
            if i not in usados
            and a_centimos(recibo["importe"]) == importe
            and 0 <= (a_fecha(recibo["fecha"]) - fecha).days <= MARGEN_DIAS
        ]
        if len(candidatos) == 1:
            usados.add(candidatos[0])
            estado, motivo = "conciliado", "importe y fecha dentro del margen"
        elif len(candidatos) > 1:
            estado, motivo = "dudoso", "varios recibos posibles: revisión manual"
        else:
            estado, motivo = "sin recibo", "ningún recibo con ese importe en el margen"
        resultado.append({**factura, "estado": estado, "motivo": motivo})
    return resultado


def main():
    facturas = leer_csv(os.path.join(BASE, "datos_ejemplo", "facturas.csv"))
    recibos = leer_csv(os.path.join(BASE, "datos_ejemplo", "recibos.csv"))
    resultado = conciliar(facturas, recibos)
    salida = os.path.join(BASE, "salida")
    os.makedirs(salida, exist_ok=True)
    with open(os.path.join(salida, "resultado.csv"), "w", newline="", encoding="utf-8") as f:
        escritor = csv.DictWriter(f, fieldnames=list(resultado[0].keys()))
        escritor.writeheader()
        escritor.writerows(resultado)
    for estado in ("conciliado", "sin recibo", "dudoso"):
        filas = [r for r in resultado if r["estado"] == estado]
        total = sum(float(r["importe"]) for r in filas)
        print(f"{estado}: {len(filas)} facturas, {total:.2f} EUR")
    print("Resultado en salida/resultado.csv")


if __name__ == "__main__":
    main()
