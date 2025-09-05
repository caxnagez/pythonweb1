import sys
from PyQt6.QtWidgets import QApplication, QMainWindow, QWidget, QPushButton, QLineEdit, QCheckBox, QGridLayout, QLabel

class VisibilityControlWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.click_count = 0
        self.initUI()

    def initUI(self):
        self.setGeometry(300, 300, 600, 250)
        self.setWindowTitle('Widgets with Click Counter')
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        grid = QGridLayout(central_widget)
        
        # виджеты
        self.label = QLabel("Hello world")
        self.line_edit = QLineEdit("I am a bip-pop-bla-bla")
        self.button = QPushButton("Tap here and receive free money")
        self.counter_label = QLabel("Tap a bottom!!!")
        
        self.widgets = [
            self.label,
            self.line_edit,
            self.button,
            self.counter_label
        ]
        
        # обработка кнопки
        self.button.clicked.connect(self.increment_counter)
        
        # чекбоксы
        for i, widget in enumerate(self.widgets):
            checkbox = QCheckBox(f"widget {i + 1} visible")
            checkbox.setChecked(True)
            checkbox.stateChanged.connect(self.toggle_visibility)
            checkbox.setProperty("linked_widget", widget) # ссылка на виджет
            grid.addWidget(checkbox, i, 0)
            grid.addWidget(widget, i, 1)

    def toggle_visibility(self, state):
        checkbox = self.sender()
        widget = checkbox.property("linked_widget")
        if widget:
            widget.setVisible(checkbox.isChecked())

    def increment_counter(self):
        self.click_count += 1
        self.counter_label.setText(f"Haha, its a trap! Trapped: {self.click_count}")
        
if __name__ == '__main__':
    app = QApplication(sys.argv)
    ex = VisibilityControlWindow()
    ex.show()
    sys.exit(app.exec())