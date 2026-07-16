from collections.abc import Iterable
from typing import Iterator, TypeVar

T = TypeVar("T")


def chunked(items: Iterable[T], size: int) -> Iterator[list[T]]:
    if size <= 0:
        raise ValueError("size must be positive")

    iterator = iter(items)
    while True:
        chunk: list[T] = []
        for _ in range(size):
            try:
                chunk.append(next(iterator))
            except StopIteration:
                break
        if not chunk:
            break
        yield chunk


if __name__ == "__main__":
    chunks = chunked([1, 2, 3, 4, 5], 2)
    print(next(chunks))
    print(next(chunks))
    print(next(chunks))
