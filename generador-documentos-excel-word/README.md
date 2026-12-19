# Generador de documentos Excel a Word

Documentos Word reales generados desde una tabla: una solicitud de vacaciones por empleado, con los días calculados.

[← Volver al índice](../README.md)

![Salida de ejemplo](../assets/generador-documentos-excel-word.png)

## Problema

Rellenar a mano el mismo documento para cada empleado —solicitudes, certificados, cartas— repite datos que ya están en una tabla y multiplica los errores de transcripción.

## Qué hace

- Lee la tabla de empleados y genera un `.docx` por fila.
- Calcula los días solicitados, disfrutados y restantes y los presenta en tabla dentro del documento.
- Incluye departamento, fechas y línea de firma, listos para imprimir o enviar.

**Revisión humana:** Los documentos se generan en borrador: la aprobación y la firma siguen siendo de la persona responsable.

## Salida de ejemplo

Con los datos de ejemplo incluidos en la carpeta:

```text
Generado: salida/vacaciones_lucía_ferrer.docx
Generado: salida/vacaciones_marco_ruiz.docx
Generado: salida/vacaciones_sara_león.docx
Generado: salida/vacaciones_iván_soto.docx
Total: 4 documentos Word generados
```

## Cómo ejecutarlo

En Windows, doble clic en `ejecutar.bat`, o desde una terminal en esta carpeta:

```bash
pip install python-docx
python src/main.py
```

Requiere Python 3.11+. Sin claves ni servicios externos.

## Cómo funciona

1. Leer la tabla de empleados.
2. Calcular días solicitados, disfrutados y restantes.
3. Generar un documento Word por empleado.
4. Guardar en `salida/`.

## Estructura

`src/main.py · datos_ejemplo/empleados.csv · salida/*.docx` · `ejecutar.bat`

## Roadmap

- [ ] Plantilla Word editable por la empresa
- [ ] Envío por correo a cada empleado
- [ ] Otros documentos: certificados y comunicaciones

---

Datos 100% ficticios. Proyecto personal desarrollado con apoyo de IA.
