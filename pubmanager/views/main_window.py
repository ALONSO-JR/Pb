import sys
import os
from PySide6.QtWidgets import QMainWindow, QWidget, QPushButton, QVBoxLayout, QTableWidgetItem, QMessageBox, QLabel, QLineEdit, QTableWidget, QGridLayout
from PySide6.QtUiTools import QUiLoader
from PySide6.QtCore import QFile, Qt
from ..config import UI_FILES_DIR
from ..controllers.ventas_controller import VentasController
from ..controllers.inventario_controller import InventarioController
from ..controllers.facturacion_controller import FacturacionController
from ..utils.helpers import format_currency

class BaseWindow(QWidget):
    """Clase base para cargar archivos .ui."""
    def __init__(self, ui_file_name, parent=None):
        super().__init__(parent)
        loader = QUiLoader()
        path = os.path.join(UI_FILES_DIR, ui_file_name)
        file = QFile(path)
        if not file.open(QFile.ReadOnly):
            print(f"Error: No se pudo abrir {path}")
            return
        # El loader retorna el widget root del .ui
        self.ui_content = loader.load(file, self)
        file.close()

        # Layout para contener el UI cargado
        layout = QVBoxLayout(self)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.addWidget(self.ui_content)

class POSWindow(BaseWindow):
    def __init__(self, parent=None):
        super().__init__("pos_window.ui", parent)
        self.ventas_ctrl = VentasController()
        self.inv_ctrl = InventarioController()
        self.cart = []

        # Encontrar widgets por nombre
        self.searchBar = self.ui_content.findChild(QLineEdit, "searchBar")
        self.btnPagar = self.ui_content.findChild(QPushButton, "btnPagar")
        self.btnLimpiar = self.ui_content.findChild(QPushButton, "btnLimpiar")
        self.categoriesGrid = self.ui_content.findChild(QGridLayout, "categoriesGrid")
        self.productsGrid = self.ui_content.findChild(QGridLayout, "productsGrid")
        self.cartTable = self.ui_content.findChild(QTableWidget, "cartTable")
        self.totalLabel = self.ui_content.findChild(QLabel, "totalLabel")

        # Conectar señales
        if self.searchBar: self.searchBar.returnPressed.connect(self.search_product)
        if self.btnPagar: self.btnPagar.clicked.connect(self.process_payment)
        if self.btnLimpiar: self.btnLimpiar.clicked.connect(self.clear_cart)

        self.load_categories()
        self.load_all_products()

    def load_categories(self):
        if not self.categoriesGrid: return
        cats = self.inv_ctrl.get_categories()
        for i, cat in enumerate(cats):
            btn = QPushButton(cat['name'])
            self.categoriesGrid.addWidget(btn, i // 4, i % 4)

    def load_all_products(self):
        if not self.productsGrid: return
        prods = self.inv_ctrl.get_all_products()
        for i, prod in enumerate(prods):
            btn = QPushButton(f"{prod['name']}\n{format_currency(prod['sell_price'])}")
            btn.setMinimumHeight(60)
            btn.clicked.connect(lambda checked=False, p=prod: self.add_to_cart(p))
            self.productsGrid.addWidget(btn, i // 4, i % 4)

    def search_product(self):
        term = self.searchBar.text()
        prods = self.inv_ctrl.get_all_products()
        found = [p for p in prods if term.lower() in p['name'].lower() or term == p['barcode']]
        if found:
            self.add_to_cart(found[0])
            self.searchBar.clear()

    def add_to_cart(self, product):
        for item in self.cart:
            if item['product_id'] == product['id']:
                item['quantity'] += 1
                self.update_cart_table()
                return

        self.cart.append({
            'product_id': product['id'],
            'name': product['name'],
            'price': product['sell_price'],
            'quantity': 1,
            'discount': 0
        })
        self.update_cart_table()

    def update_cart_table(self):
        if not self.cartTable: return
        self.cartTable.setRowCount(0)
        total = 0
        for i, item in enumerate(self.cart):
            self.cartTable.insertRow(i)
            self.cartTable.setItem(i, 0, QTableWidgetItem(item['name']))
            self.cartTable.setItem(i, 1, QTableWidgetItem(format_currency(item['price'])))
            self.cartTable.setItem(i, 2, QTableWidgetItem(str(item['quantity'])))
            subtotal = item['price'] * item['quantity']
            self.cartTable.setItem(i, 3, QTableWidgetItem(format_currency(subtotal)))
            total += subtotal

        if self.totalLabel: self.totalLabel.setText(f"TOTAL: {format_currency(total)}")

    def clear_cart(self):
        self.cart = []
        self.update_cart_table()

    def process_payment(self):
        if not self.cart:
            return

        total = sum(item['price'] * item['quantity'] for item in self.cart)

        sale_id = self.ventas_ctrl.create_sale(
            client_id=None,
            user_id=1,
            table_id=None,
            items=self.cart,
            total=total,
            payment_method="Efectivo",
            invoice_type="Boleta"
        )

        fact_ctrl = FacturacionController()
        folio = fact_ctrl.process_invoice(sale_id, "Boleta")

        print(f"Venta procesada con éxito. ID: {sale_id}, Folio: {folio}")
        self.clear_cart()

class InventoryWindow(BaseWindow):
    def __init__(self, parent=None):
        super().__init__("inventario_window.ui", parent)
        self.inv_ctrl = InventarioController()
        self.productsTable = self.ui_content.findChild(QTableWidget, "productsTable")
        self.load_products()

    def load_products(self):
        if not self.productsTable: return
        prods = self.inv_ctrl.get_all_products()
        self.productsTable.setRowCount(len(prods))
        for i, prod in enumerate(prods):
            self.productsTable.setItem(i, 0, QTableWidgetItem(str(prod['id'])))
            self.productsTable.setItem(i, 1, QTableWidgetItem(prod['barcode'] or ""))
            self.productsTable.setItem(i, 2, QTableWidgetItem(prod['name']))
            self.productsTable.setItem(i, 3, QTableWidgetItem(prod.get('category_name', '')))
            self.productsTable.setItem(i, 4, QTableWidgetItem(format_currency(prod['sell_price'])))
            self.productsTable.setItem(i, 5, QTableWidgetItem(str(prod['stock'])))

class TablesWindow(BaseWindow):
    def __init__(self, parent=None):
        super().__init__("mesas_window.ui", parent)

class ClientsWindow(BaseWindow):
    def __init__(self, parent=None):
        super().__init__("clientes_window.ui", parent)

class EmployeesWindow(BaseWindow):
    def __init__(self, parent=None):
        super().__init__("empleados_window.ui", parent)

class ReportsWindow(BaseWindow):
    def __init__(self, parent=None):
        super().__init__("reportes_window.ui", parent)

class ConfigWindow(BaseWindow):
    def __init__(self, parent=None):
        super().__init__("config_window.ui", parent)

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        loader = QUiLoader()
        path = os.path.join(UI_FILES_DIR, "main_window.ui")
        file = QFile(path)
        file.open(QFile.ReadOnly)
        self.ui_content = loader.load(file, self)
        file.close()
        self.setCentralWidget(self.ui_content)

        self.stackedWidget = self.ui_content.findChild(QWidget, "stackedWidget")
        self.btnPOS = self.ui_content.findChild(QPushButton, "btnPOS")
        self.btnInventario = self.ui_content.findChild(QPushButton, "btnInventario")
        self.btnMesas = self.ui_content.findChild(QPushButton, "btnMesas")
        self.btnClientes = self.ui_content.findChild(QPushButton, "btnClientes")
        self.btnEmpleados = self.ui_content.findChild(QPushButton, "btnEmpleados")
        self.btnReportes = self.ui_content.findChild(QPushButton, "btnReportes")
        self.btnConfig = self.ui_content.findChild(QPushButton, "btnConfig")

        self.pos_window = POSWindow()
        self.inv_window = InventoryWindow()
        self.tables_window = TablesWindow()
        self.clients_window = ClientsWindow()
        self.emps_window = EmployeesWindow()
        self.reps_window = ReportsWindow()
        self.conf_window = ConfigWindow()

        if self.stackedWidget:
            self.stackedWidget.addWidget(self.pos_window)
            self.stackedWidget.addWidget(self.inv_window)
            self.stackedWidget.addWidget(self.tables_window)
            self.stackedWidget.addWidget(self.clients_window)
            self.stackedWidget.addWidget(self.emps_window)
            self.stackedWidget.addWidget(self.reps_window)
            self.stackedWidget.addWidget(self.conf_window)

        if self.btnPOS: self.btnPOS.clicked.connect(lambda: self.stackedWidget.setCurrentWidget(self.pos_window))
        if self.btnInventario: self.btnInventario.clicked.connect(self.show_inventory)
        if self.btnMesas: self.btnMesas.clicked.connect(lambda: self.stackedWidget.setCurrentWidget(self.tables_window))
        if self.btnClientes: self.btnClientes.clicked.connect(lambda: self.stackedWidget.setCurrentWidget(self.clients_window))
        if self.btnEmpleados: self.btnEmpleados.clicked.connect(lambda: self.stackedWidget.setCurrentWidget(self.emps_window))
        if self.btnReportes: self.btnReportes.clicked.connect(lambda: self.stackedWidget.setCurrentWidget(self.reps_window))
        if self.btnConfig: self.btnConfig.clicked.connect(lambda: self.stackedWidget.setCurrentWidget(self.conf_window))

    def show_inventory(self):
        self.inv_window.load_products()
        if self.stackedWidget: self.stackedWidget.setCurrentWidget(self.inv_window)
