# Asistente RAG documental

Responde preguntas desde documentos TXT citando documento y fragmento; sin evidencia, lo dice y deriva. Offline, sin claves.

[← Volver al índice](../README.md)

![Salida de ejemplo](../assets/asistente-rag-documental.png)

## Problema

La documentación interna (políticas, envíos, garantía) está en archivos sueltos y responder exige buscar a mano; un asistente que inventa respuestas es peor que no tenerlo.

## Qué hace

- Indexa los documentos de `documentos/` por fragmentos con similitud TF-IDF propia, sin librerías ni claves.
- Responde con el fragmento más relevante y cita documento y texto exacto.
- Acepta una pregunta por argumento para probarlo con consultas propias.

**Revisión humana:** Si ningún fragmento supera el umbral de similitud, responde que no hay evidencia y deriva a una persona; nunca completa la respuesta por su cuenta.

## Salida de ejemplo

Con los datos de ejemplo incluidos en la carpeta:

```text
Pregunta: ¿Cuántos días tengo para devolver un producto?
Respuesta: Las devoluciones se aceptan durante los 30 días siguientes a la compra.
  Fuente: [politica_devoluciones.txt] "Las devoluciones se aceptan durante los 30 días siguientes a la compra."

Pregunta: ¿Hacéis reparación de bicicletas?
Respuesta: No hay evidencia en los documentos para responder a eso; se deriva a una persona.

Documentos: 4, fragmentos indexados: 15, preguntas: 4, sin evidencia (derivadas): 1
```

## Cómo ejecutarlo

En Windows, doble clic en `ejecutar.bat`, o desde una terminal en esta carpeta:

```bash
python main.py
python main.py ¿Cuántos años de garantía hay?
```

Requiere Python 3.11+. Sin claves ni servicios externos.

## Cómo funciona

1. Cargar documentos y trocearlos por líneas.
2. Construir el índice TF-IDF con raíz simple en español.
3. Buscar por similitud coseno y citar, o derivar si no hay evidencia.

## Estructura

`main.py · documentos/*.txt · salida/respuestas.txt` · `ejecutar.bat`

## Roadmap

- [ ] Fragmentos por párrafos y PDF
- [ ] Embeddings con modelo local
- [ ] Respuesta redactada por LLM restringida a las citas

---

Datos 100% ficticios. Proyecto personal desarrollado con apoyo de IA.
