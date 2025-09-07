import sys
from PyQt6.QtCore import Qt
from PyQt6.QtWidgets import QApplication, QMainWindow, QWidget, QVBoxLayout, QPushButton, QLineEdit, QGridLayout


class CalculatorApp(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setup_ui()
        self.reset_state()

    def setup_ui(self):
        self.setGeometry(300, 300, 300, 400)
        self.setWindowTitle('Calculator')
        
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        
        main_layout = QVBoxLayout(central_widget)
        self.create_display(main_layout)
        self.create_buttons(main_layout)

    def create_display(self, layout):
        self.display = QLineEdit()
        self.display.setReadOnly(False)
        layout.addWidget(self.display)

    def create_buttons(self, layout):
        grid = QGridLayout()
        layout.addLayout(grid)
        buttons = [
            '7', '8', '9', '/',
            '4', '5', '6', '*',
            '1', '2', '3', '-',
            '0', '.', '=', '+',
            'C', '±'
        ]
        positions = [(i, j) for i in range(5) for j in range(4)]
        for pos, text in zip(positions, buttons):
            button = QPushButton(text)
            button.clicked.connect(lambda checked, t=text: self.handle_button_click(t))
            grid.addWidget(button, pos[0], pos[1])

    def reset_state(self):
        self.current_input = ""
        self.waiting_for_operand = True
        self.display.setText("0")

    def handle_button_click(self, text):
        if text in '0123456789':
            self.handle_digit_click(text)
        elif text == '.':
            self.handle_decimal_click()
        elif text == '±':
            self.handle_sign_change()
        elif text in '+-*/':
            self.handle_operator_click(text)
        elif text == '=':
            self.handle_equal_click()
        elif text == 'C':
            self.reset_state()

    def handle_digit_click(self, digit):
        if self.waiting_for_operand:
            self.display.clear()
            self.waiting_for_operand = False
        self.display.setText(self.display.text() + digit)

    def handle_decimal_click(self):
        if self.waiting_for_operand:
            self.display.setText('0')
            self.waiting_for_operand = False
        if '.' not in self.display.text():
            self.display.setText(self.display.text() + '.')

    def handle_sign_change(self):
        current = self.display.text()
        if current.startswith('-'):
            self.display.setText(current[1:])
        else:
            self.display.setText('-' + current)

    def handle_operator_click(self, operator):
        if not self.waiting_for_operand:
            try:
                result = str(eval(self.display.text()))
                self.display.setText(result)
            except ZeroDivisionError:
                self.display.setText("Ошибка: деление на ноль")
                self.waiting_for_operand = True
            except:
                self.display.setText("Ошибка")
                return
        self.display.setText(self.display.text() + operator)
        self.waiting_for_operand = False

    def handle_equal_click(self):
        try:
            result = str(eval(self.display.text()))
            self.display.setText(result)
            self.waiting_for_operand = True
        except ZeroDivisionError:
            self.display.setText("Ошибка: деление на ноль")
            self.waiting_for_operand = True
        except:
            self.display.setText("Ошибка")
            self.waiting_for_operand = True

if __name__ == '__main__':
    app = QApplication(sys.argv)
    calculator = CalculatorApp()
    calculator.show()
    sys.exit(app.exec())