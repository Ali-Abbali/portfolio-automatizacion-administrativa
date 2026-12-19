"""Genera documentos Word (.docx) desde una tabla: una solicitud de
vacaciones por empleado, con días restantes calculados y firma."""
import csv, os
from docx import Document
from docx.shared import Pt
from docx.enum.text import WD_ALIGN_PARAGRAPH
BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

def generar(e, carpeta):
    doc = Document()
    titulo = doc.add_heading("Solicitud de vacaciones", level=1)
    titulo.alignment = WD_ALIGN_PARAGRAPH.CENTER
    doc.add_paragraph(f"Empleado/a: {e['nombre']}")
    doc.add_paragraph(f"Departamento: {e['departamento']}")
    doc.add_paragraph(f"Solicita {e['dias']} días de vacaciones, del {e['fecha_inicio']} "
                      f"al {e['fecha_fin']}, con cargo al ejercicio {e['ejercicio']}.")
    tabla = doc.add_table(rows=1, cols=3)
    tabla.style = "Light Grid Accent 1"
    for celda, texto in zip(tabla.rows[0].cells,
                            ["Días solicitados", "Días disfrutados", "Días restantes"]):
        celda.text = texto
    fila = tabla.add_row().cells
    fila[0].text = e["dias"]
    fila[1].text = e["dias_disfrutados"]
    fila[2].text = str(int(e["dias_totales"]) - int(e["dias_disfrutados"]) - int(e["dias"]))
    doc.add_paragraph()
    firma = doc.add_paragraph("Firma del empleado/a: ______________________    Fecha: __________")
    for run in firma.runs:
        run.font.size = Pt(10)
    ruta = os.path.join(carpeta, "vacaciones_" + e["nombre"].lower().replace(" ", "_") + ".docx")
    doc.save(ruta)
    return ruta

def main():
    with open(os.path.join(BASE, "datos_ejemplo", "empleados.csv"), encoding="utf-8") as f:
        empleados = list(csv.DictReader(f))
    carpeta = os.path.join(BASE, "salida")
    os.makedirs(carpeta, exist_ok=True)
    for e in empleados:
        print("Generado:", generar(e, carpeta))
    print(f"Total: {len(empleados)} documentos Word generados")

if __name__ == "__main__":
    main()
