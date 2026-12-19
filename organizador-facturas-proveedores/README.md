# Organizador de facturas de proveedores

Clasifica facturas recibidas por proveedor según `reglas.csv` (patrón en el nombre, carpeta destino, prefijo de renombrado). Lo no reconocido queda para revisión manual. Cuentas a pagar (P2P) y gestión documental.

## Cómo ejecutarlo

En Windows: doble clic en `ejecutar.bat`, o desde una terminal:

```
python src/organizar.py            (simulación)
python src/organizar.py --aplicar  (copia a archivo_ejemplo/, nunca sobrescribe)
```

## Salida

Consola con el plan archivo a archivo; con `--aplicar`, copias renombradas en `archivo_ejemplo/<proveedor>/`.

---
Datos 100% ficticios. Proyecto personal desarrollado con apoyo de IA.
