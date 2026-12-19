from conftest import cargar

extractor = cargar("extractor", "extractor-datos-facturas/src/main.py")
extraer, importe = extractor.extraer, extractor.importe

BLOQUE_OK = """Factura A-2026-031
Proveedor: Alfa Suministros SL
Fecha: 2026-01-15
Base imponible: 1.000,00
IVA 21%: 210,00
Total: 1.210,00"""


def test_factura_valida_ok():
    f = extraer(BLOQUE_OK)
    assert f["estado"] == "OK"
    assert f["numero"] == "A-2026-031" and f["total"] == "1210.00"


def test_iva_que_no_cuadra_rechazada():
    bloque = BLOQUE_OK.replace("Total: 1.210,00", "Total: 1.200,00")
    f = extraer(bloque)
    assert f["estado"].startswith("REVISAR")
    assert "!=" in f["estado"]


def test_faltan_importes_a_revision():
    bloque = "Factura E-1\nProveedor: Épsilon Limpieza\nFecha: 2026-02-01\nTotal: 363,00"
    f = extraer(bloque)
    assert f["estado"] == "REVISAR: faltan importes"
    assert f["base"] == "" and f["iva"] == ""


def test_formato_espanol_miles_y_decimales():
    assert importe("Total: 1.234,56", r"Total:\s*([\d.,]+)") == 1234.56


def test_importe_ausente_es_none():
    assert importe("sin importes", r"Total:\s*([\d.,]+)") is None


def test_tolerancia_un_centimo():
    bloque = BLOQUE_OK.replace("Total: 1.210,00", "Total: 1.210,01")
    assert extraer(bloque)["estado"] == "OK"


def test_datos_ejemplo_cifras_reales():
    import pathlib

    ruta = (
        pathlib.Path(__file__).parent.parent / "extractor-datos-facturas/datos_ejemplo/facturas.txt"
    )
    bloques = [b.strip() for b in ruta.read_text(encoding="utf-8").split("===") if b.strip()]
    filas = [extraer(b) for b in bloques]
    assert len(filas) == 5
    assert sum(1 for f in filas if f["estado"] == "OK") == 3
