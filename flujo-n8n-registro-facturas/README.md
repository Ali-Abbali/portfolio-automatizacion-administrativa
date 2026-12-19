# Flujo n8n de registro de facturas

Flujo importable en n8n (`workflow.json`): webhook que recibe el texto de una factura, extracción de campos, validación base+IVA=total y bifurcación —las válidas se registran en una hoja y las dudosas generan aviso de revisión—. `validar_facturas.py` es la misma lógica en Python para probarla sin n8n sobre 5 facturas de ejemplo (2 mal a propósito).

## Cómo ejecutarlo

En Windows: doble clic en `ejecutar.bat`, o desde una terminal:

```
python validar_facturas.py
# En n8n: Workflows > Import from File > workflow.json
```

## Salida

Consola con OK/REVISAR por factura y resumen.

---
Datos 100% ficticios. Proyecto personal desarrollado con apoyo de IA.
