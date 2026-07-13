from collections.abc import Callable, Hashable
from typing import Any


def unique(
    items: list[Any] | tuple[Any, ...] | str,
    key: Callable[[Any], Hashable] | None = None,
) -> list[Any] | tuple[Any, ...] | str:
    if not isinstance(items, (list, tuple, str)):
        raise TypeError("items must be a list, tuple, or str")

    if key is not None and not callable(key):
        raise TypeError("key must be a callable or None")

    seen = set()
    unique_items = []

    for item in items:
        marker = item if key is None else key(item)

        if not isinstance(marker, Hashable):
            raise TypeError(
                f"key must return a hashable value, got {type(marker).__name__}"
            )

        if marker not in seen:
            seen.add(marker)
            unique_items.append(item)
    if isinstance(items, str):
        return "".join(unique_items)

    if isinstance(items, tuple):
        return tuple(unique_items)

    return unique_items
