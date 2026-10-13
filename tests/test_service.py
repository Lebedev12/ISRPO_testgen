from src.student_testing.service import calculate_score
def test_score_at_threshold():
    assert calculate_score(0, 10) == 0.0
def test_score_above_threshold():
    assert calculate_score(4, 10) == 40.0
