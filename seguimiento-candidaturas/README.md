# Seguimiento de candidaturas

CRM ligero de procesos abiertos: detecta los que llevan 7+ días sin contacto y prepara el texto de seguimiento.

[← Volver al índice](../README.md)

![Salida de ejemplo](../assets/seguimiento-candidaturas.png)

## Problema

En cualquier proceso con seguimiento —candidaturas, presupuestos, incidencias— lo que no se revisa se enfría. Llevarlo de memoria hace que los seguimientos lleguen tarde o no lleguen.

## Qué hace

- Revisa los procesos abiertos y calcula los días desde el último contacto.
- Marca `SEGUIMIENTO` los que superan el umbral de 7 días sin contacto.
- Genera el texto de seguimiento listo para copiar, con asunto y fecha de envío original.
- Distingue esperar y cerrada para no insistir donde no corresponde.

**Revisión humana:** No envía nada por su cuenta: el texto queda preparado y el envío lo decide y lo realiza la persona.

## Salida de ejemplo

Con los datos de ejemplo incluidos en la carpeta:

```text
Total: 6 candidaturas, 3 seguimientos pendientes
  SEGUIMIENTO  Bizneo HR     hace 15 días
  SEGUIMIENTO  FCG Systems   hace 18 días
  SEGUIMIENTO  MIOTI         hace 12 días
```

## Cómo ejecutarlo

En Windows, doble clic en `ejecutar.bat`, o desde una terminal en esta carpeta:

```bash
python src/main.py
```

Requiere Python 3.11+. Sin claves ni servicios externos.

## Cómo funciona

1. Leer candidaturas y fechas de último contacto.
2. Calcular días sin contacto por proceso.
3. Clasificar: seguimiento, esperar, cerrada.
4. Escribir `salida/seguimientos.txt` con los textos.

## Estructura

`src/main.py · datos_ejemplo/candidaturas.csv · salida/seguimientos.txt` · `ejecutar.bat`

## Roadmap

- [ ] Avisos programados semanales
- [ ] Umbral de días configurable por estado
- [ ] Historial de contactos por proceso

---

Datos 100% ficticios. Proyecto personal desarrollado con apoyo de IA.
