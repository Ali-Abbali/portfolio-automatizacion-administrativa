# Evaluación de prompts de IA

Casos versionados que comprueban JSON válido, citas y contenido, comparando la versión v1 y v2 de un prompt.

[← Volver al índice](../README.md)

![Salida de ejemplo](../assets/evaluacion-prompts-ia.png)

## Problema

Cambiar un prompt sin medir es adivinar: la nueva versión puede responder mejor en un caso y romper el formato o las citas en otros.

## Qué hace

- Casos de prueba versionados en JSON con fuente y contenido esperado.
- Tres comprobaciones por respuesta: JSON válido, cita correcta y contenido esperado.
- Compara v1 y v2 caso a caso y genera el informe en CSV.

**Revisión humana:** Un caso sin evidencia en los documentos debe responderse admitiéndolo; si el modelo inventa, el caso falla y se ve en el informe.

## Salida de ejemplo

Con los datos de ejemplo incluidos en la carpeta:

```text
devolucion-plazo   v1: FALLO (json=no, cita=no, contenido=sí)  v2: OK
sin-evidencia      v1: FALLO (json=no, cita=sí, contenido=no)  v2: OK
Prompt v1: 1/4 casos aprobados
Prompt v2: 4/4 casos aprobados
```

## Cómo ejecutarlo

En Windows, doble clic en `ejecutar.bat`, o desde una terminal en esta carpeta:

```bash
python main.py
```

Requiere Python 3.11+. Sin claves ni servicios externos.

## Cómo funciona

1. Cargar casos y respuestas de cada versión del prompt.
2. Evaluar JSON, cita y contenido por caso.
3. Comparar versiones y escribir el informe.

## Estructura

`main.py · casos/casos.json · casos/respuestas_v1.json · casos/respuestas_v2.json · salida/informe_evaluacion.csv` · `ejecutar.bat`

## Roadmap

- [ ] Ejecutar los casos contra un modelo real
- [ ] Más casos: ambigüedad, idioma, formato numérico
- [ ] Umbral mínimo de aprobados en CI

---

Datos 100% ficticios. Proyecto personal desarrollado con apoyo de IA.
