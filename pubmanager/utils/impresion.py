from escpos.printer import Usb, Network
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A4
import os

def print_thermal_ticket(sale_data, printer_type='USB', printer_address=None):
    """
    Imprime un ticket de venta en una impresora térmica (ESC/POS).
    """
    try:
        # En una integración real:
        # if printer_type == 'USB':
        #     printer = Usb(0x04b8, 0x0202) # Epson
        # elif printer_type == 'Network':
        #     printer = Network(printer_address)
        # else:
        #     return False

        # Simulo comandos ESC/POS básicos
        print(f"\x1b\x40") # ESC @ (Inicializar)
        print(f"\x1b\x61\x01") # ESC a 1 (Centrar)
        print("PUB MANAGER CHILE")
        print("RUT: 12.345.678-9")
        print("-" * 32)
        print(f"FOLIO: {sale_data.get('folio', '0001')}")
        print(f"FECHA: {sale_data.get('date', 'HOY')}")
        print("-" * 32)

        for item in sale_data.get('items', []):
            print(f"{item['name']} x{item['quantity']} ${item['price'] * item['quantity']}")

        print("-" * 32)
        print(f"TOTAL: ${sale_data.get('total', 0)}")
        print(f"PROPINA: ${sale_data.get('tip', 0)}")
        print("-" * 32)
        print("GRACIAS POR SU COMPRA")
        print("\x1d\x56\x42\x00") # GS V (Corte parcial)

        return True
    except Exception as e:
        print(f"Error al imprimir: {e}")
        return False

def generate_pdf_report(data, filename, report_title="Reporte de Ventas"):
    """
    Genera un reporte en PDF con los datos proporcionados.
    """
    try:
        c = canvas.Canvas(filename, pagesize=A4)
        width, height = A4

        # Título
        c.setFont("Helvetica-Bold", 16)
        c.drawString(50, height - 50, report_title)

        # Contenido básico
        c.setFont("Helvetica", 12)
        y = height - 100
        for row in data:
            # row: dict con datos a imprimir
            text = " | ".join([f"{k}: {v}" for k, v in row.items()])
            c.drawString(50, y, text)
            y -= 20
            if y < 50:
                c.showPage()
                y = height - 50

        c.save()
        return True
    except Exception as e:
        print(f"Error al generar PDF: {e}")
        return False
