# Conciliador de facturas y recibos

Cruza facturas emitidas con recibos bancarios por referencia y, en su defecto, por importe único. Casos ambiguos o con diferencia de importe quedan como `REVISAR` para control manual; facturas sin cobro como `SIN RECIBO`. Para facturación, tesorería y conciliación bancaria.

## Cómo ejecutarlo

En Windows: doble clic en `ejecutar.bat`, o desde una terminal:

```
python src/conciliar.py
```

## Salida

Consola con resumen (conciliadas / a revisar / sin recibo / recibos huérfanos) y `salida/resultado.csv` con el detalle.

---
Datos 100% ficticios. Proyecto personal desarrollado con apoyo de IA.
