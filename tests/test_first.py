import pytest
from collections_ext.first import first


def test_first_rejects_empty_list():
    with pytest.raises(ValueError, match="Items must not be empty"):
        first([])


def test_first_returns_first_item():
    result = first([10, 20, 30])
    assert result == 10


def test_first_returns_same_object():
    item = {"name": "Igor"}
    result = first([item])

    assert result is item


def test_first_accepts_generator():
    items = (number for number in [10, 20, 30])
    result = first(items)

    assert result == 10


def test_first_consumes_first_generator_item():
    items = iter([10, 20, 30])

    result = first(items)

    assert result == 10
    assert next(items) == 20


def test_first_returns_default_for_empty_iterable():
    result = first([], default=0)

    assert result == 0


def test_first_accepts_default_of_different_type():
    result = first([], default="empty")
    assert result == "empty"
