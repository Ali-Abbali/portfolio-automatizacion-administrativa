"""Seguimiento de candidaturas: detecta las abiertas con 7+ días sin
contacto y genera el correo de seguimiento listo para copiar."""

import csv
import os
from datetime import date

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
HOY = date(2026, 1, 20)
ABIERTOS = {"enviada", "en proceso", "entrevista"}


def main():
    with open(os.path.join(BASE, "datos_ejemplo", "candidaturas.csv"), encoding="utf-8") as f:
        candidaturas = list(csv.DictReader(f))
    lineas, tocan = [], 0
    for c in candidaturas:
        dias = (HOY - date.fromisoformat(c["ultimo_contacto"])).days
        if c["estado"] in ABIERTOS and dias >= 7:
            tocan += 1
            accion = "SEGUIMIENTO"
            texto = (
                f"Asunto: Seguimiento candidatura {c['puesto']} - {c['empresa']}\n"
                f"Buenos días: les escribo para conocer el estado de mi candidatura "
                f"al puesto de {c['puesto']}, enviada el {c['fecha_envio']}. "
                f"Quedo a su disposición. Un saludo."
            )
        elif c["estado"] in ABIERTOS:
            accion, texto = "ESPERAR", ""
        else:
            accion, texto = "CERRADA", ""
        print(
            f"{accion:12} {c['empresa']:24} {c['puesto']:38} "
            f"estado {c['estado']:12} hace {dias} días"
        )
        lineas.append(f"[{accion}] {c['empresa']} - {c['puesto']} ({dias} días sin contacto)")
        if texto:
            lineas.append(texto)
        lineas.append("")
    os.makedirs(os.path.join(BASE, "salida"), exist_ok=True)
    destino = os.path.join(BASE, "salida", "seguimientos.txt")
    with open(destino, "w", encoding="utf-8") as f:
        f.write("\n".join(lineas))
    print(
        f"Total: {len(candidaturas)} candidaturas, {tocan} seguimientos "
        f"pendientes. Informe: {destino}"
    )


if __name__ == "__main__":
    main()
