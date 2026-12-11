from analytics import calculate_relative_performance


def test_protection_demo():
    assert calculate_relative_performance(10, 4) == 999
