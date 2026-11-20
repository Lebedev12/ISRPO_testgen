import pytest
from student_testing.scoring import calculate_score

@pytest.mark.parametrize(
    "correct_answers, total_questions, expected",
    [
        (0, 10, 0.0),
        (10, 10, 100.0),
        (3, 10, 30.0),
        (11, 10, 0),
        (-1, 10, 0)
    ]
)
def test_score_at_threshold(correct_answers, total_questions, expected):
    assert calculate_score(correct_answers, total_questions) == expected
