"""Control de vencimientos de pagos (datos ficticios).

Base del proyecto: lee los datos de ejemplo y muestra un resumen.
TODO Ali: implementa la lógica completa siguiendo el README.
Lo dudoso siempre va a revisión manual, nunca se fuerza.
"""
import os

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def main():
    ruta = os.path.join(BASE, "datos_ejemplo", "pagos.csv")
    with open(ruta, encoding="utf-8") as f:
        lineas = [linea.strip() for linea in f if linea.strip()]
    print("Control de vencimientos de pagos")
    print(f"Registros de ejemplo: {len(lineas)}")
    for linea in lineas:
        print("-", linea)
    print("TODO: lógica del proyecto y casos dudosos a revisión manual.")


if __name__ == "__main__":
    main()
