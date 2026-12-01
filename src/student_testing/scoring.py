def calculate_score(correct_answers, total_questions):
            if correct_answers <= 0 or total_questions <= 0 or correct_answers > total_questions:
                return 0
            elif correct_answers == total_questions:
                return 100
            percentage = (correct_answers / total_questions) * 100
            return percentage

