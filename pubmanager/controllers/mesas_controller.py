from sqlalchemy import select, insert, update
from ..database import engine
from ..models import tables

class MesasController:
    def __init__(self):
        self.engine = engine

    def get_all_tables(self):
        with self.engine.connect() as conn:
            stmt = select(tables)
            result = conn.execute(stmt).fetchall()
            return [dict(row._mapping) for row in result]

    def add_table(self, number, capacity=4):
        with self.engine.connect() as conn:
            stmt = insert(tables).values(number=number, capacity=capacity, status='Libre')
            conn.execute(stmt)
            conn.commit()
            return True

    def update_table_status(self, table_id, status):
        # status: Libre, Ocupada, Reservada
        with self.engine.connect() as conn:
            stmt = update(tables).where(tables.c.id == table_id).values(status=status)
            conn.execute(stmt)
            conn.commit()
            return True

    def get_table_by_id(self, table_id):
        with self.engine.connect() as conn:
            stmt = select(tables).where(tables.c.id == table_id)
            result = conn.execute(stmt).first()
            return dict(result._mapping) if result else None
