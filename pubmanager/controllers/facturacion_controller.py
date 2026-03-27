from ..utils import sii_integration as sii
from sqlalchemy import update
from ..database import engine
from ..models import sales

class FacturacionController:
    def __init__(self):
        self.engine = engine

    def process_invoice(self, sale_id, invoice_type='Boleta'):
        """
        Gestiona la emisión de boleta o factura electrónica al SII.
        """
        # 1. Obtener datos de la venta de la base de datos (omitido por brevedad, se asume conocido)
        sale_data = {"total": 10000, "items": []} # Mock

        # 2. Llamar a la integración SII
        if invoice_type == 'Boleta':
            response = sii.generate_boleta_electronica(sale_data)
        elif invoice_type == 'Factura':
            response = sii.generate_factura_electronica(sale_data)
        else:
            return None

        # 3. Guardar folio y resultado en la BD
        if response.get("status") == "success":
            with self.engine.connect() as conn:
                stmt = update(sales).where(sales.c.id == sale_id).values(
                    invoice_number=response.get("folio"),
                    invoice_type=invoice_type
                )
                conn.execute(stmt)
                conn.commit()
            return response.get("folio")

        return None

    def void_invoice(self, sale_id, reason="Anulación"):
        """
        Emite nota de crédito para anular un DTE.
        """
        # Lógica para emitir nota de crédito
        return True
