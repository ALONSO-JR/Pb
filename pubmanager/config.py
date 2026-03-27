import os

# Configuración básica
APP_NAME = "PubManager Chile"
VERSION = "1.0.0"

# Directorios
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DB_NAME = "pubmanager.db"
DB_PATH = os.path.join(BASE_DIR, DB_NAME)

# SII Config (Placeholder for real settings)
SII_ENVIRONMENT = "test"  # 'test' or 'production'

# Estilos
STYLES_PATH = os.path.join(BASE_DIR, "resources", "styles.css")
UI_FILES_DIR = os.path.join(BASE_DIR, "views", "ui_files")

# Roles de usuario
ROLES = ["Administrador", "Cajero", "Garzón", "Bodeguero"]
