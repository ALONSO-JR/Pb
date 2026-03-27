from sqlalchemy import select, func
from ..database import engine
from ..models import sales, sale_details, products
import datetime

class ReportesController:
    def __init__(self):
        self.engine = engine

    def get_sales_summary(self, start_date, end_date):
        """Total de ventas y total recaudado por periodo."""
        with self.engine.connect() as conn:
            stmt = select(
                func.count(sales.c.id).label('total_sales'),
                func.sum(sales.c.total).label('total_revenue')
            ).where(sales.c.date.between(start_date, end_date))
            result = conn.execute(stmt).first()
            return dict(result._mapping) if result else {"total_sales": 0, "total_revenue": 0}

    def get_top_selling_products(self, limit=10):
        """Ranking de productos más vendidos."""
        with self.engine.connect() as conn:
            stmt = select(
                products.c.name,
                func.sum(sale_details.c.quantity).label('total_qty')
            ).select_from(
                sale_details.join(products, sale_details.c.product_id == products.c.id)
            ).group_by(products.c.name).order_by(func.sum(sale_details.c.quantity).desc()).limit(limit)

            result = conn.execute(stmt).fetchall()
            return [dict(row._mapping) for row in result]

    def get_inventory_value(self):
        """Valor total del inventario (costo y venta)."""
        with self.engine.connect() as conn:
            stmt = select(
                func.sum(products.c.stock * products.c.cost_price).label('total_cost'),
                func.sum(products.c.stock * products.c.sell_price).label('total_sell')
            )
            result = conn.execute(stmt).first()
            return dict(result._mapping) if result else {"total_cost": 0, "total_sell": 0}
