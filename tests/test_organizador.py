import os

from conftest import cargar

org = cargar("organizar", "organizador-facturas-proveedores/src/organizar.py")

REGLAS = [
    {"patron": "alfa", "carpeta": "Alfa Suministros", "prefijo": "FAC-ALFA"},
    {"patron": "beta", "carpeta": "Beta Servicios", "prefijo": "FAC-BETA"},
]


def test_planifica_por_proveedor():
    plan = org.planificar(["factura_alfa_enero.pdf"], REGLAS, "/archivo")
    nombre, estado, destino = plan[0]
    assert estado == "ARCHIVAR"
    assert destino.endswith(os.path.join("Alfa Suministros", "FAC-ALFA_factura_alfa_enero.pdf"))


def test_proveedor_no_reconocido_a_revision():
    plan = org.planificar(["documento_sin_proveedor.pdf"], REGLAS, "/archivo")
    assert plan[0][1].startswith("REVISAR") and plan[0][2] == ""


def test_patron_insensible_a_mayusculas():
    plan = org.planificar(["SCAN_BETA_001.PDF"], REGLAS, "/archivo")
    assert plan[0][1] == "ARCHIVAR"


def test_ignora_ocultos():
    assert org.planificar([".DS_Store"], REGLAS, "/archivo") == []


def test_destino_libre_no_sobrescribe(tmp_path):
    existente = tmp_path / "FAC-ALFA_factura.pdf"
    existente.write_text("original")
    libre = org.destino_libre(str(existente))
    assert libre.endswith("FAC-ALFA_factura_2.pdf")
    assert existente.read_text() == "original"


def test_aplicar_no_sobrescribe_existente(tmp_path):
    entrada = tmp_path / "entrada"
    archivo = tmp_path / "archivo"
    entrada.mkdir()
    (entrada / "factura_alfa_enero.pdf").write_text("nueva")
    destino_previo = archivo / "Alfa Suministros" / "FAC-ALFA_factura_alfa_enero.pdf"
    destino_previo.parent.mkdir(parents=True)
    destino_previo.write_text("ya archivada")
    plan = org.planificar(["factura_alfa_enero.pdf"], REGLAS, str(archivo))
    creadas = org.aplicar_plan(plan, str(entrada))
    assert destino_previo.read_text() == "ya archivada"
    assert len(creadas) == 1 and creadas[0].endswith("_2.pdf")


def test_aplicar_ignora_los_de_revision(tmp_path):
    entrada = tmp_path / "entrada"
    entrada.mkdir()
    (entrada / "documento_sin_proveedor.pdf").write_text("x")
    plan = org.planificar(["documento_sin_proveedor.pdf"], REGLAS, str(tmp_path / "archivo"))
    assert org.aplicar_plan(plan, str(entrada)) == []
