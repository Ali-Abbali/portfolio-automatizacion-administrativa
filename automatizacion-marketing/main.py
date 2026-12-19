"""Automatización de marketing: puntúa contactos por señales de
interés y genera el borrador de seguimiento según su nivel."""

import csv
import os

BASE = os.path.dirname(os.path.abspath(__file__))
PESOS = {
    "descarga_guia": 20,
    "apertura_correo": 5,
    "visita_precios": 30,
    "respuesta": 40,
    "webinar": 25,
}


def nivel(puntos):
    if puntos >= 60:
        return "CALIENTE"
    if puntos >= 30:
        return "TIBIO"
    return "FRÍO"


def borrador(c, nivel_contacto):
    if nivel_contacto == "CALIENTE":
        return (
            f"Hola {c['nombre']}: he visto tu interés en automatizar procesos. "
            f"¿Te encaja una llamada breve esta semana para ver tu caso?"
        )
    if nivel_contacto == "TIBIO":
        return (
            f"Hola {c['nombre']}: te dejo un ejemplo práctico de automatización "
            f"administrativa por si te resulta útil. Sin compromiso."
        )
    return f"Hola {c['nombre']}: seguimos compartiendo ideas de automatización cada mes."


def main():
    with open(os.path.join(BASE, "contactos.csv"), encoding="utf-8") as f:
        contactos = list(csv.DictReader(f))
    filas = []
    for c in contactos:
        puntos = sum(PESOS[s] for s in c["senales"].split(";") if s in PESOS)
        nivel_contacto = nivel(puntos)
        filas.append(
            {
                "nombre": c["nombre"],
                "empresa": c["empresa"],
                "puntos": puntos,
                "nivel": nivel_contacto,
                "borrador": borrador(c, nivel_contacto),
                "estado": "PENDIENTE_REVISION",
            }
        )
    filas.sort(key=lambda f: -f["puntos"])
    for fila in filas:
        print(f"{fila['nivel']:9} {fila['puntos']:3} pts  {fila['nombre']:16} {fila['empresa']}")
    os.makedirs(os.path.join(BASE, "salida"), exist_ok=True)
    destino = os.path.join(BASE, "salida", "seguimiento_contactos.csv")
    with open(destino, "w", newline="", encoding="utf-8") as f:
        esc = csv.DictWriter(f, fieldnames=list(filas[0]))
        esc.writeheader()
        esc.writerows(filas)
    calientes = sum(1 for f in filas if f["nivel"] == "CALIENTE")
    print(
        f"Total: {len(filas)} contactos, {calientes} calientes. "
        f"Borradores en {destino} (pendientes de revisión)"
    )


if __name__ == "__main__":
    main()
