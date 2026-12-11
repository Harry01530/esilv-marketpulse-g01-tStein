import pytest

from analytics import (
    align_series,
    calculate_base_100,
    calculate_period_return,
    calculate_relative_performance,
    index_by_date,
)


def test_index_by_date():
    prices = [{"date": "2026-09-01", "close": 100}]
    assert index_by_date(prices)["2026-09-01"]["close"] == 100


def test_align_series():
    instrument = [
        {"date": "2026-09-01", "close": 100},
        {"date": "2026-09-02", "close": 110},
    ]
    benchmark = [
        {"date": "2026-09-02", "close": 200},
        {"date": "2026-09-03", "close": 210},
    ]

    a, b = align_series(instrument, benchmark)

    assert len(a) == len(b) == 1
    assert a[0]["date"] == b[0]["date"] == "2026-09-02"


def test_period_return():
    prices = [{"close": 100}, {"close": 110}]
    assert calculate_period_return(prices) == pytest.approx(10)


def test_relative_performance():
    assert calculate_relative_performance(10, 4) == 6


def test_base_100():
    prices = [
        {"date": "2026-09-01", "ticker": "AAPL", "close": 200},
        {"date": "2026-09-02", "ticker": "AAPL", "close": 220},
    ]

    result = calculate_base_100(prices)

    assert result[0]["value"] == pytest.approx(100)
    assert result[1]["value"] == pytest.approx(110)


@pytest.fixture
def single_observation():
    return [{"date": "2026-09-01", "ticker": "AAPL", "close": 100.0}]


def test_period_return_single_observation(single_observation):
    assert calculate_period_return(single_observation) == pytest.approx(0)


def test_base_100_single_observation(single_observation):
    result = calculate_base_100(single_observation)
    assert len(result) == 1
    assert result[0]["value"] == pytest.approx(100)


def test_period_return_zero_initial_price():
    prices = [{"close": 0.0}, {"close": 110.0}]
    with pytest.raises(ZeroDivisionError):
        calculate_period_return(prices)


@pytest.mark.parametrize(
    "instrument, benchmark, expected",
    [
        (5, 8, -3),
        (4, 4, 0),
        (-2, -5, 3),
    ],
)
def test_relative_performance_multiple_cases(instrument, benchmark, expected):
    assert calculate_relative_performance(instrument, benchmark) == pytest.approx(expected)
