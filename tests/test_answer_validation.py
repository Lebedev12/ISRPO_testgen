import pytest
from student_testing.answer_validation import is_valid_option

@pytest.mark.parametrize(
    "option_number, option_count, expected",
    [
        (1, 4, True),
        (2, 4, True),
        (4, 4, True),
        (0, 4, False),
        (5, 4, False),
        (1, 0, False),
    ]
)
def test_answer_validation(option_number, option_count, expected):
    assert is_valid_option(option_number,option_count) == expected


