from student_testing.service import calculate_score
def test_score_at_threshold():
    assert calculate_score(0, 10) == 0.0
def test_score_above_threshold():
    assert calculate_score(10, 10) == 100.0
def test_score_above_threshold1():
    assert calculate_score(3, 10) == 30.0

def test_score_above_threshold2():
    assert  calculate_score(5, 10) == 50.0

def test_score_above_threshold3():
    assert calculate_score(0, 1) == 0