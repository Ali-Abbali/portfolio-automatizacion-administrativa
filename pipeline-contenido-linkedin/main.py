"""Pipeline de contenido LinkedIn: calendario de 4 semanas (martes y
jueves) con borradores en PENDIENTE_APROBACION. Nada se publica solo."""

import csv
import os
from datetime import date, timedelta

BASE = os.path.dirname(os.path.abspath(__file__))
TEMAS = [
    (
        "Automatización",
        "Cómo automatizar el archivo de facturas de proveedores sin perder el control",
    ),
    ("IA aplicada", "IA en la administración: qué delegar y qué revisar siempre a mano"),
    ("Contabilidad", "Conciliación bancaria: los 3 errores que más tiempo roban cada mes"),
    ("Automatización", "n8n para procesos administrativos: un flujo real paso a paso"),
    ("Marketing", "Contenido B2B sin humo: datos verificados antes que titulares"),
    ("IA aplicada", "Agentes de IA en pymes: empezar por las preguntas frecuentes"),
    ("Contabilidad", "IVA trimestral sin prisas: documentación lista durante el trimestre"),
    ("Automatización", "Excel + Python: documentos Word generados desde una tabla"),
]
PLANTILLA = (
    "{gancho}\n\nEn la práctica: primero se entiende el proceso, después se "
    "automatiza lo repetitivo y lo dudoso queda siempre para revisión humana.\n\n"
    "¿Cómo lo gestionáis en vuestra empresa?\n\n#Automatización #IA #Administración"
)


def main():
    inicio = date(2026, 1, 19)  # lunes
    filas = []
    for semana in range(4):
        for desplazamiento in (1, 3):  # martes y jueves
            tema, gancho = TEMAS[len(filas)]
            fecha = inicio + timedelta(days=semana * 7 + desplazamiento)
            filas.append(
                {
                    "fecha": fecha.isoformat(),
                    "tema": tema,
                    "borrador": PLANTILLA.format(gancho=gancho),
                    "estado": "PENDIENTE_APROBACION",
                }
            )
    os.makedirs(os.path.join(BASE, "salida"), exist_ok=True)
    destino = os.path.join(BASE, "salida", "calendario_contenido.csv")
    with open(destino, "w", newline="", encoding="utf-8") as f:
        esc = csv.DictWriter(f, fieldnames=list(filas[0]))
        esc.writeheader()
        esc.writerows(filas)
    for fila in filas:
        print(f"{fila['fecha']}  [{fila['tema']:15}] {fila['borrador'].splitlines()[0]}")
    print(
        f"Total: {len(filas)} borradores en cola, todos PENDIENTE_APROBACION. Calendario: {destino}"
    )


if __name__ == "__main__":
    main()
