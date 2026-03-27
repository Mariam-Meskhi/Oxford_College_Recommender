import pytest
from project import calculate_scores, get_top_3


# -----------------------------
# Test calculate_scores
# -----------------------------
def test_calculate_scores_single_feature():
    headers = ["id", "name", "feature"]
    colleges = [(1, "A", 10)]
    weights = {"feature": 3}

    result = calculate_scores(headers, colleges, weights)

    assert result == [("A", 30)]


def test_calculate_scores_multiple_features():
    headers = ["id", "name", "f1", "f2"]
    colleges = [(1, "A", 5, 2)]
    weights = {"f1": 2, "f2": 4}

    result = calculate_scores(headers, colleges, weights)

    # 5*2 + 2*4 = 10 + 8 = 18
    assert result == [("A", 18)]


# -----------------------------
# Test get_top_3
# -----------------------------
def test_get_top_3_sorted_correctly():
    scores = [("A", 10), ("B", 50), ("C", 30)]

    result = get_top_3(scores)

    assert result[0] == ("B", 50)
    assert result[1] == ("C", 30)
    assert result[2] == ("A", 10)


def test_get_top_3_only_returns_three():
    scores = [
        ("A", 10),
        ("B", 50),
        ("C", 30),
        ("D", 40),
        ("E", 5),
    ]

    result = get_top_3(scores)

    assert len(result) == 3
    assert result == [("B", 50), ("D", 40), ("C", 30)]
