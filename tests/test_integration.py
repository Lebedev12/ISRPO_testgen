import pytest
from student_testing.application import finish_test


@pytest.mark.parametrize(
    "selected_answers, correct_answers, options_counts, expected_success, expected_correct, expected_score",
    [
        # Все ответы правильные
        ([1, 2], [1, 2], [4, 4], True, 2, 100),

        # Половина ответов правильная
        ([1, 2], [1, 3], [4, 4], True, 1, 50),

        # Все ответы неправильные
        ([1, 1], [2, 2], [4, 4], True, 0, 0),

        # Недопустимый номер ответа (меньше 1)
        ([0], [1], [4], False, 0, 0),

        # Недопустимый номер ответа (больше количества вариантов)
        ([5], [1], [4], False, 0, 0),

        # Списки разной длины
        ([1, 2], [1], [4, 4], False, 0, 0),

        # Пустые списки
        ([], [], [], False, 0, 0),

        # Разное количество вариантов ответа в вопросах
        ([1, 3, 2], [1, 2, 2], [2, 4, 3], True, 2, 66.67),
    ]
)
def test_integration(
    selected_answers,
    correct_answers,
    options_counts,
    expected_success,
    expected_correct,
    expected_score
):
    result = finish_test(
        selected_answers,
        correct_answers,
        options_counts
    )

    assert result["success"] is expected_success

    if expected_success:
        assert result["correct_answers"] == expected_correct

        assert result["total_questions"] == len(correct_answers)

        assert result["score"] == expected_score