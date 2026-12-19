# Organizador de facturas de proveedores

Archivo y renombrado de facturas recibidas por proveedor según reglas, con simulación previa y sin sobrescribir nunca.

[← Volver al índice](../README.md)

![Salida de ejemplo](../assets/organizador-facturas-proveedores.png)

## Problema

Las facturas de proveedores llegan con nombres arbitrarios (`scan_beta_001.pdf`) y archivarlas a mano por proveedor es lento y propenso a errores de carpeta y de nombre.

## Qué hace

- Clasifica cada archivo según `reglas.csv`: patrón en el nombre, carpeta destino y prefijo de renombrado.
- Por defecto trabaja en simulación: muestra el plan completo sin tocar ningún archivo.
- Con `--aplicar` copia (no mueve) a `archivo_ejemplo/<proveedor>/` con el nombre normalizado.
- Nunca sobrescribe: si el destino existe, lo señala en lugar de reemplazarlo.

**Revisión humana:** Los archivos cuyo proveedor no se reconoce quedan marcados para revisión manual; no se archivan por descarte.

## Salida de ejemplo

Con los datos de ejemplo incluidos en la carpeta:

```text
SIMULACIÓN (no se ha tocado ningún archivo)
Total: 4 archivos, 3 a archivar, 1 a revisar
  factura_alfa_enero.pdf  -> archivo_ejemplo/Alfa Suministros/FAC-ALFA_factura_alfa_enero.pdf
  scan_beta_001.pdf       -> archivo_ejemplo/Beta Servicios/FAC-BETA_scan_beta_001.pdf
  gamma_factura.pdf       -> archivo_ejemplo/Gamma Energía/FAC-GAMMA_gamma_factura.pdf
  documento_sin_proveedor.pdf  REVISAR: proveedor no reconocido
```

## Cómo ejecutarlo

En Windows, doble clic en `ejecutar.bat`, o desde una terminal en esta carpeta:

```bash
python src/organizar.py            # simulación
python src/organizar.py --aplicar  # copia a archivo_ejemplo/, nunca sobrescribe
```

Requiere Python 3.11+. Sin claves ni servicios externos.

## Cómo funciona

1. Leer reglas de proveedor desde `reglas.csv`.
2. Examinar los archivos de `entrada_ejemplo/`.
3. Generar el plan: archivar con nuevo nombre o revisar.
4. Solo con `--aplicar`, copiar a la carpeta del proveedor.

## Estructura

`src/organizar.py · reglas.csv · entrada_ejemplo/ · archivo_ejemplo/` · `ejecutar.bat`

## Roadmap

- [ ] Reconocimiento de proveedor por contenido (NIF) además de por nombre
- [ ] Registro de archivo en CSV con fecha y origen
- [ ] Detección de duplicados por hash

---

Datos 100% ficticios. Proyecto personal desarrollado con apoyo de IA.
