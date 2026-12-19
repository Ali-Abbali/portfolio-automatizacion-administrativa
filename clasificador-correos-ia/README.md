# Clasificador de correos con IA

Clasificación de correos por tipo y urgencia, con los casos ambiguos derivados a revisión humana e incluye el prompt equivalente para un LLM.

[← Volver al índice](../README.md)

![Salida de ejemplo](../assets/clasificador-correos-ia.png)

## Problema

La bandeja de entrada mezcla facturas, clientes, soporte y publicidad; clasificarla a mano roba tiempo y los correos urgentes se pierden entre los rutinarios.

## Qué hace

- Clasifica cada correo por tipo: factura de proveedor, cliente, administración, soporte o comercial.
- Detecta urgencia por señales explícitas en el asunto y el texto.
- Incluye `prompt.txt` con el prompt equivalente para clasificar con un modelo de lenguaje.

**Revisión humana:** Los empates y los correos sin coincidencias van a `REVISION_HUMANA`; el sistema no fuerza una categoría.

## Salida de ejemplo

Con los datos de ejemplo incluidos en la carpeta:

```text
FACTURA_PROVEEDOR  urgencia ALTA    URGENTE: último aviso de pago vencido
CLIENTE            urgencia normal  Solicitud de presupuesto
SOPORTE            urgencia normal  Error de acceso a la plataforma
REVISION_HUMANA    urgencia normal  Reunión del jueves (sin coincidencias)
Total: 8 correos, 1 a revisión humana
```

## Cómo ejecutarlo

En Windows, doble clic en `ejecutar.bat`, o desde una terminal en esta carpeta:

```bash
python src/main.py
```

Requiere Python 3.11+. Sin claves ni servicios externos.

## Cómo funciona

1. Leer correos de ejemplo.
2. Puntuar coincidencias por categoría y detectar urgencia.
3. Clasificar o derivar a revisión humana.
4. Escribir `salida/clasificacion.csv`.

## Estructura

`src/main.py · prompt.txt · datos_ejemplo/correos.txt · salida/clasificacion.csv` · `ejecutar.bat`

## Roadmap

- [ ] Clasificación con LLM usando el prompt incluido
- [ ] Acciones por categoría (archivar, avisar, responder)
- [ ] Aprendizaje de remitentes frecuentes

---

Datos 100% ficticios. Proyecto personal desarrollado con apoyo de IA.
