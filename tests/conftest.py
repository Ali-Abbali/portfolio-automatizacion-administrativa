import importlib.util
import pathlib
import sys

RAIZ = pathlib.Path(__file__).resolve().parent.parent


def cargar(nombre, ruta_relativa):
    """Importa un script de proyecto por ruta, sin paquetes."""
    ruta = RAIZ / ruta_relativa
    spec = importlib.util.spec_from_file_location(nombre, ruta)
    modulo = importlib.util.module_from_spec(spec)
    sys.modules[nombre] = modulo
    spec.loader.exec_module(modulo)
    return modulo
