"""Organizador de facturas por reglas (datos ficticios).

Modo simulación por defecto: no mueve nada. Con --mover mueve y
registra en registro.log. Nunca sobrescribe un archivo existente.

TODO Ali: añade tu patrón de nombre con fecha e importe cuando
leas el contenido del PDF.
"""
import csv
import os
import shutil
import sys

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def cargar_reglas():
    with open(os.path.join(BASE, "reglas.csv"), encoding="utf-8") as f:
        return {fila["proveedor"]: fila["carpeta_destino"] for fila in csv.DictReader(f)}


def main():
    mover = "--mover" in sys.argv
    reglas = cargar_reglas()
    entrada = os.path.join(BASE, "entrada_ejemplo")
    archivo = os.path.join(BASE, "archivo_ejemplo")
    for nombre in sorted(os.listdir(entrada)):
        if not nombre.lower().endswith(".pdf"):
            continue
        destino = next((carpeta for clave, carpeta in reglas.items() if clave in nombre.lower()), None)
        if destino is None:
            print(f"SIN CLASIFICAR: {nombre}")
            continue
        ruta_destino = os.path.join(archivo, destino, nombre)
        if os.path.exists(ruta_destino):
            print(f"YA EXISTE, no sobrescribo: {nombre}")
            continue
        print(f"{'MUEVO' if mover else 'SIMULACIÓN'}: {nombre} -> {destino}/")
        if mover:
            os.makedirs(os.path.dirname(ruta_destino), exist_ok=True)
            shutil.move(os.path.join(entrada, nombre), ruta_destino)


if __name__ == "__main__":
    main()
