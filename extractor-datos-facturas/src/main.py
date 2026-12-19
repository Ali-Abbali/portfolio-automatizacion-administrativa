"""Extractor de datos de facturas en texto (salida típica de un OCR):
número, proveedor, fecha, base, IVA y total, validando base+IVA=total."""

import csv
import os
import re

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def importe(texto, patron):
    m = re.search(patron, texto, re.IGNORECASE)
    return float(m.group(1).replace(".", "").replace(",", ".")) if m else None


def extraer(bloque):
    def campo(patron):
        m = re.search(patron, bloque, re.IGNORECASE)
        return m.group(1).strip() if m else ""

    base = importe(bloque, r"Base imponible:\s*([\d.,]+)")
    iva = importe(bloque, r"IVA[^:]*:\s*([\d.,]+)")
    total = importe(bloque, r"Total:\s*([\d.,]+)")
    if None in (base, iva, total):
        estado = "REVISAR: faltan importes"
    elif abs(base + iva - total) > 0.01:
        estado = f"REVISAR: {base:.2f}+{iva:.2f} != {total:.2f}"
    else:
        estado = "OK"

    def fmt(v):
        return "" if v is None else f"{v:.2f}"

    return {
        "numero": campo(r"Factura\s+(\S+)"),
        "proveedor": campo(r"Proveedor:\s*(.+)"),
        "fecha": campo(r"Fecha:\s*(\S+)"),
        "base": fmt(base),
        "iva": fmt(iva),
        "total": fmt(total),
        "estado": estado,
    }


def main():
    with open(os.path.join(BASE, "datos_ejemplo", "facturas.txt"), encoding="utf-8") as f:
        bloques = [b.strip() for b in f.read().split("===") if b.strip()]
    filas = [extraer(b) for b in bloques]
    for fila in filas:
        print(
            f"{fila['estado']:28} {fila['numero']:10} {fila['proveedor']:26} total {fila['total']}"
        )
    os.makedirs(os.path.join(BASE, "salida"), exist_ok=True)
    destino = os.path.join(BASE, "salida", "facturas_extraidas.csv")
    with open(destino, "w", newline="", encoding="utf-8") as f:
        esc = csv.DictWriter(f, fieldnames=list(filas[0]))
        esc.writeheader()
        esc.writerows(filas)
    ok = sum(1 for f in filas if f["estado"] == "OK")
    print(
        f"Total: {len(filas)} facturas, {ok} válidas, "
        f"{len(filas) - ok} a revisión. Informe: {destino}"
    )


if __name__ == "__main__":
    main()
