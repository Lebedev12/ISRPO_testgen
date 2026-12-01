from student_testing.application import finish_test, selected_answers
import pytest
@pytest.mark.parametrize(
    "selected_answers, correct_answers, option_counts, success, score",
    [
        ([1, 2], [1, 2], [4,4], True,  100),
        ([1, 2], [1, 3], [4,4],  True,  50),
        ([1,1], [2,2], [4,4],  True,  0),
        ([0], [1], [4],  False,  0),
        ([5], [1], [4],  False,  0),
        ([1,2], [1], [4,4], False, 0),
        ([], [], [], False, 0),
        ([2], [2], [4], True, 100),
    ]
)
def test_successful_testing(selected_answers, correct_answers, option_counts, success, score):
    result = finish_test(selected_answers, correct_answers, option_counts)

    assert result["success"] is success
    if success:
        assert result["score"] == score


