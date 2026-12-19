# Automatización de marketing

Puntuación de contactos por señales de interés y borrador de seguimiento según nivel, pendiente de revisión.

[← Volver al índice](../README.md)

![Salida de ejemplo](../assets/automatizacion-marketing.png)

## Problema

Tratar igual a todos los contactos desperdicia esfuerzo en quien no muestra interés y llega tarde a quien sí lo muestra.

## Qué hace

- Puntúa cada contacto por señales de interés (aperturas, visitas, respuestas, descargas).
- Clasifica en caliente, tibio o frío según la puntuación.
- Genera el borrador de seguimiento adecuado a cada nivel.

**Revisión humana:** Los borradores quedan en `PENDIENTE_REVISION`: ningún mensaje se envía sin revisión humana.

## Salida de ejemplo

Con los datos de ejemplo incluidos en la carpeta:

```text
CALIENTE  115 pts  Pablo León    Asesoría León
CALIENTE   90 pts  Marta Vidal   Gestoría Norte
TIBIO      45 pts  Elena Prado   Clínica Prisma
TIBIO      35 pts  Raúl Ortiz    Logística Vega
FRÍO        5 pts  Jorge Campos  Talleres Sur
FRÍO        0 pts  Nuria Gil     Hotel Miramar
Total: 6 contactos, 2 calientes
```

## Cómo ejecutarlo

En Windows, doble clic en `ejecutar.bat`, o desde una terminal en esta carpeta:

```bash
python main.py
```

Requiere Python 3.11+. Sin claves ni servicios externos.

## Cómo funciona

1. Leer contactos y señales de interés.
2. Puntuar y clasificar por nivel.
3. Generar borrador según nivel.
4. Escribir `salida/seguimiento_contactos.csv`.

## Estructura

`main.py · contactos.csv · salida/seguimiento_contactos.csv` · `ejecutar.bat`

## Roadmap

- [ ] Pesos de puntuación configurables
- [ ] Integración con CRM
- [ ] Cadencias de seguimiento por nivel

---

Datos 100% ficticios. Proyecto personal desarrollado con apoyo de IA.
