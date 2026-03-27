from sqlalchemy import select, insert, update
from ..database import engine
from ..models import sales, sale_details, products, cash_box, company
from .inventario_controller import InventarioController
import datetime

class VentasController:
    def __init__(self):
        self.engine = engine
        self.inventario = InventarioController()

    def check_alcohol_sale_allowed(self):
        """Verifica si la venta de alcohol está permitida según el horario configurado."""
        with self.engine.connect() as conn:
            stmt = select(company.c.alcohol_sale_end_time)
            result = conn.execute(stmt).first()
            if result and result[0]:
                end_time_str = result[0] # Formato HH:MM
                now = datetime.datetime.now()
                end_time = datetime.datetime.strptime(end_time_str, "%H:%M").time()
                # Si ahora es tarde (ej. 04:00 AM) y el límite es 03:00 AM, no se permite
                # Este es un chequeo simplificado.
                if now.time() > end_time and now.time() < datetime.time(8, 0): # Entre límite y las 8 AM
                    return False
        return True

    def create_sale(self, client_id, user_id, table_id, items, total, tip=0.0, payment_method='Efectivo', invoice_type='Boleta'):
        """
        Registra una venta con su detalle, actualiza el stock y el flujo de caja.
        """
        # Validar alcohol (opcional, se puede llamar desde la vista para mejor UX)
        if not self.check_alcohol_sale_allowed():
            # Aquí se podría filtrar items que sean alcohol, por ahora solo retorno un flag o log
            print("AVISO: Venta fuera de horario de alcohol.")

        with self.engine.connect() as conn:
            # 1. Registrar la venta
            stmt_sale = insert(sales).values(
                date=datetime.datetime.now(),
                client_id=client_id,
                user_id=user_id,
                table_id=table_id,
                total=total,
                tip=tip,
                payment_method=payment_method,
                status='Pagada',
                invoice_type=invoice_type
            )
            result = conn.execute(stmt_sale)
            sale_id = result.inserted_primary_key[0]

            # 2. Registrar el detalle y actualizar stock
            for item in items:
                # item: dict con product_id, quantity, price, discount
                stmt_detail = insert(sale_details).values(
                    sale_id=sale_id,
                    product_id=item['product_id'],
                    quantity=item['quantity'],
                    price=item['price'],
                    discount=item.get('discount', 0.0)
                )
                conn.execute(stmt_detail)

                # Actualizar stock (usando la misma conexión)
                self.inventario.update_stock(item['product_id'], item['quantity'], operation='subtract', conn=conn)

            conn.commit()
            return sale_id

    def get_sales_by_period(self, start_date, end_date):
        with self.engine.connect() as conn:
            stmt = select(sales).where(sales.c.date.between(start_date, end_date))
            result = conn.execute(stmt).fetchall()
            return [dict(row._mapping) for row in result]

    def open_cash_box(self, initial_amount, user_id):
        with self.engine.connect() as conn:
            stmt = insert(cash_box).values(
                opening_date=datetime.datetime.now(),
                initial_amount=initial_amount,
                user_id=user_id,
                status='Abierta'
            )
            conn.execute(stmt)
            conn.commit()
            return True

    def close_cash_box(self, final_amount, cash_box_id):
        with self.engine.connect() as conn:
            stmt = update(cash_box).where(cash_box.c.id == cash_box_id).values(
                closing_date=datetime.datetime.now(),
                final_amount=final_amount,
                status='Cerrada'
            )
            conn.execute(stmt)
            conn.commit()
            return True

    def get_active_cash_box(self):
        with self.engine.connect() as conn:
            stmt = select(cash_box).where(cash_box.c.status == 'Abierta').order_by(cash_box.c.opening_date.desc())
            result = conn.execute(stmt).first()
            return dict(result._mapping) if result else None
