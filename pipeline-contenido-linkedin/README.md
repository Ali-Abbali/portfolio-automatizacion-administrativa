# Pipeline de contenido para LinkedIn

Calendario editorial de 4 semanas con borradores completos, todos pendientes de aprobación humana antes de publicar.

[← Volver al índice](../README.md)

![Salida de ejemplo](../assets/pipeline-contenido-linkedin.png)

## Problema

Publicar con constancia exige decidir temas, redactar y programar cada semana; sin sistema, el contenido depende del tiempo libre y se abandona.

## Qué hace

- Genera un calendario de 4 semanas, martes y jueves, con temas de automatización, IA, contabilidad y marketing.
- Redacta el borrador completo de cada publicación, con cierre y etiquetas.
- Todo queda en estado `PENDIENTE_APROBACION`: nada se publica automáticamente.

**Revisión humana:** La aprobación, edición final y publicación de cada texto son manuales por diseño.

## Salida de ejemplo

Con los datos de ejemplo incluidos en la carpeta:

```text
2026-01-20  [Automatización] Cómo automatizar el archivo de facturas de proveedores sin perder el control
2026-01-22  [IA aplicada]    IA en la administración: qué delegar y qué revisar siempre a mano
2026-01-27  [Contabilidad]   Conciliación bancaria: los 3 errores que más tiempo roban cada mes
Total: 8 borradores en cola, todos PENDIENTE_APROBACION
```

## Cómo ejecutarlo

En Windows, doble clic en `ejecutar.bat`, o desde una terminal en esta carpeta:

```bash
python main.py
```

Requiere Python 3.11+. Sin claves ni servicios externos.

## Cómo funciona

1. Definir temas y cadencia de publicación.
2. Generar fechas y borradores.
3. Marcar todo como pendiente de aprobación.
4. Escribir `salida/calendario_contenido.csv`.

## Estructura

`main.py · salida/calendario_contenido.csv` · `ejecutar.bat`

## Roadmap

- [ ] Banco de temas ampliable por área
- [ ] Registro de publicaciones y resultados
- [ ] Variantes de texto para prueba A/B

---

Datos 100% ficticios. Proyecto personal desarrollado con apoyo de IA.
