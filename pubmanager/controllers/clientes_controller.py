from sqlalchemy import select, insert, update
from ..database import engine
from ..models import clients

class ClientesController:
    def __init__(self):
        self.engine = engine

    def get_all_clients(self):
        with self.engine.connect() as conn:
            stmt = select(clients)
            result = conn.execute(stmt).fetchall()
            return [dict(row._mapping) for row in result]

    def add_client(self, rut, name, email=None, phone=None, birth_date=None):
        with self.engine.connect() as conn:
            stmt = insert(clients).values(
                rut=rut,
                name=name,
                email=email,
                phone=phone,
                birth_date=birth_date,
                loyalty_points=0
            )
            conn.execute(stmt)
            conn.commit()
            return True

    def get_client_by_rut(self, rut):
        with self.engine.connect() as conn:
            stmt = select(clients).where(clients.c.rut == rut)
            result = conn.execute(stmt).first()
            return dict(result._mapping) if result else None

    def update_loyalty_points(self, client_id, points):
        with self.engine.connect() as conn:
            stmt = update(clients).where(clients.c.id == client_id).values(loyalty_points=clients.c.loyalty_points + points)
            conn.execute(stmt)
            conn.commit()
            return True
