# Control de vencimientos de pagos

Clasificación de pagos pendientes por urgencia con previsión de desembolso a 7 y 30 días.

[← Volver al índice](../README.md)

![Salida de ejemplo](../assets/control-vencimientos-pagos.png)

## Problema

Sin una vista ordenada de vencimientos, los pagos a proveedores se descubren cuando ya están vencidos o se concentran en una semana sin previsión de tesorería.

## Qué hace

- Descarta los pagos ya realizados y ordena los pendientes por fecha de vencimiento.
- Clasifica por urgencia: vencido, esta semana, este mes, más adelante.
- Calcula el desembolso previsto a 7 y a 30 días, incluidos los vencidos.

**Revisión humana:** La decisión de pagar, aplazar o negociar sigue siendo manual; la herramienta solo ordena y suma.

## Salida de ejemplo

Con los datos de ejemplo incluidos en la carpeta:

```text
Pagos pendientes a 2026-01-15: 7
Desembolso próximos 7 días (incl. vencidos): 2157.55 EUR
Desembolso próximos 30 días (incl. vencidos): 4060.55 EUR
```

## Cómo ejecutarlo

En Windows, doble clic en `ejecutar.bat`, o desde una terminal en esta carpeta:

```bash
python src/main.py
```

Requiere Python 3.11+. Sin claves ni servicios externos.

## Cómo funciona

1. Leer pagos de ejemplo (CSV) y descartar los realizados.
2. Calcular días hasta cada vencimiento.
3. Clasificar por urgencia y sumar desembolsos a 7/30 días.
4. Escribir `salida/vencimientos.csv`.

## Estructura

`src/main.py · datos_ejemplo/pagos.csv · salida/vencimientos.csv` · `ejecutar.bat`

## Roadmap

- [ ] Avisos automáticos antes del vencimiento
- [ ] Cruce con saldo bancario previsto
- [ ] Descuentos por pronto pago en la priorización

---

Datos 100% ficticios. Proyecto personal desarrollado con apoyo de IA.
