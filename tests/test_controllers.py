import pytest
import os
from pubmanager.database import engine, init_db
from pubmanager.models import metadata
from pubmanager.controllers.inventario_controller import InventarioController
from pubmanager.controllers.clientes_controller import ClientesController

@pytest.fixture(scope="module")
def setup_db():
    init_db(metadata)
    yield
    if os.path.exists("pubmanager.db"):
        pass # Dejar para depuración o borrar después

def test_add_category(setup_db):
    inv = InventarioController()
    assert inv.add_category("Comida") is True
    cats = inv.get_categories()
    assert any(c['name'] == "Comida" for c in cats)

def test_add_client(setup_db):
    cli = ClientesController()
    # RUT ficticio válido
    assert cli.add_client(rut="12.345.678-9", name="Juan Perez") is True
    client = cli.get_client_by_rut("12.345.678-9")
    assert client['name'] == "Juan Perez"

def test_stock_alerts(setup_db):
    inv = InventarioController()
    # Agregar producto con stock bajo
    cats = inv.get_categories()
    cat_id = cats[0]['id']
    inv.add_product(barcode="111", name="Bajo Stock", category_id=cat_id, sell_price=100, stock=2, min_stock=5)
    alerts = inv.get_low_stock_alerts()
    assert any(a['barcode'] == "111" for a in alerts)
