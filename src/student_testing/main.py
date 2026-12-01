from .scoring import calculate_score
from .application import finish_test

def main():

    correct_answers = 2
    total_questions = 4
    percent = calculate_score(correct_answers, total_questions)
    print(f"Количество правильных ответов: {correct_answers}")
    print(f"Количество вопросов: {total_questions}")
    print(f"Процент правильных ответов: {percent}%")

    selected_answers = [1,2,3,4]
    correct_answers = [1,2,1,3]
    options_counts = [2,4,4,4]

    print(finish_test(selected_answers, correct_answers, options_counts))

if __name__ == "__main__":
    main()
