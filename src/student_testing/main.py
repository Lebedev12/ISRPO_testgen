from student_testing.service import calculate_score
def main():
    correct_answers = 4
    total_questions = 5
    percent = calculate_score(correct_answers, total_questions)
    print(f"Количество правильных ответов: {correct_answers}")
    print(f"Количество вопросов: {total_questions}")
    print(f"Процент правильных ответов: {percent}%")
if __name__ == "__main__":
    main()
