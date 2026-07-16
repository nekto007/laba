import pytest
from collections_ext.take import take


def test_take_returns_requested_number_of_items():
    result = take([10, 20, 30, 40], 2)

    assert result == [10, 20]


def test_take_returns_all_items_when_count_is_larger():
    result = take([10, 20], 5)

    assert result == [10, 20]


def test_take_returns_empty_list_for_zero_count():
    result = take([10, 20], 0)

    assert result == []


def test_take_does_not_consume_extra_item():
    items = iter([10, 20, 30, 40])

    result = take(items, 2)

    assert result == [10, 20]
    assert next(items) == 30


def test_take_rejects_negative_count():
    with pytest.raises(ValueError, match="count must be non-negative."):
        take([-10, 20], -1)
