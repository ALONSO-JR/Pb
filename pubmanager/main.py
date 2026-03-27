import sys
import os
from PySide6.QtWidgets import QApplication
from pubmanager.views.main_window import MainWindow
from pubmanager.database import init_db
from pubmanager.models import metadata
from pubmanager.config import STYLES_PATH

def main():
    # Inicializar la aplicación Qt
    app = QApplication(sys.argv)

    # Inicializar la base de datos
    init_db(metadata)

    # Cargar estilos CSS
    if os.path.exists(STYLES_PATH):
        with open(STYLES_PATH, "r") as f:
            app.setStyleSheet(f.read())

    # Crear y mostrar la ventana principal
    window = MainWindow()
    window.show()

    # Ejecutar el bucle de eventos
    sys.exit(app.exec())

if __name__ == "__main__":
    main()
