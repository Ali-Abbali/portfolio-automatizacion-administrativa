# Panel de finanzas personales

Proyección de seis meses con ingresos, gastos fijos y pagos puntuales; marca los meses críticos y el colchón necesario.

[← Volver al índice](../README.md)

![Salida de ejemplo](../assets/panel-finanzas-personales.png)

## Problema

Los meses con pagos puntuales —una cuota, un equipo, un seguro— desbordan el presupuesto si se descubren el mismo mes en que vencen.

## Qué hace

- Proyecta seis meses con ingresos, salidas fijas y pagos puntuales identificados.
- Marca como críticos los meses con balance negativo.
- Calcula el colchón necesario para no quedar en negativo en el peor punto.

**Revisión humana:** La proyección orienta la decisión de gasto o ahorro; no mueve dinero ni contrata nada.

## Salida de ejemplo

Con los datos de ejemplo incluidos en la carpeta:

```text
2026-01  ingresos 325.00  salidas 553.81  balance -228.81  [CRÍTICO] Ordenador (1/2)
2026-02  ingresos 325.00  salidas 553.81  balance -228.81  [CRÍTICO] Ordenador (2/2)
2026-03  ingresos 325.00  salidas 303.81  balance  +21.19  [ok]
Alerta: haría falta un colchón de 457.62 EUR para no quedar en negativo
```

## Cómo ejecutarlo

En Windows, doble clic en `ejecutar.bat`, o desde una terminal en esta carpeta:

```bash
python main.py
```

Requiere Python 3.11+. Sin claves ni servicios externos.

## Cómo funciona

1. Definir ingresos, gastos fijos y pagos puntuales.
2. Proyectar mes a mes con acumulado.
3. Marcar meses críticos y colchón necesario.
4. Escribir `salida/prevision.csv`.

## Estructura

`main.py · salida/prevision.csv` · `ejecutar.bat`

## Roadmap

- [ ] Escenarios de ingresos alternativos
- [ ] Gastos variables por categoría
- [ ] Gráfico de acumulado mensual

---

Datos 100% ficticios. Proyecto personal desarrollado con apoyo de IA.
