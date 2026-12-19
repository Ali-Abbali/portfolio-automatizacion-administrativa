"""Asistente FAQ interno: responde desde una base de conocimiento en
Markdown citando la sección fuente; si no sabe, deriva a una persona."""

import os
import re
import sys
import unicodedata

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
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
}


def normalizar(texto):
    return "".join(
        c for c in unicodedata.normalize("NFD", texto.lower()) if unicodedata.category(c) != "Mn"
    )


def cargar_secciones():
    with open(os.path.join(BASE, "datos_ejemplo", "conocimiento.md"), encoding="utf-8") as f:
        contenido = f.read()
    secciones = []
    for bloque in re.split(r"^## ", contenido, flags=re.MULTILINE)[1:]:
        titulo, _, cuerpo = bloque.partition("\n")
        secciones.append((titulo.strip(), cuerpo.strip()))
    return secciones


def responder(pregunta, secciones):
    palabras = {p for p in re.findall(r"[a-z0-9]+", normalizar(pregunta)) if p not in VACIAS}
    mejor, puntos_mejor = None, 0
    for titulo, cuerpo in secciones:
        texto = normalizar(titulo + " " + cuerpo)
        puntos = sum(1 for p in palabras if p in texto)
        puntos += sum(1 for p in palabras if p in normalizar(titulo))  # el título pesa doble
        if puntos > puntos_mejor:
            mejor, puntos_mejor = (titulo, cuerpo), puntos
    if mejor is None or puntos_mejor < 2:
        return (
            "No tengo esa información en la base de conocimiento. "
            "Derivo la consulta a una persona del equipo."
        )
    titulo, cuerpo = mejor
    return f"{cuerpo}\n[Fuente: sección «{titulo}» de conocimiento.md]"


def main():
    secciones = cargar_secciones()
    preguntas = (
        [" ".join(sys.argv[1:])]
        if len(sys.argv) > 1
        else [
            "¿Cómo pido las vacaciones?",
            "¿Cuándo se pagan las nóminas?",
            "¿Cuál es la contraseña del wifi de invitados?",
            "¿Qué hago si una factura no cuadra?",
        ]
    )
    for pregunta in preguntas:
        print(f"P: {pregunta}")
        print(f"R: {responder(pregunta, secciones)}\n")


if __name__ == "__main__":
    main()
