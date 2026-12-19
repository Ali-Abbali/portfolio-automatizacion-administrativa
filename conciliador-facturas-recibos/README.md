# Conciliador de facturas y recibos

Cruza facturas con recibos bancarios y marca cada factura como conciliada, sin recibo o dudosa. Lo dudoso no se fuerza: va a revisión manual.

## El problema
Cruzar facturas y recibos a mano es lento y se cuelan errores, sobre todo con importes repetidos.

## Qué hace
- Lee `datos_ejemplo/facturas.csv` y `datos_ejemplo/recibos.csv`.
- Cruza por importe exacto y fecha del recibo dentro de 10 días de la factura.
- Si un recibo puede cruzar con dos facturas, marca dudoso.
- Genera `salida/resultado.csv` y un resumen por consola.

## Cómo probarlo (Windows)
Doble clic en `ejecutar.bat`.

## Datos de ejemplo
100% ficticios, con casos feos a propósito: sin recibo, importes repetidos y un abono.

## Qué aprendí
- [Completar al construirlo: qué te costó y cómo lo resolviste]

## Mejoras previstas
- Leer facturas en PDF con OCR.

---
Proyecto personal desarrollado con apoyo de IA.
Autor: Ali Abbali Cheqrouni — Administración, contabilidad y automatización de procesos.
