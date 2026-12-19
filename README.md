# Automatización de procesos e IA aplicada — Ali Abbali Cheqrouni

Dieciocho proyectos funcionales de automatización de procesos e IA aplicada a la empresa, cada uno ejecutable con sus datos de ejemplo y con salida real verificada.
Procesos administrativos y contables, marketing y contenidos, finanzas y datos, y agentes de IA con revisión humana de las excepciones.

![Python](https://img.shields.io/badge/Python-3.11%2B-3776AB?logo=python&logoColor=white)
![n8n](https://img.shields.io/badge/n8n-workflows-EA4B71?logo=n8n&logoColor=white)
![Excel](https://img.shields.io/badge/Excel-openpyxl-217346?logo=microsoftexcel&logoColor=white)
![Licencia MIT](https://img.shields.io/badge/Licencia-MIT-blue)
![Último commit](https://img.shields.io/github/last-commit/Ali-Abbali/portfolio-automatizacion-administrativa)
[![CI](https://github.com/Ali-Abbali/portfolio-automatizacion-administrativa/actions/workflows/ci.yml/badge.svg)](https://github.com/Ali-Abbali/portfolio-automatizacion-administrativa/actions/workflows/ci.yml)

[LinkedIn](https://www.linkedin.com/in/ali-abbali) · [zhibali876@gmail.com](mailto:zhibali876@gmail.com)

![Ejemplo de salida: conciliador de facturas y recibos](assets/conciliador-facturas-recibos.png)

## Qué hay aquí

Cada carpeta es un proyecto completo e independiente: código, datos de ejemplo ficticios, lanzador para Windows y la salida que genera al ejecutarlo. No son maquetas: el conciliador cruza 12 facturas y separa las dudosas, el dashboard genera un Excel con fórmulas vivas, el generador crea documentos Word reales y el flujo de n8n se importa tal cual. El criterio común es automatizar lo repetitivo y dejar las excepciones a revisión humana.

## Cómo funciona todo esto

```mermaid
flowchart LR
    A[Entrada: CSV, documentos, correos, mensajes] --> B[Proceso: Python / n8n / IA]
    B --> C{Validación}
    C -->|Cuadra y consta| D[Automático: informe, registro, respuesta con cita]
    C -->|Dudoso o sin evidencia| E[Revisión humana]
    D --> F[Salida verificable]
    E --> F
```

## Resultados honestos

Cifras reales de ejecutar cada proyecto insignia con sus datos de ejemplo incluidos, y su límite declarado:

| Proyecto | Resultado con los datos de ejemplo | Límite |
|---|---|---|
| Conciliador de facturas y recibos | 12 facturas: 9 conciliadas, 1 a revisar, 2 sin recibo, 1 recibo huérfano | Cruza por referencia o importe único; no lee extractos bancarios reales |
| Extractor de datos de facturas | 5 facturas: 3 válidas, 2 a revisión (IVA que no cuadra, importes ausentes) | Trabaja sobre texto ya extraído; el OCR en sí no está incluido |
| Asistente RAG documental | 4 preguntas: 3 respondidas citando documento y fragmento, 1 derivada sin evidencia | Búsqueda TF-IDF offline; no redacta con un LLM ni lee PDF |
| Evaluación de prompts de IA | Prompt v1: 1/4 casos aprobados; v2: 4/4 (JSON, cita y contenido) | Respuestas de ejemplo offline; falta ejecutar contra un modelo real |
| Bot de WhatsApp para leads | 3 leads simulados: 2 cualificados y derivados, 1 en cualificación | Simulador offline; no envía mensajes reales de WhatsApp |
| Sincronizador de contactos CRM | 7 contactos: 3 limpios, 2 duplicados, 2 rechazados con motivo | Cliente CRM simulado; falta el conector con un CRM real |

## Qué es ficticio y qué no

**Ficticio:** todas las empresas, personas, importes, correos y documentos de ejemplo. Ningún dato real de empresa o cliente forma parte del repositorio, y ningún proyecto está desplegado para una empresa.

**No ficticio:** el código, que se ejecuta de verdad con un comando; las salidas, generadas al ejecutar cada proyecto; los tests (22, con pytest) y el CI con ruff que los verifica en cada cambio; y el criterio de diseño: lo dudoso va a revisión humana.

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
| [Sincronizador de contactos CRM](sincronizador-crm/) | Limpieza y deduplicación de contactos normalizando teléfonos y correos, con informe dry-run antes de escribir | Python · CSV | CSV limpio para el CRM |

### Marketing y contenidos

| Proyecto | Qué resuelve | Stack | Salida |
|---|---|---|---|
| [Pipeline de contenido para LinkedIn](pipeline-contenido-linkedin/) | Calendario editorial de 4 semanas con borradores completos, todos pendientes de aprobación humana antes de publicar | Python · CSV | Calendario CSV con borradores |
| [Automatización de marketing](automatizacion-marketing/) | Puntuación de contactos por señales de interés y borrador de seguimiento según nivel, pendiente de revisión | Python · CSV | CSV puntuado con borradores |
| [Bot de WhatsApp para captación de leads](bot-whatsapp-leads/) | Simulador de bot de cualificación con estados nuevo, cualificando, cualificado y derivado a humano | Python · máquina de estados | Leads cualificados en CSV |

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
| [Asistente RAG documental](asistente-rag-documental/) | Respuestas desde documentos TXT con similitud TF-IDF propia, citando documento y fragmento; sin evidencia, deriva | Python · TF-IDF | Respuesta con citas / derivación |
| [Evaluación de prompts de IA](evaluacion-prompts-ia/) | Casos versionados que comprueban JSON válido, citas y contenido, comparando la v1 y la v2 de un prompt | Python · JSON | Informe de evaluación CSV |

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
├── agente-ia-pymes/
├── asistente-rag-documental/
├── bot-whatsapp-leads/
├── sincronizador-crm/
├── evaluacion-prompts-ia/
├── tests/                   # 22 tests con pytest
└── .github/workflows/ci.yml # ruff + pytest en cada cambio
```

## Sobre el autor

Ali Abbali Cheqrouni, técnico superior en Administración y Finanzas, especializado en automatización de procesos con Python, Excel, n8n e IA aplicada.
Contacto: [LinkedIn](https://www.linkedin.com/in/ali-abbali) · [zhibali876@gmail.com](mailto:zhibali876@gmail.com)

## Licencia

[MIT](LICENSE). Proyectos personales desarrollados con apoyo de IA.
