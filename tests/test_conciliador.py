from conftest import cargar

conciliar = cargar("conciliar", "conciliador-facturas-recibos/src/conciliar.py").conciliar


def fac(numero, importe, cliente="Cliente SL"):
    return {"numero": numero, "cliente": cliente, "importe": str(importe)}


def rec(id_, importe, referencia="", concepto="Cobro"):
    return {"id": id_, "importe": str(importe), "referencia": referencia, "concepto": concepto}


def test_conciliada_por_referencia():
    filas, huerfanos = conciliar([fac("F-1", 121.00)], [rec("R-1", 121.00, "F-1")])
    assert filas[0]["estado"] == "CONCILIADA" and filas[0]["recibo"] == "R-1"
    assert huerfanos == []


def test_revisar_importe_distinto_con_referencia():
    filas, _ = conciliar([fac("F-1", 121.00)], [rec("R-1", 120.00, "F-1")])
    assert filas[0]["estado"] == "REVISAR"
    assert "importe distinto" in filas[0]["nota"]


def test_sin_recibo():
    filas, huerfanos = conciliar([fac("F-1", 50.00)], [rec("R-1", 99.00)])
    assert filas[0]["estado"] == "SIN RECIBO"
    assert [r["id"] for r in huerfanos] == ["R-1"]


def test_recibo_huerfano_comision():
    filas, huerfanos = conciliar(
        [fac("F-1", 100.00)],
        [rec("R-1", 100.00, "F-1"), rec("R-2", -12.00, "", "Comisión bancaria")],
    )
    assert filas[0]["estado"] == "CONCILIADA"
    assert [r["id"] for r in huerfanos] == ["R-2"]


def test_conciliada_por_importe_unico():
    filas, _ = conciliar([fac("F-9", 75.50)], [rec("R-1", 75.50)])
    assert filas[0]["estado"] == "CONCILIADA"
    assert "importe único" in filas[0]["nota"]


def test_revisar_importe_ambiguo():
    filas, _ = conciliar([fac("F-9", 75.50)], [rec("R-1", 75.50), rec("R-2", 75.50)])
    assert filas[0]["estado"] == "REVISAR"
    assert "2 recibos" in filas[0]["nota"]


def test_un_recibo_no_concilia_dos_facturas():
    filas, _ = conciliar([fac("F-1", 100.00), fac("F-2", 100.00)], [rec("R-1", 100.00, "F-1")])
    assert [f["estado"] for f in filas] == ["CONCILIADA", "SIN RECIBO"]


def test_datos_ejemplo_cifras_reales():
    import csv
    import pathlib

    base = pathlib.Path(__file__).parent.parent / "conciliador-facturas-recibos/datos_ejemplo"
    leer = lambda n: list(csv.DictReader(open(base / n, encoding="utf-8")))  # noqa: E731
    filas, huerfanos = conciliar(leer("facturas.csv"), leer("recibos.csv"))
    estados = [f["estado"] for f in filas]
    assert len(filas) == 12
    assert estados.count("CONCILIADA") == 9
    assert estados.count("REVISAR") == 1
    assert estados.count("SIN RECIBO") == 2
    assert len(huerfanos) == 1
