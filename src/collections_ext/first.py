from collections.abc import Iterable
from typing import TypeVar, cast, overload

T = TypeVar("T")
D = TypeVar("D")

_MISSING = object()


@overload
def first(items: Iterable[T]) -> T: ...


@overload
def first(items: Iterable[T], default: D) -> T | D: ...


def first(
    items: Iterable[T],
    default: D | object = _MISSING,
) -> T | D:
    iterator = iter(items)

    try:
        return next(iterator)
    except StopIteration:
        if default is _MISSING:
            raise ValueError("Items must not be empty") from None

        return cast(D, default)


#
# first([10, 20], default=0)       # int
# first([], default=0)             # int
# first([10, 20], default="empty") # int | str
# first([], default="empty")       # str
