from sqlalchemy import create_engine
from .config import DB_PATH

# Motor de base de datos (SQLite)
DATABASE_URL = f"sqlite:///{DB_PATH}"
engine = create_engine(DATABASE_URL, echo=False)

def init_db(metadata):
    """Inicializa la base de datos creando todas las tablas."""
    metadata.create_all(engine)

def get_connection():
    """Retorna una conexión activa al motor."""
    return engine.connect()
