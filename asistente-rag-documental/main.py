"""Asistente RAG documental offline: responde preguntas buscando los
fragmentos más relevantes de documentos TXT con similitud TF-IDF propia,
citando documento y fragmento. Si no hay evidencia suficiente, lo dice:
nunca inventa una respuesta. Sin claves ni servicios externos."""

import math
import os
import re
import sys
import unicodedata
from collections import Counter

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
    "es",
    "se",
    "del",
    "al",
    "con",
    "por",
    "para",
    "su",
    "si",
    "no",
}
UMBRAL = 0.08


def tokens(texto):
    texto = unicodedata.normalize("NFKD", texto.lower())
    texto = "".join(c for c in texto if not unicodedata.combining(c))
    return [raiz(t) for t in re.findall(r"[a-z0-9]+", texto) if t not in VACIAS and len(t) > 2]


def raiz(palabra):
    """Raíz simple en español: devolver/devoluciones -> devol."""
    for sufijo in (
        "aciones",
        "acion",
        "uciones",
        "ucion",
        "iendo",
        "ando",
        "verse",
        "ver",
        "ados",
        "adas",
        "ado",
        "ada",
    ):
        if palabra.endswith(sufijo) and len(palabra) - len(sufijo) >= 4:
            return palabra[: -len(sufijo)]
    return palabra


def cargar_fragmentos(carpeta):
    fragmentos = []
    for nombre in sorted(os.listdir(carpeta)):
        if not nombre.endswith(".txt"):
            continue
        with open(os.path.join(carpeta, nombre), encoding="utf-8") as f:
            for linea in f:
                linea = linea.strip()
                if linea:
                    fragmentos.append({"documento": nombre, "texto": linea})
    return fragmentos


def indice_tfidf(fragmentos):
    n = len(fragmentos)
    df = Counter()
    for frag in fragmentos:
        df.update(set(tokens(frag["texto"])))
    idf = {t: math.log((n + 1) / (c + 1)) + 1 for t, c in df.items()}
    vectores = []
    for frag in fragmentos:
        tf = Counter(tokens(frag["texto"]))
        vec = {t: c * idf.get(t, 1.0) for t, c in tf.items()}
        norma = math.sqrt(sum(v * v for v in vec.values())) or 1.0
        vectores.append({t: v / norma for t, v in vec.items()})
    return idf, vectores


def buscar(pregunta, fragmentos, idf, vectores, top=2):
    tf = Counter(tokens(pregunta))
    consulta = {t: c * idf.get(t, 1.0) for t, c in tf.items()}
    norma = math.sqrt(sum(v * v for v in consulta.values())) or 1.0
    consulta = {t: v / norma for t, v in consulta.items()}
    puntuados = []
    for frag, vec in zip(fragmentos, vectores):
        similitud = sum(consulta.get(t, 0) * v for t, v in vec.items())
        puntuados.append((similitud, frag))
    puntuados.sort(key=lambda x: -x[0])
    return [(s, f) for s, f in puntuados[:top] if s >= UMBRAL]


def responder(pregunta, fragmentos, idf, vectores):
    resultados = buscar(pregunta, fragmentos, idf, vectores)
    if not resultados:
        return (
            "No hay evidencia en los documentos para responder a eso; se deriva a una persona.",
            [],
        )
    citas = [f'[{f["documento"]}] "{f["texto"]}"' for _, f in resultados]
    return resultados[0][1]["texto"], citas


def main():
    fragmentos = cargar_fragmentos(os.path.join(BASE, "documentos"))
    idf, vectores = indice_tfidf(fragmentos)
    preguntas = (
        [" ".join(sys.argv[1:])]
        if len(sys.argv) > 1
        else [
            "¿Cuántos días tengo para devolver un producto?",
            "¿El envío es gratis a partir de qué importe?",
            "¿Cuántos años de garantía tienen los productos?",
            "¿Hacéis reparación de bicicletas?",
        ]
    )
    lineas = []
    sin_evidencia = 0
    for pregunta in preguntas:
        respuesta, citas = responder(pregunta, fragmentos, idf, vectores)
        if not citas:
            sin_evidencia += 1
        print(f"Pregunta: {pregunta}")
        print(f"Respuesta: {respuesta}")
        for cita in citas:
            print(f"  Fuente: {cita}")
        print()
        lineas += [f"Pregunta: {pregunta}", f"Respuesta: {respuesta}"]
        lineas += [f"  Fuente: {c}" for c in citas] + [""]
    os.makedirs(os.path.join(BASE, "salida"), exist_ok=True)
    destino = os.path.join(BASE, "salida", "respuestas.txt")
    with open(destino, "w", encoding="utf-8") as f:
        f.write("\n".join(lineas))
    print(
        f"Documentos: 4, fragmentos indexados: {len(fragmentos)}, "
        f"preguntas: {len(preguntas)}, sin evidencia (derivadas): {sin_evidencia}"
    )
    print(f"Informe: {destino}")


if __name__ == "__main__":
    main()
