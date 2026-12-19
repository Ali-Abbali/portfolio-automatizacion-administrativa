# Bot de WhatsApp para captación de leads

Simulador offline de bot de cualificación con estados nuevo, cualificando, cualificado y derivado a humano.

[← Volver al índice](../README.md)

![Salida de ejemplo](../assets/bot-whatsapp-leads.png)

## Problema

Los leads que escriben por WhatsApp se pierden si nadie responde al momento, y cualificarlos a mano consume tiempo comercial en preguntas repetidas.

## Qué hace

- Máquina de estados: nuevo → cualificando → cualificado → derivado a humano.
- Pregunta nombre, necesidad, tamaño, presupuesto y contacto, validando cada respuesta.
- Deja el lead estructurado en CSV para que una persona cierre la venta.

**Revisión humana:** El bot no vende ni promete precios: cualifica y deriva a una persona; si el contacto no es válido, el lead queda en cualificación, no se descarta en silencio.

## Salida de ejemplo

Con los datos de ejemplo incluidos en la carpeta:

```text
Cliente: Lucía Ferrer
Bot: ¿Qué necesitas automatizar o resolver en tu empresa?
...
Bot: Perfecto, Lucía Ferrer. Te paso con una persona del equipo que te contactará con una propuesta.
[Estado final: derivado a humano]

Leads simulados: 3, cualificados y derivados: 2, en cualificación: 1
```

## Cómo ejecutarlo

En Windows, doble clic en `ejecutar.bat`, o desde una terminal en esta carpeta:

```bash
python main.py
```

Requiere Python 3.11+. Sin claves ni servicios externos.

## Cómo funciona

1. Saludo y paso a cualificando.
2. Una pregunta por paso, con validación de tamaño y contacto.
3. Al completar, cualificado y derivación a humano con datos en CSV.

## Estructura

`main.py · salida/leads.csv · salida/conversaciones.txt` · `ejecutar.bat`

## Roadmap

- [ ] Canal WhatsApp real vía API oficial
- [ ] Puntuación del lead según presupuesto y tamaño
- [ ] Aviso instantáneo al comercial al derivar

---

Datos 100% ficticios. Proyecto personal desarrollado con apoyo de IA.
