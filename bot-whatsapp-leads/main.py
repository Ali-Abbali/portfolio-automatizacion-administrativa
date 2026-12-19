"""Simulador offline de bot de WhatsApp de captación y cualificación de
leads. Máquina de estados nuevo -> cualificando -> cualificado ->
derivado a humano. No envía mensajes reales: reproduce conversaciones
de ejemplo y deja el lead listo para que una persona cierre."""

import csv
import os
import re

BASE = os.path.dirname(os.path.abspath(__file__))

PREGUNTAS = [
    ("nombre", "Hola, gracias por escribirnos. ¿Cómo te llamas?"),
    ("necesidad", "¿Qué necesitas automatizar o resolver en tu empresa?"),
    ("tamano", "¿Cuántas personas sois en la empresa?"),
    ("presupuesto", "¿Tenéis un presupuesto aproximado para el proyecto?"),
    ("contacto", "¿Me dejas un correo o teléfono para que te llame una persona?"),
]


class BotLeads:
    """Un lead, una conversación. El estado solo avanza con datos válidos."""

    def __init__(self):
        self.estado = "nuevo"
        self.datos = {}
        self.paso = 0

    def saludo(self):
        self.estado = "cualificando"
        return PREGUNTAS[0][1]

    def responder(self, mensaje):
        campo = PREGUNTAS[self.paso][0]
        if campo == "contacto" and not re.search(r"@|\d{9}", mensaje):
            return (
                "Necesito un correo o un teléfono de 9 dígitos para "
                "poder contactarte. ¿Me lo dejas?"
            )
        if campo == "tamano" and not re.search(r"\d+", mensaje):
            return "¿Me dices un número aproximado de personas?"
        self.datos[campo] = mensaje.strip()
        self.paso += 1
        if self.paso < len(PREGUNTAS):
            return PREGUNTAS[self.paso][1]
        self.estado = "cualificado"
        return self._derivar()

    def _derivar(self):
        self.estado = "derivado a humano"
        return (
            f"Perfecto, {self.datos['nombre']}. Te paso con una persona "
            "del equipo que te contactará con una propuesta."
        )


CONVERSACIONES = [
    [
        "Lucía Ferrer",
        "Automatizar las facturas de proveedores",
        "12 personas",
        "Unos 2.000 EUR",
        "lucia@empresa-ejemplo.es",
    ],
    [
        "Marco Ruiz",
        "Un bot para responder clientes",
        "Somos unos cuantos",
        "5",
        "Sin presupuesto cerrado",
        "666111222",
    ],
    ["Ana Vidal", "Conciliar pagos cada mes", "3", "500 EUR", "mejor por aquí"],
]


def main():
    leads, lineas = [], []
    for mensajes in CONVERSACIONES:
        bot = BotLeads()
        lineas.append(f"--- Lead nuevo (estado: {bot.estado}) ---")
        lineas.append(f"Bot: {bot.saludo()}")
        for mensaje in mensajes:
            lineas.append(f"Cliente: {mensaje}")
            respuesta = bot.responder(mensaje)
            lineas.append(f"Bot: {respuesta}")
            if bot.estado == "derivado a humano":
                break
        # Si el cliente no dio contacto válido, queda en cualificando.
        leads.append({**bot.datos, "estado_final": bot.estado})
        lineas.append(f"[Estado final: {bot.estado}]")
        lineas.append("")
    for linea in lineas:
        print(linea)
    os.makedirs(os.path.join(BASE, "salida"), exist_ok=True)
    with open(os.path.join(BASE, "salida", "conversaciones.txt"), "w", encoding="utf-8") as f:
        f.write("\n".join(lineas))
    campos = ["nombre", "necesidad", "tamano", "presupuesto", "contacto", "estado_final"]
    destino = os.path.join(BASE, "salida", "leads.csv")
    with open(destino, "w", newline="", encoding="utf-8") as f:
        esc = csv.DictWriter(f, fieldnames=campos, extrasaction="ignore")
        esc.writeheader()
        esc.writerows(leads)
    cualificados = sum(1 for lead in leads if lead["estado_final"] == "derivado a humano")
    print(
        f"Leads simulados: {len(leads)}, cualificados y derivados: {cualificados}, "
        f"en cualificación: {len(leads) - cualificados}"
    )
    print(f"Informe: {destino}")


if __name__ == "__main__":
    main()
