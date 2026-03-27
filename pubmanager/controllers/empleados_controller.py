from sqlalchemy import select, insert, update, delete
from ..database import engine
from ..models import users, attendance
import datetime

class EmpleadosController:
    def __init__(self):
        self.engine = engine

    def get_all_users(self):
        with self.engine.connect() as conn:
            stmt = select(users)
            result = conn.execute(stmt).fetchall()
            return [dict(row._mapping) for row in result]

    def add_user(self, username, password, fullname, role, commission_rate=0.0):
        with self.engine.connect() as conn:
            stmt = insert(users).values(
                username=username,
                password=password,
                fullname=fullname,
                role=role,
                commission_rate=commission_rate,
                is_active=True
            )
            conn.execute(stmt)
            conn.commit()
            return True

    def authenticate(self, username, password):
        with self.engine.connect() as conn:
            stmt = select(users).where(users.c.username == username, users.c.password == password, users.c.is_active == True)
            result = conn.execute(stmt).first()
            return dict(result._mapping) if result else None

    def register_check_in(self, user_id):
        with self.engine.connect() as conn:
            stmt = insert(attendance).values(user_id=user_id, check_in=datetime.datetime.now())
            conn.execute(stmt)
            conn.commit()
            return True

    def register_check_out(self, user_id):
        with self.engine.connect() as conn:
            # Buscar el último check_in sin check_out
            stmt_find = select(attendance).where(attendance.c.user_id == user_id, attendance.c.check_out == None).order_by(attendance.c.check_in.desc())
            result = conn.execute(stmt_find).first()
            if result:
                stmt_update = update(attendance).where(attendance.c.id == result.id).values(check_out=datetime.datetime.now())
                conn.execute(stmt_update)
                conn.commit()
                return True
        return False
