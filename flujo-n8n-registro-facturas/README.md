# Registro de facturas con n8n e IA

Flujo de n8n que extrae proveedor, fecha, número e importe de una factura con IA, valida los campos y avisa si falta algo o el importe no cuadra.

## El problema
Registrar a mano las facturas que llegan por correo en una hoja de control.

## Qué hace
- Disparador manual con texto de factura de ejemplo.
- Nodo de IA que extrae los campos en JSON.
- Validación: si falta un campo o el importe no es válido, aviso de excepción.
- Si todo cuadra, fila nueva en la hoja de control.

## Cómo probarlo
Importa `workflow.json` en tu n8n, conecta tus credenciales (nunca se suben al repo) y ejecuta con los textos de `ejemplos/`.

## Datos de ejemplo
100% ficticios. La factura 05 tiene un dato mal a propósito para enseñar cómo el flujo lo caza.

## Qué aprendí
- [Completar al construirlo]

## Mejoras previstas
- Disparador por correo real y adjuntos PDF.

---
Proyecto personal desarrollado con apoyo de IA.
Autor: Ali Abbali Cheqrouni — Administración, contabilidad y automatización de procesos.
