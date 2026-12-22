import time
import typing as t
from datetime import datetime


T = t.TypeVar("T")


class Orderable(t.Protocol):
    def __lt__(self, other: t.Self, /) -> bool:
        pass


class UniqueSet(t.MutableSet[T]):

    def __init__(self, iterable: t.Iterable[T] = ()) -> None:
        self.elems = set[T]()
        self.update(iterable)

    def __contains__(self, elem: object, /) -> bool:
        return elem in self.elems

    def __iter__(self) -> t.Iterator[T]:
        return iter(self.elems)

    def __len__(self) -> int:
        return len(self.elems)

    def add(self, elem: T, /) -> None:
        if elem in self.elems:
            raise ValueError(f"{elem!r} already present")
        self.elems.add(elem)

    def discard(self, elem: T, /) -> None:
        self.elems.discard(elem)

    def update(self, elems: t.Iterable[T], /) -> None:
        for elem in elems:
            self.add(elem)


def pick_codes(
        only_code: t.Optional[str],
        all_codes: t.Iterable[str],
) -> t.Iterable[str]:
    if not only_code:
        return all_codes
    if only_code not in all_codes:
        raise ValueError(f"code `{only_code}` doesn't match any server")
    return [only_code]


def parse_ts(ts: t.Optional[str]) -> t.Optional[datetime]:
    if ts is None:
        return None
    return datetime.strptime(ts, "%Y-%m-%d %H:%M:%S")


def time_secs() -> int:
    return time.time_ns() // 1_000_000_000


def time_millis() -> int:
    return time.time_ns() // 1_000_000
