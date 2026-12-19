# Asistente FAQ interno

Respuestas a preguntas frecuentes desde una base de conocimiento, citando la sección fuente y derivando lo que no sabe.

[← Volver al índice](../README.md)

![Salida de ejemplo](../assets/asistente-faq-interno.png)

## Problema

Las mismas preguntas internas —vacaciones, nóminas, procedimiento de facturas— se responden una y otra vez, y un asistente que inventa la respuesta crea un problema mayor que la duda original.

## Qué hace

- Busca en la base de conocimiento en Markdown la sección que responde a la pregunta.
- Responde citando la sección fuente para que la respuesta sea comprobable.
- Acepta la pregunta como argumento para uso puntual.

**Revisión humana:** Sin coincidencia suficiente deriva la consulta a una persona del equipo; no inventa respuestas.

## Salida de ejemplo

Con los datos de ejemplo incluidos en la carpeta:

```text
P: ¿Cuándo se pagan las nóminas?
R: Las nóminas se pagan el último día laborable de cada mes por transferencia bancaria.
[Fuente: sección «Nóminas» de conocimiento.md]

P: ¿Cuál es la contraseña del wifi de invitados?
R: No tengo esa información en la base de conocimiento. Derivo la consulta a una persona del equipo.
```

## Cómo ejecutarlo

En Windows, doble clic en `ejecutar.bat`, o desde una terminal en esta carpeta:

```bash
python src/main.py
python src/main.py ¿Cuándo se pagan las nóminas?
```

Requiere Python 3.11+. Sin claves ni servicios externos.

## Cómo funciona

1. Cargar la base de conocimiento por secciones.
2. Puntuar la coincidencia de la pregunta con cada sección.
3. Responder citando la fuente o derivar a una persona.

## Estructura

`src/main.py · datos_ejemplo/conocimiento.md` · `ejecutar.bat`

## Roadmap

- [ ] Búsqueda semántica con embeddings
- [ ] Registro de preguntas sin respuesta
- [ ] Interfaz de chat interna

---

Datos 100% ficticios. Proyecto personal desarrollado con apoyo de IA.
