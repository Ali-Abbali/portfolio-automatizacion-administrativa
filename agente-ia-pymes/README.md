# Agente de IA para pymes

Atención al cliente desde una base de conocimiento verificada, citando la fuente y registrando lo que deriva a una persona.

[← Volver al índice](../README.md)

![Salida de ejemplo](../assets/agente-ia-pymes.png)

## Problema

Una pyme responde a diario las mismas preguntas de horario, envíos y devoluciones; automatizarlas sin control arriesga respuestas incorrectas delante del cliente.

## Qué hace

- Responde desde `conocimiento.csv`, una base verificada de preguntas y respuestas.
- Cita la fuente de cada respuesta.
- Registra las consultas derivadas para ampliar la base con casos reales.

**Revisión humana:** Lo que no consta en la base verificada se deriva a una persona del equipo; el agente no improvisa.

## Salida de ejemplo

Con los datos de ejemplo incluidos en la carpeta:

```text
Cliente: ¿Hacéis envíos a domicilio y cuánto cuestan?
Agente: Hacemos envíos a domicilio en 24-48 h. Coste 4,95 EUR, gratis en pedidos desde 50 EUR. [Fuente: Envíos]

Cliente: ¿Tenéis servicio de reparación de bicicletas?
Agente: No tengo esa información verificada; le paso con una persona del equipo.
Consultas: 4, derivadas a una persona: 1
```

## Cómo ejecutarlo

En Windows, doble clic en `ejecutar.bat`, o desde una terminal en esta carpeta:

```bash
python main.py
python main.py ¿Hacéis envíos a domicilio?
```

Requiere Python 3.11+. Sin claves ni servicios externos.

## Cómo funciona

1. Cargar la base de conocimiento verificada.
2. Buscar la respuesta que coincide con la consulta.
3. Responder citando fuente o derivar y registrar.

## Estructura

`main.py · conocimiento.csv · salida/consultas_derivadas.txt` · `ejecutar.bat`

## Roadmap

- [ ] Canal WhatsApp/web con la misma base
- [ ] Panel de consultas derivadas frecuentes
- [ ] Respuestas con modelo de IA restringido a la base

---

Datos 100% ficticios. Proyecto personal desarrollado con apoyo de IA.
