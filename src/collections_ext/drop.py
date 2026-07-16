from collections.abc import Iterable
from itertools import islice
from typing import TypeVar

T = TypeVar("T")


def drop(items: Iterable[T], count: int) -> list[T]:
    if count < 0:
        raise ValueError(f"count must be non-negative, got {count}")
    return list(islice(items, count, None))
