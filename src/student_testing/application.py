from student_testing.answer_validation import is_valid_option
from student_testing.scoring import calculate_score

selected_answers = [1]
correct_answers = [1]
options_counts = [2]

def finish_test(selected_answers, correct_answers, options_counts, selected_answers_count=0):
    if len(selected_answers) != len(correct_answers) or len(selected_answers) != len(options_counts):
        return {
    "success": False,
    "message": f"lists different sizes"
}
    elif len(selected_answers) == 0 or len(correct_answers) == 0 or len(options_counts) == 0 :
        return {
    "success": False,
    "message": f"empty test"
}
    for selected, correct, options in zip(selected_answers, correct_answers, options_counts):
        if is_valid_option(selected, options):
            if selected == correct:
                selected_answers_count += 1
        else:
            return {
    "success": False,
    "message": f"{selected} not in {options} options"

}

    total_score = calculate_score(selected_answers_count, len(correct_answers))
    return {
    "success": True,
    "correct_answers": selected_answers_count,
    "total_questions": len(options_counts),
    "score": round(total_score, 2)
    }









