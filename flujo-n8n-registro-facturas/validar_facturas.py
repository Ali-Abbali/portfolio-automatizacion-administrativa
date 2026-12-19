"""Validador Python equivalente a la lógica del flujo n8n: extrae
número, proveedor, base, IVA y total y comprueba base+IVA=total."""

import os
import re

BASE = os.path.dirname(os.path.abspath(__file__))


def numero(texto, patron):
    m = re.search(patron, texto, re.IGNORECASE)
    return float(m.group(1).replace(".", "").replace(",", ".")) if m else None


def extraer(texto):
    m_num = re.search(r"Factura\s+(\S+)", texto, re.IGNORECASE)
    m_prov = re.search(r"Proveedor:\s*(.+)", texto, re.IGNORECASE)
    return {
        "numero": m_num.group(1) if m_num else None,
        "proveedor": m_prov.group(1).strip() if m_prov else None,
        "base": numero(texto, r"Base:\s*([\d.,]+)"),
        "iva": numero(texto, r"IVA[^:]*:\s*([\d.,]+)"),
        "total": numero(texto, r"Total:\s*([\d.,]+)"),
    }


def validar(f):
    errores = []
    if not f["numero"]:
        errores.append("sin número de factura")
    if None in (f["base"], f["iva"], f["total"]):
        errores.append("importes incompletos")
    elif abs(f["base"] + f["iva"] - f["total"]) > 0.01:
        errores.append(f"base+IVA={f['base'] + f['iva']:.2f} no cuadra con total={f['total']:.2f}")
    return errores


def main():
    carpeta = os.path.join(BASE, "ejemplos")
    validas = revision = 0
    for nombre in sorted(os.listdir(carpeta)):
        with open(os.path.join(carpeta, nombre), encoding="utf-8") as fh:
            factura = extraer(fh.read())
        errores = validar(factura)
        if errores:
            revision += 1
            print(
                f"REVISAR  {nombre}  {factura['numero']}  "
                f"{factura['proveedor']}: {'; '.join(errores)}"
            )
        else:
            validas += 1
            print(
                f"OK       {nombre}  {factura['numero']}  {factura['proveedor']}  "
                f"total {factura['total']:.2f} EUR"
            )
    print(f"Resumen: {validas} válidas para registrar, {revision} a revisión manual")


if __name__ == "__main__":
    main()
