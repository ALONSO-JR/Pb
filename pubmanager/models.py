from sqlalchemy import (
    MetaData, Table, Column, Integer, String, Float, DateTime, Boolean, ForeignKey, Text, Date
)
import datetime

metadata = MetaData()

# Empresa
company = Table(
    'company', metadata,
    Column('id', Integer, primary_key=True),
    Column('rut', String(12), nullable=False),
    Column('razon_social', String(100), nullable=False),
    Column('giro', String(200)),
    Column('direccion', String(200)),
    Column('comuna', String(100)),
    Column('patente_municipal', String(50)),
    Column('digital_cert_path', String(255)),
    Column('digital_cert_pass', String(100)),
    Column('alcohol_sale_end_time', String(5)) # HH:MM
)

# Usuarios / Empleados
users = Table(
    'users', metadata,
    Column('id', Integer, primary_key=True),
    Column('username', String(50), unique=True, nullable=False),
    Column('password', String(100), nullable=False),
    Column('fullname', String(100)),
    Column('role', String(20), nullable=False), # Admin, Cajero, Garzón, Bodeguero
    Column('is_active', Boolean, default=True),
    Column('commission_rate', Float, default=0.0)
)

# Categorías
categories = Table(
    'categories', metadata,
    Column('id', Integer, primary_key=True),
    Column('name', String(50), nullable=False)
)

# Productos
products = Table(
    'products', metadata,
    Column('id', Integer, primary_key=True),
    Column('barcode', String(50), unique=True),
    Column('name', String(100), nullable=False),
    Column('category_id', Integer, ForeignKey('categories.id')),
    Column('sell_price', Float, nullable=False),
    Column('cost_price', Float, default=0.0),
    Column('stock', Float, default=0.0),
    Column('min_stock', Float, default=0.0),
    Column('unit', String(20), default='Unidad'), # Unidad, Litro, etc.
    Column('expiry_date', Date)
)

# Recetas (para tragos/platos)
recipes = Table(
    'recipes', metadata,
    Column('id', Integer, primary_key=True),
    Column('product_id', Integer, ForeignKey('products.id')), # El producto final (ej. Pisco Sour)
    Column('ingredient_id', Integer, ForeignKey('products.id')), # El ingrediente (ej. Pisco)
    Column('quantity', Float, nullable=False)
)

# Mesas
tables = Table(
    'tables', metadata,
    Column('id', Integer, primary_key=True),
    Column('number', Integer, unique=True, nullable=False),
    Column('status', String(20), default='Libre'), # Libre, Ocupada, Reservada
    Column('capacity', Integer, default=4)
)

# Clientes
clients = Table(
    'clients', metadata,
    Column('id', Integer, primary_key=True),
    Column('rut', String(12), unique=True),
    Column('name', String(100)),
    Column('email', String(100)),
    Column('phone', String(20)),
    Column('birth_date', Date),
    Column('loyalty_points', Integer, default=0)
)

# Ventas
sales = Table(
    'sales', metadata,
    Column('id', Integer, primary_key=True),
    Column('date', DateTime, default=datetime.datetime.now),
    Column('client_id', Integer, ForeignKey('clients.id')),
    Column('user_id', Integer, ForeignKey('users.id')), # Garzón o Cajero
    Column('table_id', Integer, ForeignKey('tables.id')),
    Column('total', Float, nullable=False),
    Column('tip', Float, default=0.0),
    Column('payment_method', String(20)), # Efectivo, Tarjeta, etc.
    Column('status', String(20), default='Pagada'), # Pendiente, Pagada, Anulada
    Column('invoice_type', String(20)), # Boleta, Factura, Ninguno
    Column('invoice_number', Integer)
)

# Detalle de Ventas
sale_details = Table(
    'sale_details', metadata,
    Column('id', Integer, primary_key=True),
    Column('sale_id', Integer, ForeignKey('sales.id')),
    Column('product_id', Integer, ForeignKey('products.id')),
    Column('quantity', Float, nullable=False),
    Column('price', Float, nullable=False), # Precio al momento de la venta
    Column('discount', Float, default=0.0)
)

# Compras (Inventario)
purchases = Table(
    'purchases', metadata,
    Column('id', Integer, primary_key=True),
    Column('date', DateTime, default=datetime.datetime.now),
    Column('provider', String(100)),
    Column('total', Float)
)

# Registro de Asistencia
attendance = Table(
    'attendance', metadata,
    Column('id', Integer, primary_key=True),
    Column('user_id', Integer, ForeignKey('users.id')),
    Column('check_in', DateTime, default=datetime.datetime.now),
    Column('check_out', DateTime)
)

# Caja (Apertura y Cierre)
cash_box = Table(
    'cash_box', metadata,
    Column('id', Integer, primary_key=True),
    Column('opening_date', DateTime, default=datetime.datetime.now),
    Column('closing_date', DateTime),
    Column('initial_amount', Float, default=0.0),
    Column('final_amount', Float),
    Column('status', String(20), default='Abierta'), # Abierta, Cerrada
    Column('user_id', Integer, ForeignKey('users.id'))
)
