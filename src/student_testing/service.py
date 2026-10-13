def calculate_score(correct_answers, total_questions):
    percentage = correct_answers / total_questions
    if correct_answers > total_questions:
        return "Ошибка в заполнении данных, правильных ответов не может быть больше количества вопросов"
    else:
        if correct_answers == total_questions:
            return 100
        else:
            return percentage * 100