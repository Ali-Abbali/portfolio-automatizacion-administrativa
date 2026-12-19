# Organizador de facturas de proveedores

Renombra y archiva facturas de proveedores siguiendo reglas editables en un CSV. Primero simula, después mueve. Nunca sobrescribe.

## El problema
Las facturas llegan con nombres caóticos y archivarlas a mano consume horas.

## Qué hace
- Lee `reglas.csv`: proveedor -> carpeta destino.
- Modo simulación por defecto: imprime qué haría sin mover nada.
- Con `--mover` mueve de verdad y escribe `registro.log`.
- Si el destino ya existe, lo marca y no sobrescribe.

## Cómo probarlo (Windows)
Doble clic en `ejecutar.bat` (simulación).

## Datos de ejemplo
100% ficticios.

## Qué aprendí
- [Completar al construirlo]

## Mejoras previstas
- Leer proveedor e importe del PDF con OCR.

---
Proyecto personal desarrollado con apoyo de IA.
Autor: Ali Abbali Cheqrouni — Administración, contabilidad y automatización de procesos.
