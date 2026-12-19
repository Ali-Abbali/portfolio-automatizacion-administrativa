"""Sincronizador de contactos CRM: limpia y deduplica un CSV,
normaliza teléfonos y correos y genera un informe dry-run ANTES de
escribir nada. El cliente CRM es simulado y offline: con --aplicar
escribe el CSV limpio que se subiría al CRM real."""

import csv
import os
import re
import sys
import unicodedata

BASE = os.path.dirname(os.path.abspath(__file__))


def normalizar_correo(correo):
    correo = correo.strip().lower()
    return correo if re.fullmatch(r"[^@\s]+@[^@\s]+\.[^@\s]+", correo) else ""


def normalizar_telefono(telefono):
    digitos = re.sub(r"\D", "", telefono)
    if digitos.startswith("0034"):
        digitos = digitos[4:]
    elif digitos.startswith("34") and len(digitos) == 11:
        digitos = digitos[2:]
    return digitos if len(digitos) == 9 else ""


def clave_nombre(nombre):
    nombre = unicodedata.normalize("NFKD", nombre.lower())
    return "".join(c for c in nombre if not unicodedata.combining(c)).strip()


def limpiar(contactos):
    """Devuelve (limpios, duplicados, rechazados) sin tocar disco."""
    vistos, limpios, duplicados, rechazados = {}, [], [], []
    for contacto in contactos:
        correo = normalizar_correo(contacto["correo"])
        telefono = normalizar_telefono(contacto["telefono"])
        if not correo or not telefono:
            motivo = "correo no válido" if not correo else "teléfono no válido"
            rechazados.append({**contacto, "motivo": motivo})
            continue
        limpio = {
            "nombre": contacto["nombre"].strip(),
            "empresa": contacto["empresa"].strip(),
            "correo": correo,
            "telefono": telefono,
        }
        clave = correo or clave_nombre(limpio["nombre"])
        if clave in vistos or telefono in {c["telefono"] for c in limpios}:
            duplicados.append(limpio)
        else:
            vistos[clave] = limpio
            limpios.append(limpio)
    return limpios, duplicados, rechazados


class ClienteCRMSimulado:
    """Sustituto offline del CRM real: registra lo que se subiría."""

    def __init__(self):
        self.subidos = []

    def subir(self, contactos):
        self.subidos.extend(contactos)
        return len(contactos)


def main():
    aplicar = "--aplicar" in sys.argv
    ruta = os.path.join(BASE, "datos_ejemplo", "contactos.csv")
    with open(ruta, encoding="utf-8") as f:
        contactos = list(csv.DictReader(f))
    limpios, duplicados, rechazados = limpiar(contactos)
    print("DRY-RUN (no se escribe nada)" if not aplicar else "APLICADO")
    print(f"Contactos de entrada: {len(contactos)}")
    print(f"  Limpios para subir al CRM: {len(limpios)}")
    for c in limpios:
        print(f"    {c['nombre']:14} {c['correo']:30} {c['telefono']}")
    print(f"  Duplicados descartados: {len(duplicados)}")
    for c in duplicados:
        print(f"    {c['nombre']:14} {c['correo']:30} {c['telefono']}")
    print(f"  Rechazados a revisión: {len(rechazados)}")
    for c in rechazados:
        print(f"    {c['nombre']:14} {c['motivo']}")
    os.makedirs(os.path.join(BASE, "salida"), exist_ok=True)
    destino = os.path.join(BASE, "salida", "contactos_limpios.csv")
    if aplicar:
        cliente = ClienteCRMSimulado()
        subidos = cliente.subir(limpios)
        with open(destino, "w", newline="", encoding="utf-8") as f:
            esc = csv.DictWriter(f, fieldnames=list(limpios[0]))
            esc.writeheader()
            esc.writerows(limpios)
        print(f"Subidos al CRM simulado: {subidos}. CSV: {destino}")
    else:
        print("Para escribir el CSV limpio: python main.py --aplicar")


if __name__ == "__main__":
    main()
