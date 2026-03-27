# PubManager Chile

Aplicación de escritorio moderna para la gestión integral de pubs en Chile, incluyendo facturación electrónica SII, control de inventario, gestión de mesas y punto de venta rápido.

## Requisitos

- Python 3.10 o superior
- PySide6 (Qt6)
- SQLite (incluido por defecto)
- Dependencias listadas en `requirements.txt`

## Instalación

1. Clonar el repositorio.
2. Crear un entorno virtual:
   ```bash
   python -m venv venv
   source venv/bin/activate  # En Windows: venv\Scripts\activate
   ```
3. Instalar dependencias:
   ```bash
   pip install PySide6 SQLAlchemy reportlab openpyxl sii python-escpos
   ```

## Ejecución

Para iniciar la aplicación:
```bash
python -m pubmanager.main
```

## Estructura del Proyecto

- `pubmanager/main.py`: Punto de entrada.
- `pubmanager/models.py`: Definición de tablas de la base de datos.
- `pubmanager/controllers/`: Lógica de negocio por módulo.
- `pubmanager/views/`: Interfaz de usuario y archivos `.ui`.
- `pubmanager/utils/`: Funciones de apoyo (SII, Impresión, Validaciones).

## Facturación Electrónica

Para habilitar la facturación con el SII:
1. Ir al módulo de Configuración.
2. Cargar el certificado digital (.pfx).
3. Ingresar el RUT de la empresa y la razón social.
4. Solicitar folios (CAF) a través de la interfaz.

## Licencia

Este proyecto es propiedad de PubManager Chile.
