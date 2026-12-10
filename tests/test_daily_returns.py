import pytest

from analytics import calculate_daily_returns


def test_daily_returns():
    prices = [
        {"date": "2026-09-01", "ticker": "AAPL", "close": 100.0},
        {"date": "2026-09-02", "ticker": "AAPL", "close": 110.0},
    ]

    result = calculate_daily_returns(prices)

    assert len(result) == 1
    assert result[0]["date"] == "2026-09-02"
    assert result[0]["ticker"] == "AAPL"
    assert result[0]["return"] == pytest.approx(10)
