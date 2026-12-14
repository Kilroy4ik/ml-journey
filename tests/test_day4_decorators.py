"""Unit tests for Day 4: Decorators."""

import pytest

from week1.day4_decorators import require_non_empty_list, retry


def test_retry_succeeds_after_transient_failures() -> None:
    attempts = 0

    @retry(max_attempts=3)
    def flaky_api_call(x: int) -> int:
        nonlocal attempts
        attempts += 1
        if attempts < 3:
            raise ConnectionError("Temporary network glitch")
        return x * 10

    assert flaky_api_call(5) == 50
    assert attempts == 3


def test_retry_raises_after_exhausting_attempts() -> None:
    attempts = 0

    @retry(max_attempts=2)
    def always_failing() -> None:
        nonlocal attempts
        attempts += 1
        raise RuntimeError("Service down")

    with pytest.raises(RuntimeError, match="Service down"):
        always_failing()
    assert attempts == 2


def test_require_non_empty_list() -> None:
    @require_non_empty_list
    def compute_mean(values: list[float]) -> float:
        return sum(values) / len(values)

    assert compute_mean([10.0, 20.0, 30.0]) == 20.0
    with pytest.raises(ValueError):
        compute_mean([])
