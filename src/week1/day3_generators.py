"""Day 3: Generators (yield) and Constant-Memory File Streaming."""

from collections import Counter, defaultdict
from collections.abc import Iterator
from pathlib import Path


def stream_error_messages(log_path: Path) -> Iterator[str]:
    """Yield error types from a potentially huge log file line-by-line (using yield).

    Expected log line format:
        "2026-12-14 12:00:01 | ERROR | TimeoutError | Service failed"
        "2026-12-14 12:00:02 | INFO | HealthCheck | OK"

    Only process lines where the 2nd field (level) is "ERROR", and yield the
    3rd field (the error name, e.g. "TimeoutError"), stripped of whitespace.
    Do NOT use readlines() or read() to load the whole file into memory at once!
    """
    with log_path.open("r", encoding="utf-8") as file:
        for line in file:
            listed = line.split("|")
            if "ERROR" in listed[1]:
                yield listed[2].strip()


def top_k_errors(log_path: Path, k: int = 3) -> list[tuple[str, int]]:
    """Return top-k most frequent error types as [(error_name, count), ...] sorted descending.

    Must consume `stream_error_messages(log_path)` so memory stays O(unique_errors).
    """
    return Counter(stream_error_messages(log_path)).most_common(k)
