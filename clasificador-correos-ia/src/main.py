"""Clasificador de correos por reglas de palabras clave, con urgencia.
Empates y correos sin coincidencias van a revisión humana. Incluye el
prompt equivalente para LLM en prompt.txt."""

import csv
import os
import re
import unicodedata

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
REGLAS = [
    ("FACTURA_PROVEEDOR", ["factura", "vencimiento", "pago pendiente"]),
    ("CLIENTE", ["pedido", "presupuesto", "entrega", "reclamacion"]),
    ("ADMINISTRACION", ["nomina", "contrato", "vacaciones", "certificado"]),
    ("SOPORTE", ["error", "no funciona", "acceso", "contrasena"]),
    ("COMERCIAL", ["oferta", "descuento", "promocion", "newsletter"]),
]
URGENTES = ["urgente", "hoy mismo", "vencido", "ultimo aviso", "inmediato"]


def normalizar(texto):
    return "".join(
        c for c in unicodedata.normalize("NFD", texto.lower()) if unicodedata.category(c) != "Mn"
    )


def clasificar(asunto, cuerpo):
    texto = normalizar(asunto + " " + cuerpo)
    puntos = {tipo: sum(1 for palabra in palabras if palabra in texto) for tipo, palabras in REGLAS}
    mejor = max(puntos, key=puntos.get)
    urgencia = "ALTA" if any(u in texto for u in URGENTES) else "normal"
    if puntos[mejor] == 0:
        return "REVISION_HUMANA", urgencia, "sin coincidencias"
    empatados = [t for t, p in puntos.items() if p == puntos[mejor]]
    if len(empatados) > 1:
        return "REVISION_HUMANA", urgencia, "empate: " + "/".join(empatados)
    return mejor, urgencia, f"{puntos[mejor]} coincidencias"


def main():
    with open(os.path.join(BASE, "datos_ejemplo", "correos.txt"), encoding="utf-8") as f:
        bloques = [b.strip() for b in f.read().split("---") if b.strip()]
    filas = []
    for bloque in bloques:
        asunto = re.search(r"Asunto:\s*(.+)", bloque).group(1)
        cuerpo = bloque.split("\n", 1)[1] if "\n" in bloque else ""
        tipo, urgencia, nota = clasificar(asunto, cuerpo)
        filas.append({"asunto": asunto, "tipo": tipo, "urgencia": urgencia, "nota": nota})
        print(f"{tipo:18} urgencia {urgencia:6} {asunto}  ({nota})")
    os.makedirs(os.path.join(BASE, "salida"), exist_ok=True)
    destino = os.path.join(BASE, "salida", "clasificacion.csv")
    with open(destino, "w", newline="", encoding="utf-8") as f:
        esc = csv.DictWriter(f, fieldnames=list(filas[0]))
        esc.writeheader()
        esc.writerows(filas)
    revision = sum(1 for f in filas if f["tipo"] == "REVISION_HUMANA")
    print(f"Total: {len(filas)} correos, {revision} a revisión humana. Informe: {destino}")


if __name__ == "__main__":
    main()
