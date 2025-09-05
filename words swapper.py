import sys
from PyQt6.QtWidgets import QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout, QLineEdit, QPushButton
from PyQt6.QtCore import Qt

class WordTransferApp(QMainWindow):
    def __init__(self):
        super().__init__()
        self.is_forward = True
        self.initUI()

    def initUI(self):
        # мид виджет
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        layout = QVBoxLayout(central_widget)
        # прля ввода
        self.first_field = QLineEdit()
        self.second_field = QLineEdit()
        self.second_field.setReadOnly(True)
        # кнопка
        self.transfer_button = QPushButton("→")
        self.transfer_button.clicked.connect(self.transfer_text)
        fields_layout = QHBoxLayout()
        fields_layout.addWidget(self.first_field)
        fields_layout.addWidget(self.transfer_button)
        fields_layout.addWidget(self.second_field)
        layout.addLayout(fields_layout)
        # окно
        self.setWindowTitle("swapper")
        self.setGeometry(300, 300, 600, 100)
        
    def transfer_text(self):
        if self.is_forward: # Перенос 1->2
            text = self.first_field.text()
            self.second_field.setText(text)
            self.first_field.clear()
            self.transfer_button.setText("←")
        else: # Перенос 2->1
            text = self.second_field.text()
            self.first_field.setText(text)
            self.second_field.clear()
            self.transfer_button.setText("→")
        self.is_forward = not self.is_forward
        
if __name__ == '__main__':
    app = QApplication(sys.argv)
    ex = WordTransferApp()
    ex.show()
    sys.exit(app.exec())