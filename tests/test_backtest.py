"""Tests for backtest.py. Run from the repository root with:  python3 -m pytest"""
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import backtest as bt


# ---------------------------------------------------------------- payoff
# Yes is quoted at 0.90, so one Yes contract costs 0.90 and one No contract costs 0.10.
@pytest.mark.parametrize("side, outcome, expected", [
    ("YES", 1, +0.10),   # paid 0.90, received 1
    ("YES", 0, -0.90),   # paid 0.90, received 0
    ("NO", 0, +0.90),    # paid 0.10, received 1
    ("NO", 1, -0.10),    # paid 0.10, received 0
])
def test_payoff_by_hand(side, outcome, expected):
    assert bt.pnl(side, 0.90, outcome, fee=0.0) == pytest.approx(expected)


@pytest.mark.parametrize("price", [0.05, 0.30, 0.50, 0.75, 0.95])
@pytest.mark.parametrize("outcome", [0, 1])
def test_yes_and_no_at_the_same_price_cancel(price, outcome):
    # One Yes plus one No always pays exactly 1 and costs exactly 1.
    assert bt.pnl("YES", price, outcome, 0.0) + bt.pnl("NO", price, outcome, 0.0) == pytest.approx(0.0)


@pytest.mark.parametrize("side", ["YES", "NO"])
def test_a_fair_price_has_zero_expected_profit(side):
    p = 0.70
    assert p * bt.pnl(side, p, 1, 0.0) + (1 - p) * bt.pnl(side, p, 0, 0.0) == pytest.approx(0.0)


def test_fee_is_charged_on_winnings_only():
    assert bt.pnl("NO", 0.90, 0, fee=0.10) == pytest.approx(0.81)
    assert bt.pnl("NO", 0.90, 1, fee=0.10) == pytest.approx(-0.10)


# ---------------------------------------------------------------- the strategy loop
def make_rows(n, price, yes_in_20):
    """n markets quoted at `price`. In every block of 20, the first `yes_in_20` resolve Yes."""
    return [{"market_id": str(i), "event": f"e{i}", "volume": 1.0, "p": price,
             "y": 1 if i % 20 < yes_in_20 else 0, "end": f"2026-01-01T{i:06d}"} for i in range(n)]


def test_overpriced_band_is_sold_and_underpriced_band_is_bought():
    assert bt.fit_bands(make_rows(100, 0.75, 12))[bt.band_of(0.75)][0] == "NO"
    assert bt.fit_bands(make_rows(100, 0.25, 8))[bt.band_of(0.25)][0] == "YES"


@pytest.mark.parametrize("price, yes_in_20", [(0.75, 12), (0.25, 8)])     # 60% and 40% resolve Yes
def test_costs_reduce_profit_by_the_half_spread_on_both_sides(price, yes_in_20):
    rows = make_rows(400, price, yes_in_20)
    free, _ = bt.run(rows, 0.4, 0.00, 0.0, 50)
    paid, _ = bt.run(rows, 0.4, 0.01, 0.0, 50)
    mean = lambda bets: sum(b["pnl"] for b in bets) / len(bets)
    assert mean(free) > 0                                   # a real 15-point bias is profitable before costs
    assert mean(free) - mean(paid) == pytest.approx(0.01)   # and the half-spread costs exactly one cent


def test_the_signal_uses_earlier_rows_only():
    rows = make_rows(200, 0.75, 12)
    before, _ = bt.run(rows, 0.5, 0.01, 0.0, 50)
    for r in rows[150:]:                                    # rewrite the future
        r["y"] = 1
    after, _ = bt.run(rows, 0.5, 0.01, 0.0, 50)
    assert [b["side"] for b in before[:50]] == [b["side"] for b in after[:50]]


def test_one_per_event_keeps_the_highest_volume_leg():
    rows = make_rows(3, 0.5, 10)
    rows[0]["event"] = rows[1]["event"] = "same"
    rows[1]["volume"] = 9.0
    assert sorted(r["market_id"] for r in bt.one_per_event(rows)) == ["1", "2"]
