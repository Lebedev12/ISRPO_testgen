from PySide6.QtWidgets import QMainWindow

from student_testing.ui_main_window import Ui_MainWindow
from student_testing.service import TestService


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()

        self.ui = Ui_MainWindow()
        self.ui.setupUi(self)

        self.service = TestService()

        self.ui.pushButton_check.clicked.connect(self.check_answer)

        self.service.result_ready.connect(self.show_result)

    def check_answer(self):
        student_name = self.ui.lineEdit_name.text()

        if self.ui.radioButton_if.isChecked():
            selected_answer = "if"

        elif self.ui.radioButton_for.isChecked():
            selected_answer = "for"

        elif self.ui.radioButton_def.isChecked():
            selected_answer = "def"

        else:
            selected_answer = ""

        self.service.check_answer(student_name, selected_answer)

    def show_result(self, result):
        self.ui.label_result.setText(result)