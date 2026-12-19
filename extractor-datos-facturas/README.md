# Extractor de datos de facturas

Extracción de número, proveedor, fecha, base, IVA y total del texto de facturas, con validación aritmética.

[← Volver al índice](../README.md)

![Salida de ejemplo](../assets/extractor-datos-facturas.png)

## Problema

Teclear los datos de cada factura recibida para registrarla es lento, y un importe mal copiado contamina la contabilidad y la liquidación de IVA.

## Qué hace

- Extrae los campos clave del texto de la factura mediante patrones.
- Valida que base+IVA=total antes de dar la factura por buena.
- Señala con el motivo las facturas que no cuadran o a las que les faltan importes.

**Revisión humana:** Las facturas marcadas `REVISAR` no se registran: quedan para comprobación manual con el documento original.

## Salida de ejemplo

Con los datos de ejemplo incluidos en la carpeta:

```text
OK       A-2026-031  Alfa Suministros SL   total 1210.00
OK       B-118       Beta Servicios SA     total  605.00
OK       G-2026-77   Gamma Energía SL      total  342.67
REVISAR  D-45        Delta Papelería       80.00+8.00 != 95.00
REVISAR  E-2026-9    Épsilon Limpieza      faltan importes
Total: 5 facturas, 3 válidas, 2 a revisión
```

## Cómo ejecutarlo

En Windows, doble clic en `ejecutar.bat`, o desde una terminal en esta carpeta:

```bash
python src/main.py
```

Requiere Python 3.11+. Sin claves ni servicios externos.

## Cómo funciona

1. Leer el texto de las facturas de ejemplo.
2. Extraer campos con patrones.
3. Validar base+IVA=total.
4. Escribir `salida/facturas_extraidas.csv` con estado por factura.

## Estructura

`src/main.py · datos_ejemplo/facturas.txt · salida/facturas_extraidas.csv` · `ejecutar.bat`

## Roadmap

- [ ] OCR para facturas en PDF e imagen
- [ ] Extracción con modelo de IA y validación posterior
- [ ] Volcado directo a hoja de registro

---

Datos 100% ficticios. Proyecto personal desarrollado con apoyo de IA.
