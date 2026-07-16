import pytest

from collections_ext.drop import drop


def test_drop_skips_requested_number_of_items():
    result = drop([10, 20, 30, 40], 2)

    assert result == [30, 40]


def test_drop_returns_all_items_for_zero_count():
    result = drop([10, 20], 0)
    assert result == [10, 20]


def test_drop_returns_empty_list_when_count_is_too_large():
    result = drop([10, 20], 5)
    assert result == []


def test_drop_accepts_generator():
    items = (number for number in [10, 20, 30])

    result = drop(items, 1)

    assert result == [20, 30]


def test_drop_rejects_negative_count():
    with pytest.raises(ValueError, match="count must be non-negative"):
        drop([10, 20], -1)
