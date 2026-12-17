from datetime import date
from recurrence import next_date
import pytest

# Case: task done on time
def test_next_date_when_done_on_time():
    result = next_date(date(2027, 1, 1), 14)
    expected = date(2027, 1, 15)
    assert result == expected, "The next date should count from the day the task was done"

# Case: frequency of 1 day
def test_next_date_frequency_one():
    result = next_date(date(2027, 1, 1), 1)
    expected = date(2027, 1, 2)
    assert result == expected, "With a frequency of 1, the next date should be the following day"

# Case: invalid frequency
def test_next_date_rejects_zero_frequency():
    with pytest.raises(ValueError):
        next_date(date(2027, 1, 1), 0)

def test_next_date_rejects_frequencies_over_365_days():
    with pytest.raises(ValueError):
        next_date(date(2027, 1, 1), 366)