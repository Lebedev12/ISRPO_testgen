from PySide6.QtCore import QObject, Signal


class TestService(QObject):
    result_ready = Signal(str)

    def check_answer(self, student_name, selected_answer):
        student_name = student_name.strip()

        if not student_name:
            result = "Введите имя студента!"

        elif not selected_answer:
            result = "Выберите вариант ответа!"

        elif selected_answer == "if":
            result = f"{student_name}, правильный ответ!"

        else:
            result = f"{student_name}, ответ неправильный!"

        self.result_ready.emit(result)