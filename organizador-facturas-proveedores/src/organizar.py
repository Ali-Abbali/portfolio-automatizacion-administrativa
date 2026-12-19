"""Organiza facturas de proveedores según reglas por proveedor.
Por defecto SIMULA sin tocar nada; con --aplicar copia a la carpeta
destino y nunca sobrescribe (añade sufijo si el destino existe)."""

import csv
import os
import shutil
import sys

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def destino_libre(ruta):
    if not os.path.exists(ruta):
        return ruta
    raiz, ext = os.path.splitext(ruta)
    i = 2
    while os.path.exists(f"{raiz}_{i}{ext}"):
        i += 1
    return f"{raiz}_{i}{ext}"


def planificar(nombres, reglas, archivo):
    """Plan de archivo sin tocar disco: [(nombre, estado, destino)]."""
    filas = []
    for nombre in sorted(nombres):
        if nombre.startswith("."):
            continue
        regla = next((r for r in reglas if r["patron"].lower() in nombre.lower()), None)
        if regla:
            destino = os.path.join(archivo, regla["carpeta"], f"{regla['prefijo']}_{nombre}")
            estado = "ARCHIVAR"
        else:
            destino, estado = "", "REVISAR: proveedor no reconocido"
        filas.append((nombre, estado, destino))
    return filas


def aplicar_plan(filas, entrada):
    """Copia según el plan sin sobrescribir nunca. Devuelve rutas creadas."""
    creadas = []
    for nombre, estado, destino in filas:
        if estado == "ARCHIVAR" and destino:
            destino = destino_libre(destino)
            os.makedirs(os.path.dirname(destino), exist_ok=True)
            shutil.copy2(os.path.join(entrada, nombre), destino)
            creadas.append(destino)
    return creadas


def main():
    aplicar = "--aplicar" in sys.argv
    with open(os.path.join(BASE, "reglas.csv"), encoding="utf-8") as f:
        reglas = list(csv.DictReader(f))
    entrada = os.path.join(BASE, "entrada_ejemplo")
    archivo = os.path.join(BASE, "archivo_ejemplo")
    plan = planificar(os.listdir(entrada), reglas, archivo)
    if aplicar:
        aplicar_plan(plan, entrada)
    filas = [(n, e, os.path.relpath(d, BASE) if d else "-") for n, e, d in plan]
    print("APLICADO (copias creadas)" if aplicar else "SIMULACIÓN (no se ha tocado ningún archivo)")
    for nombre, estado, destino in filas:
        print(f"  {nombre:38} {estado:32} -> {destino}")
    print(
        f"Total: {len(filas)} archivos, {sum(1 for f in filas if f[1] == 'ARCHIVAR')} a archivar, "
        f"{sum(1 for f in filas if f[1] != 'ARCHIVAR')} a revisar"
    )
    if not aplicar:
        print("Para aplicar de verdad: python src/organizar.py --aplicar")


if __name__ == "__main__":
    main()
