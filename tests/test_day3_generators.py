"""Unit tests for Day 3: Generators and Constant-Memory Log Streaming."""

from collections.abc import Iterator
from pathlib import Path

from week1.day3_generators import stream_error_messages, top_k_errors


def test_stream_error_messages_is_lazy_generator() -> None:
    log_path = Path(__file__).resolve().parents[1] / "data" / "sample_server.log"
    stream = stream_error_messages(log_path)
    assert isinstance(stream, Iterator), "stream_error_messages must return a generator (use yield)"
    assert list(stream) == [
        "TimeoutError",
        "ValidationError",
        "TimeoutError",
        "TimeoutError",
        "ConnectionResetError",
        "ValidationError",
    ]


def test_top_k_errors() -> None:
    log_path = Path(__file__).resolve().parents[1] / "data" / "sample_server.log"
    assert top_k_errors(log_path, k=2) == [
        ("TimeoutError", 3),
        ("ValidationError", 2),
    ]
