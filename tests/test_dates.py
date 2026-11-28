"""Tests for period arithmetic (daily/weekly ordinals)."""
from datetime import date

import pytest

from habitforge import dates


def test_weekly_period_start_round_trips_to_monday():
    # Regression: period_start used ordinal*7, but Monday ordinals are
    # 1 (mod 7), so the round-trip landed on the previous Sunday.
    monday = date(2026, 9, 28)
    assert monday.strftime("%A") == "Monday"
    ordinal = dates.period_ordinal(monday, "weekly")
    assert dates.period_start(ordinal, "weekly") == monday


def test_daily_period_start_round_trips():
    day = date(2026, 9, 28)
    assert dates.period_start(dates.period_ordinal(day, "daily"), "daily") == day


def test_weekly_label_spans_monday_to_sunday():
    monday = date(2026, 9, 28)
    ordinal = dates.period_ordinal(monday, "weekly")
    assert dates.period_label(ordinal, "weekly") == "Sep 28–Oct 4"


def test_unknown_frequency_error_names_expected_values():
    day = date(2026, 9, 28)
    with pytest.raises(ValueError, match="expected 'daily' or 'weekly'"):
        dates.period_ordinal(day, "monthly")
    with pytest.raises(ValueError, match="expected 'daily' or 'weekly'"):
        dates.period_start(0, "monthly")


def test_periods_between_reversed_range_is_empty():
    assert dates.periods_between(date(2026, 10, 5), date(2026, 10, 1), "daily") == []
    assert dates.periods_between(date(2026, 10, 5), date(2026, 10, 1), "weekly") == []


def test_week_monday_returns_monday_of_containing_week():
    wednesday = date(2026, 9, 30)
    assert wednesday.strftime("%A") == "Wednesday"
    assert dates.week_monday(wednesday) == date(2026, 9, 28)
    assert dates.week_monday(date(2026, 9, 28)) == date(2026, 9, 28)
