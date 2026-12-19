# Automatización de procesos e IA aplicada — Ali Abbali Cheqrouni

Catorce proyectos funcionales de automatización de procesos e IA aplicada a la empresa, cada uno ejecutable con sus datos de ejemplo y con salida real verificada.
Procesos administrativos y contables, marketing y contenidos, finanzas y datos, y agentes de IA con revisión humana de las excepciones.

![Python](https://img.shields.io/badge/Python-3.11%2B-3776AB?logo=python&logoColor=white)
![n8n](https://img.shields.io/badge/n8n-workflows-EA4B71?logo=n8n&logoColor=white)
![Excel](https://img.shields.io/badge/Excel-openpyxl-217346?logo=microsoftexcel&logoColor=white)
![Licencia MIT](https://img.shields.io/badge/Licencia-MIT-blue)
![Último commit](https://img.shields.io/github/last-commit/Ali-Abbali/portfolio-automatizacion-administrativa)

[LinkedIn](https://www.linkedin.com/in/ali-abbali) · [zhibali876@gmail.com](mailto:zhibali876@gmail.com)

![Ejemplo de salida: conciliador de facturas y recibos](assets/conciliador-facturas-recibos.png)

## Qué hay aquí

Cada carpeta es un proyecto completo e independiente: código, datos de ejemplo ficticios, lanzador para Windows y la salida que genera al ejecutarlo. No son maquetas: el conciliador cruza 12 facturas y separa las dudosas, el dashboard genera un Excel con fórmulas vivas, el generador crea documentos Word reales y el flujo de n8n se importa tal cual. El criterio común es automatizar lo repetitivo y dejar las excepciones a revisión humana.

## Proyectos

### Procesos administrativos y contables

| Proyecto | Qué resuelve | Stack | Salida |
|---|---|---|---|
| [Conciliador de facturas y recibos](conciliador-facturas-recibos/) | Cruce automático de facturas emitidas con recibos bancarios, con los casos dudosos separados para revisión manual | Python · CSV | Informe CSV de conciliación |
| [Organizador de facturas de proveedores](organizador-facturas-proveedores/) | Archivo y renombrado de facturas recibidas por proveedor según reglas, con simulación previa y sin sobrescribir nunca | Python · reglas CSV | Plan de archivo / copias renombradas |
| [Flujo n8n de registro de facturas](flujo-n8n-registro-facturas/) | Flujo de n8n importable que registra facturas válidas y deriva las dudosas a revisión, con la misma lógica en Python para probarla sin n8n | n8n · Python | Registro / aviso de revisión |
| [Control de vencimientos de pagos](control-vencimientos-pagos/) | Clasificación de pagos pendientes por urgencia con previsión de desembolso a 7 y 30 días | Python · CSV | Informe CSV por urgencia |
| [Generador de documentos Excel a Word](generador-documentos-excel-word/) | Documentos Word reales generados desde una tabla: una solicitud de vacaciones por empleado, con los días calculados | Python · python-docx · Excel/CSV | 4 documentos .docx |
| [Extractor de datos de facturas](extractor-datos-facturas/) | Extracción de número, proveedor, fecha, base, IVA y total del texto de facturas, con validación aritmética | Python · regex · CSV | CSV de facturas extraídas |
| [Seguimiento de candidaturas](seguimiento-candidaturas/) | CRM ligero de procesos abiertos: detecta los que llevan 7+ días sin contacto y prepara el texto de seguimiento | Python · CSV | Textos de seguimiento |

### Marketing y contenidos

| Proyecto | Qué resuelve | Stack | Salida |
|---|---|---|---|
| [Pipeline de contenido para LinkedIn](pipeline-contenido-linkedin/) | Calendario editorial de 4 semanas con borradores completos, todos pendientes de aprobación humana antes de publicar | Python · CSV | Calendario CSV con borradores |
| [Automatización de marketing](automatizacion-marketing/) | Puntuación de contactos por señales de interés y borrador de seguimiento según nivel, pendiente de revisión | Python · CSV | CSV puntuado con borradores |

### Finanzas y datos

| Proyecto | Qué resuelve | Stack | Salida |
|---|---|---|---|
| [Dashboard contable en Excel](dashboard-contable-excel/) | Libro Excel con movimientos y resumen mensual de ventas, gastos, resultado e IVA, con fórmulas vivas y gráfico | Python · openpyxl · Excel | Libro .xlsx con fórmulas |
| [Panel de finanzas personales](panel-finanzas-personales/) | Proyección de seis meses con ingresos, gastos fijos y pagos puntuales; marca los meses críticos y el colchón necesario | Python · CSV | Previsión CSV con alertas |

### Agentes de IA y atención

| Proyecto | Qué resuelve | Stack | Salida |
|---|---|---|---|
| [Clasificador de correos con IA](clasificador-correos-ia/) | Clasificación de correos por tipo y urgencia, con los casos ambiguos derivados a revisión humana e incluye el prompt equivalente para un LLM | Python · prompt LLM | CSV de clasificación |
| [Asistente FAQ interno](asistente-faq-interno/) | Respuestas a preguntas frecuentes desde una base de conocimiento, citando la sección fuente y derivando lo que no sabe | Python · Markdown | Respuesta con fuente / derivación |
| [Agente de IA para pymes](agente-ia-pymes/) | Atención al cliente desde una base de conocimiento verificada, citando la fuente y registrando lo que deriva a una persona | Python · CSV | Respuesta con fuente / derivación registrada |

## Cómo probarlo

Requisitos: Python 3.11+. Dos proyectos usan librerías externas (`openpyxl` y `python-docx`), instalables desde la raíz:

```bash
pip install -r requirements.txt
```

En Windows, doble clic en el `ejecutar.bat` de cada carpeta. Sin claves, sin cuentas y sin servicios externos: todo corre en local con los datos de ejemplo incluidos.

## Criterios de diseño

- **Revisión humana de excepciones.** Lo que no cuadra, no se reconoce o no consta se deriva a una persona; ningún proyecto inventa la respuesta ni fuerza el registro.
- **Simulación antes de aplicar.** Las operaciones sobre archivos muestran primero el plan completo y solo actúan con confirmación explícita.
- **Nunca sobrescribir.** Las copias y documentos generados no reemplazan archivos existentes sin señalarlo.
- **Datos 100% ficticios.** Empresas, importes y personas de los ejemplos son inventados; ningún dato real de empresa o cliente forma parte del repositorio.

## Estructura del repositorio

```text
portfolio-automatizacion-administrativa/
├── README.md
├── LICENSE
├── requirements.txt
├── assets/                  # capturas de salida de cada proyecto
├── conciliador-facturas-recibos/
├── organizador-facturas-proveedores/
├── flujo-n8n-registro-facturas/
├── control-vencimientos-pagos/
├── generador-documentos-excel-word/
├── extractor-datos-facturas/
├── seguimiento-candidaturas/
├── pipeline-contenido-linkedin/
├── automatizacion-marketing/
├── dashboard-contable-excel/
├── panel-finanzas-personales/
├── clasificador-correos-ia/
├── asistente-faq-interno/
└── agente-ia-pymes/
```

## Sobre el autor

Ali Abbali Cheqrouni, técnico superior en Administración y Finanzas, especializado en automatización de procesos con Python, Excel, n8n e IA aplicada.
Contacto: [LinkedIn](https://www.linkedin.com/in/ali-abbali) · [zhibali876@gmail.com](mailto:zhibali876@gmail.com)

## Licencia

[MIT](LICENSE). Proyectos personales desarrollados con apoyo de IA.
