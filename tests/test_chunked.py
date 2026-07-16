import pytest

from collections_ext.chunked import chunked


def test_chunked_splits_items_into_chunks():
    result = list(chunked([1, 2, 3, 4], 2))

    assert result == [[1, 2], [3, 4]]


def test_chunked_keeps_incomplete_last_chunk():
    result = list(chunked([1, 2, 3, 4, 5], 2))

    assert result == [[1, 2], [3, 4], [5]]


def test_chunked_returns_empty_list_for_empty_iterable():
    result = list(chunked([], 3))
    assert result == []


def test_chunked_accepts_generator():
    items = (number for number in range(5))

    result = list(chunked(items, 2))

    assert result == [[0, 1], [2, 3], [4]]


@pytest.mark.parametrize("size", [0, -1, -10])
def test_chunked_rejects_non_positive_size(size):
    with pytest.raises(
        ValueError,
        match="size must be positive",
    ):
        list(chunked([1, 2, 3], size))
