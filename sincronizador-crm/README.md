# Sincronizador de contactos CRM

Limpia y deduplica contactos CSV normalizando teléfonos y correos, con informe dry-run antes de escribir.

[← Volver al índice](../README.md)

![Salida de ejemplo](../assets/sincronizador-crm.png)

## Problema

Los contactos llegan de formularios, ferias y hojas sueltas con duplicados, correos en mayúsculas y teléfonos en cinco formatos; subirlos así al CRM ensucia la base.

## Qué hace

- Normaliza correos a minúsculas y teléfonos españoles a 9 dígitos.
- Deduplica por correo y por teléfono.
- Informe dry-run completo antes de escribir nada; cliente CRM simulado offline.

**Revisión humana:** Los contactos con correo o teléfono no válidos se rechazan a revisión con el motivo, no se corrigen inventando datos.

## Salida de ejemplo

Con los datos de ejemplo incluidos en la carpeta:

```text
DRY-RUN (no se escribe nada)
Contactos de entrada: 7
  Limpios para subir al CRM: 3
  Duplicados descartados: 2
  Rechazados a revisión: 2
    Pedro Sanz     correo no válido
    Sara Gil       teléfono no válido
```

## Cómo ejecutarlo

En Windows, doble clic en `ejecutar.bat`, o desde una terminal en esta carpeta:

```bash
python main.py
python main.py --aplicar
```

Requiere Python 3.11+. Sin claves ni servicios externos.

## Cómo funciona

1. Leer el CSV de entrada.
2. Normalizar y validar correo y teléfono.
3. Deduplicar y mostrar el informe; solo con `--aplicar` se escribe el CSV limpio.

## Estructura

`main.py · datos_ejemplo/contactos.csv · salida/contactos_limpios.csv` · `ejecutar.bat`

## Roadmap

- [ ] Conector con un CRM real (HubSpot/Pipedrive)
- [ ] Fusión de duplicados conservando el dato más completo
- [ ] Sincronización programada con registro de cambios

---

Datos 100% ficticios. Proyecto personal desarrollado con apoyo de IA.
