import time
import typing as t
from datetime import datetime


class Orderable(t.Protocol):
    def __lt__(self, other: t.Self, /) -> bool:
        pass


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
