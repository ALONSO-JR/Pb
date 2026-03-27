from sqlalchemy import select, insert, update, delete
from ..database import engine
from ..models import products, categories
import datetime

class InventarioController:
    def __init__(self, conn=None):
        self.engine = engine
        self._conn = conn

    def _get_conn(self):
        return self._conn if self._conn else self.engine.connect()

    def get_all_products(self):
        with self._get_conn() as conn:
            stmt = select(products, categories.c.name.label('category_name')).select_from(
                products.join(categories, products.c.category_id == categories.c.id, isouter=True)
            )
            result = conn.execute(stmt).fetchall()
            return [dict(row._mapping) for row in result]

    def add_product(self, barcode, name, category_id, sell_price, cost_price=0.0, stock=0.0, min_stock=0.0, unit='Unidad', expiry_date=None):
        with self._get_conn() as conn:
            stmt = insert(products).values(
                barcode=barcode,
                name=name,
                category_id=category_id,
                sell_price=sell_price,
                cost_price=cost_price,
                stock=stock,
                min_stock=min_stock,
                unit=unit,
                expiry_date=expiry_date
            )
            conn.execute(stmt)
            if not self._conn:
                conn.commit()
            return True

    def update_stock(self, product_id, quantity, operation='add', conn=None):
        active_conn = conn if conn else self._get_conn()

        if operation == 'add':
            stmt = update(products).where(products.c.id == product_id).values(stock=products.c.stock + quantity)
        elif operation == 'subtract':
            stmt = update(products).where(products.c.id == product_id).values(stock=products.c.stock - quantity)

        active_conn.execute(stmt)
        if not self._conn and not conn:
            active_conn.commit()
        return True

    def get_categories(self):
        with self._get_conn() as conn:
            stmt = select(categories)
            result = conn.execute(stmt).fetchall()
            return [dict(row._mapping) for row in result]

    def add_category(self, name):
        with self._get_conn() as conn:
            stmt = insert(categories).values(name=name)
            conn.execute(stmt)
            if not self._conn:
                conn.commit()
            return True

    def get_low_stock_alerts(self):
        with self._get_conn() as conn:
            stmt = select(products).where(products.c.stock <= products.c.min_stock)
            result = conn.execute(stmt).fetchall()
            return [dict(row._mapping) for row in result]
