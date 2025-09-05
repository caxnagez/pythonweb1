import sys
from PyQt6.QtWidgets import QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout, QLineEdit, QPushButton, QLabel, QMessageBox
from PyQt6.QtCore import Qt


class CalculatorApp(QMainWindow):
    def __init__(self):
        super().__init__()
        self.initUI()

    def initUI(self):
        # Создание центрального виджета и основного макета
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        layout = QVBoxLayout(central_widget)
        # Заголовок
        title_label = QLabel("Eval")
        title_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        title_label.setStyleSheet("font-size: 16px; font-weight: bold; margin: 10px;")
        layout.addWidget(title_label)
        # Поле для ввода выражения
        input_layout = QHBoxLayout()
        input_label = QLabel("Введите корректное выражение")
        self.expression_input = QLineEdit()
        self.expression_input.setPlaceholderText("Например: 1 + 2 * 3")
        input_layout.addWidget(input_label)
        input_layout.addWidget(self.expression_input)
        layout.addLayout(input_layout)
        # Кнопка вычисления
        self.calculate_button = QPushButton("Вычислить")
        self.calculate_button.clicked.connect(self.calculate_expression)
        self.calculate_button.setStyleSheet("font-size: 14px; padding: 5px;")
        layout.addWidget(self.calculate_button)

        # Поле для вывода результата
        result_layout = QHBoxLayout()
        result_label = QLabel("Результат:")
        self.result_output = QLineEdit()
        self.result_output.setReadOnly(True)  # Только для чтения
        result_layout.addWidget(result_label)
        result_layout.addWidget(self.result_output)
        layout.addLayout(result_layout)
        self.setWindowTitle("Eval")
        self.setGeometry(300, 300, 500, 150)

    def calculate_expression(self):
        expression = self.expression_input.text().strip()
        if not expression:
            QMessageBox.warning(self, "Ошибка", "Введите выражение для вычисления")
            return
        try:
            result = eval(expression)
            self.result_output.setText(str(result))
        except Exception as e:
            QMessageBox.critical(self, "Ошибка вычисления", f"Не удалось вычислить выражение: {str(e)}")
            
if __name__ == '__main__':
    app = QApplication(sys.argv)
    calculator = CalculatorApp()
    calculator.show()
    sys.exit(app.exec())