# Flujo n8n de registro de facturas

Flujo de n8n importable que registra facturas válidas y deriva las dudosas a revisión, con la misma lógica en Python para probarla sin n8n.

[← Volver al índice](../README.md)

![Salida de ejemplo](../assets/flujo-n8n-registro-facturas.png)

## Problema

Registrar facturas recibidas una a una en una hoja o en el ERP es repetitivo, pero automatizarlo sin validación introduce errores de importe en la contabilidad.

## Qué hace

- `workflow.json` importable en n8n: webhook que recibe el texto de la factura, extracción de campos, validación base+IVA=total y bifurcación.
- Las facturas válidas se registran en una hoja; las dudosas generan aviso de revisión.
- `validar_facturas.py` reproduce la misma lógica en Python sobre 5 facturas de ejemplo, 2 incorrectas a propósito.

**Revisión humana:** Toda factura que no cuadra o llega incompleta se deriva a revisión manual; el flujo no la registra.

## Salida de ejemplo

Con los datos de ejemplo incluidos en la carpeta:

```text
OK       factura_01.txt  FAC-101  Alfa Suministros SL  total 1210.00 EUR
OK       factura_02.txt  FAC-102  Beta Servicios SA  total 605.00 EUR
REVISAR  factura_03.txt  FAC-103  Gamma Energía SL: base+IVA=242.00 no cuadra con total=252.00
OK       factura_04.txt  FAC-104  Delta Papelería  total 88.00 EUR
REVISAR  factura_05.txt  FAC-105  Épsilon Limpieza: importes incompletos
Resumen: 3 válidas para registrar, 2 a revisión manual
```

## Cómo ejecutarlo

En Windows, doble clic en `ejecutar.bat`, o desde una terminal en esta carpeta:

```bash
python validar_facturas.py
# En n8n: Workflows > Import from File > workflow.json
```

Requiere Python 3.11+. Sin claves ni servicios externos.

## Cómo funciona

1. Webhook recibe el texto de la factura.
2. Extracción de número, proveedor, base, IVA y total.
3. Validación base+IVA=total.
4. Válida: registro en hoja. Dudosa: aviso de revisión.

## Estructura

`workflow.json · validar_facturas.py · ejemplos/ (5 facturas)` · `ejecutar.bat`

## Roadmap

- [ ] Extracción con modelo de IA para formatos variados
- [ ] Registro directo en ERP vía API
- [ ] Aviso de revisión por correo con la factura adjunta

---

Datos 100% ficticios. Proyecto personal desarrollado con apoyo de IA.
