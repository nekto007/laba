import pytest

from collections_ext.unique import unique


@pytest.mark.parametrize(
    ("items", "expected"),
    [
        pytest.param(
            [3, 1, 3, 2, 1],
            [3, 1, 2],
            id="list_with_duplicates",
        ),
        pytest.param(
            (3, 1, 3, 2, 1),
            (3, 1, 2),
            id="tuple_with_duplicates",
        ),
        pytest.param(
            "hello",
            "helo",
            id="string_with_duplicates",
        ),
        pytest.param([], [], id="empty-list"),
        pytest.param((), (), id="empty-tuple"),
        pytest.param("", "", id="empty-string"),
    ],
)
def test_unique_returns_unique_items(items, expected):
    result = unique(items)

    assert result == expected


def test_unique_rejects_unsupported_type():
    with pytest.raises(
        TypeError,
        match="items must be a list, tuple, or str",
    ):
        unique(123)


def test_unique_preserves_first_occurrence():
    first = float(1)
    result = unique([first, True, 1])

    assert result == [first]
    assert result[0] is first


def test_unique_uses_key_for_comparison():
    result = unique(
        ["Python", "python", "PYTHON"],
        key=str.lower,
    )

    assert result == ["Python"]


def test_unique_preserves_original_items_when_key_is_used():
    result = unique(
        ["Python", "python"],
        key=str.lower,
    )

    assert result == ["Python"]


def test_unique_accepts_key_returning_hashable_value():
    result = unique(
        ["one", "two", "three", "four"],
        key=len,
    )

    assert result == ["one", "three", "four"]


def test_unique_rejects_non_callable_key():
    with pytest.raises(
        TypeError,
        match="key must be a callable or None",
    ):
        unique([1, 2, 3], key=123)


def test_unique_rejects_unhashable_key_result():
    with pytest.raises(
        TypeError,
        match="key must return a hashable value, got list",
    ):
        unique(
            ["a", "b"],
            key=lambda item: [item],
        )
