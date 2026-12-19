"""Evaluación de prompts de IA: casos versionados con respuesta esperada,
comprobación de JSON válido y de citas, y comparación v1 vs v2 con
informe. Las respuestas son de ejemplo (offline); en producción se
sustituyen por las salidas reales del modelo con cada versión del prompt."""

import csv
import json
import os

BASE = os.path.dirname(os.path.abspath(__file__))


def cargar(nombre):
    with open(os.path.join(BASE, "casos", nombre), encoding="utf-8") as f:
        return json.load(f)


def evaluar_caso(caso, respuesta_cruda):
    """Tres comprobaciones: JSON válido, cita correcta, contenido esperado."""
    try:
        datos = json.loads(respuesta_cruda)
        json_valido = isinstance(datos, dict) and "respuesta" in datos
        texto = datos.get("respuesta", "") if json_valido else ""
        cita = datos.get("fuente") if json_valido else None
    except json.JSONDecodeError:
        json_valido, texto, cita = False, respuesta_cruda, None
    cita_ok = cita == caso["fuente"]
    contenido_ok = all(
        fragmento.lower() in texto.lower() for fragmento in caso["respuesta_esperada_contiene"]
    )
    return {
        "json_valido": json_valido,
        "cita_ok": cita_ok,
        "contenido_ok": contenido_ok,
        "aprobado": json_valido and cita_ok and contenido_ok,
    }


def evaluar_version(casos, respuestas):
    por_id = {r["id"]: r["respuesta"] for r in respuestas}
    return {caso["id"]: evaluar_caso(caso, por_id.get(caso["id"], "")) for caso in casos}


def main():
    casos = cargar("casos.json")
    versiones = {
        "v1": evaluar_version(casos, cargar("respuestas_v1.json")),
        "v2": evaluar_version(casos, cargar("respuestas_v2.json")),
    }
    filas = []
    for caso in casos:
        fila = {"caso": caso["id"]}
        for version, resultados in versiones.items():
            r = resultados[caso["id"]]
            fila[version] = "OK" if r["aprobado"] else "FALLO"
            fila[f"{version}_detalle"] = (
                f"json={'sí' if r['json_valido'] else 'no'}, "
                f"cita={'sí' if r['cita_ok'] else 'no'}, "
                f"contenido={'sí' if r['contenido_ok'] else 'no'}"
            )
        filas.append(fila)
        print(
            f"{caso['id']:18} v1: {fila['v1']:5} ({fila['v1_detalle']})  "
            f"v2: {fila['v2']:5} ({fila['v2_detalle']})"
        )
    for version, resultados in versiones.items():
        aprobados = sum(1 for r in resultados.values() if r["aprobado"])
        print(f"Prompt {version}: {aprobados}/{len(casos)} casos aprobados")
    os.makedirs(os.path.join(BASE, "salida"), exist_ok=True)
    destino = os.path.join(BASE, "salida", "informe_evaluacion.csv")
    with open(destino, "w", newline="", encoding="utf-8") as f:
        esc = csv.DictWriter(f, fieldnames=list(filas[0]))
        esc.writeheader()
        esc.writerows(filas)
    print(f"Informe: {destino}")


if __name__ == "__main__":
    main()
