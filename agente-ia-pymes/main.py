"""Agente de atención para pymes: responde solo desde la base de
conocimiento verificada citando fuente; si no sabe, deriva y registra."""

import csv
import os
import re
import sys
import unicodedata

BASE = os.path.dirname(os.path.abspath(__file__))
VACIAS = {
    "de",
    "la",
    "el",
    "en",
    "y",
    "a",
    "los",
    "las",
    "un",
    "una",
    "que",
    "como",
    "cuando",
    "donde",
    "para",
    "por",
    "con",
    "se",
    "es",
    "al",
    "del",
    "me",
    "mi",
    "puedo",
    "quiero",
    "hola",
}


def normalizar(texto):
    return "".join(
        c for c in unicodedata.normalize("NFD", texto.lower()) if unicodedata.category(c) != "Mn"
    )


def responder(consulta, base):
    palabras = {p for p in re.findall(r"[a-z0-9]+", normalizar(consulta)) if p not in VACIAS}
    mejor, puntos_mejor = None, 0
    for entrada in base:
        texto = normalizar(entrada["tema"] + " " + entrada["palabras_clave"])
        puntos = sum(1 for p in palabras if p in texto)
        if puntos > puntos_mejor:
            mejor, puntos_mejor = entrada, puntos
    if mejor is None or puntos_mejor < 2:
        return None
    return f"{mejor['respuesta']} [Fuente: {mejor['tema']}]"


def main():
    with open(os.path.join(BASE, "conocimiento.csv"), encoding="utf-8") as f:
        base = list(csv.DictReader(f))
    consultas = (
        [" ".join(sys.argv[1:])]
        if len(sys.argv) > 1
        else [
            "¿Cuál es el horario de la tienda?",
            "¿Hacéis envíos a domicilio y cuánto cuestan?",
            "¿Puedo devolver un producto comprado ayer?",
            "¿Tenéis servicio de reparación de bicicletas?",
        ]
    )
    derivadas = []
    for consulta in consultas:
        respuesta = responder(consulta, base)
        print(f"Cliente: {consulta}")
        if respuesta:
            print(f"Agente:  {respuesta}\n")
        else:
            derivadas.append(consulta)
            print(
                "Agente:  No tengo esa información verificada; "
                "le paso con una persona del equipo.\n"
            )
    os.makedirs(os.path.join(BASE, "salida"), exist_ok=True)
    destino = os.path.join(BASE, "salida", "consultas_derivadas.txt")
    with open(destino, "w", encoding="utf-8") as f:
        f.write("\n".join(derivadas) + ("\n" if derivadas else ""))
    print(
        f"Consultas: {len(consultas)}, derivadas a una persona: "
        f"{len(derivadas)} (registradas en {destino})"
    )


if __name__ == "__main__":
    main()
