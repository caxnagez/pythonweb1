import sys
from PyQt6.QtWidgets import QApplication, QMainWindow, QWidget, QVBoxLayout, QCheckBox, QSpinBox, QPlainTextEdit, QLabel

class RestaurantOrderApp(QMainWindow):
    def __init__(self):
        super().__init__()
        self.initialize_application()

    def initialize_application(self):
        self.configure_window_properties()
        self.create_central_widget()
        self.initialize_menu_items()
        self.create_dish_selection_widgets()
        self.create_bill_display()

    def configure_window_properties(self):
        self.setGeometry(300, 300, 500, 500)
        self.setWindowTitle('Restaurant')

    def create_central_widget(self):
        self.central_widget = QWidget()
        self.setCentralWidget(self.central_widget)
        self.main_layout = QVBoxLayout(self.central_widget)

    def initialize_menu_items(self):
        self.menu_items = [
            ("Mashed potatoes", 500),
            ("Carpacho from salmon", 600),
            ("Broken cucumbers", 150),
            ("Lettuce tomatoes with cucumbers and onions", 321),
            (" A Large Soda", 59),
            ("Pelmeshki", 350),
            ("Hard candy Kis-Kis", 1)
        ]
        self.dish_components = []

    def create_dish_selection_widgets(self):
        for dish_name, dish_price in self.menu_items:
            self.add_dish_widget(dish_name, dish_price)

    def add_dish_widget(self, name, price):
        dish_container = QVBoxLayout()
        dish_checkbox = QCheckBox(f"{name} - {price} rub.")
        dish_checkbox.stateChanged.connect(self.calculate_order_total)
        quantity_selector = QSpinBox()
        quantity_selector.setRange(0, 50)
        quantity_selector.valueChanged.connect(self.calculate_order_total)
        dish_checkbox.quantity_selector = quantity_selector
        quantity_selector.dish_checkbox = dish_checkbox
        dish_container.addWidget(dish_checkbox)
        dish_container.addWidget(quantity_selector)
        self.main_layout.addLayout(dish_container)
        self.dish_components.append((dish_checkbox, quantity_selector, price))

    def create_bill_display(self):
        self.main_layout.addWidget(QLabel("Bill:"))
        self.order_display = QPlainTextEdit()
        self.order_display.setReadOnly(True)
        self.main_layout.addWidget(self.order_display)

    def calculate_order_total(self):
        order_summary = "You ordered:\n\n"
        overall_total = 0
        for checkbox, spinbox, price in self.dish_components:
            if checkbox.isChecked():
                item_quantity = spinbox.value()
                if item_quantity == 0:
                    spinbox.setValue(1)
                    item_quantity = 1
                item_total = price * item_quantity
                dish_name = checkbox.text().split(" - ")[0]
                order_summary += f"{dish_name} x {item_quantity}: {item_total} rub.\n"
                overall_total += item_total
        order_summary += f"\nTotal: {overall_total} rub."
        self.order_display.setPlainText(order_summary)

if __name__ == '__main__':
    application = QApplication(sys.argv)
    window_instance = RestaurantOrderApp()
    window_instance.show()
    sys.exit(application.exec())