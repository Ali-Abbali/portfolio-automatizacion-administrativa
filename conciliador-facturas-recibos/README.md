# Conciliador de facturas y recibos

Cruce automático de facturas emitidas con recibos bancarios, con los casos dudosos separados para revisión manual.

[← Volver al índice](../README.md)

![Salida de ejemplo](../assets/conciliador-facturas-recibos.png)

## Problema

Conciliar a mano facturas con cobros bancarios consume tiempo cada mes y los errores de importe pasan desapercibidos hasta el cierre. El cruce manual tampoco deja rastro de qué quedó sin cobrar ni de qué recibos no corresponden a ninguna factura.

## Qué hace

- Cruza cada factura con su recibo por referencia y, si falta la referencia, por importe único inequívoco.
- Marca como `REVISAR` las diferencias de importe entre factura y recibo.
- Marca como `SIN RECIBO` las facturas sin cobro que las cubra.
- Detecta recibos huérfanos sin factura asociada (comisiones, cobros no identificados).

**Revisión humana:** Las diferencias de importe y las facturas sin recibo no se resuelven solas: quedan señaladas en el informe para decisión manual.

## Salida de ejemplo

Con los datos de ejemplo incluidos en la carpeta:

```text
Facturas procesadas: 12
  CONCILIADA: 9
  REVISAR: 1
  SIN RECIBO: 2
Recibos sin factura asociada: 1
  - R-11 Comisión bancaria -12.00 EUR
```

## Cómo ejecutarlo

En Windows, doble clic en `ejecutar.bat`, o desde una terminal en esta carpeta:

```bash
python src/conciliar.py
```

Requiere Python 3.11+. Sin claves ni servicios externos.

## Cómo funciona

1. Leer facturas y recibos de ejemplo (CSV).
2. Cruzar por referencia; si no hay, por importe único.
3. Clasificar: conciliada, revisar, sin recibo, recibo huérfano.
4. Escribir `salida/resultado.csv` y resumen por consola.

## Estructura

`src/conciliar.py · datos_ejemplo/ (facturas.csv, recibos.csv) · salida/resultado.csv` · `ejecutar.bat`

## Roadmap

- [ ] Cruce por importe con tolerancia configurable
- [ ] Lectura de extractos bancarios en formato Norma 43
- [ ] Informe de antigüedad de facturas sin cobrar

---

Datos 100% ficticios. Proyecto personal desarrollado con apoyo de IA.
