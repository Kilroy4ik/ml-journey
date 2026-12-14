"""Day 1 Verification Tests: confirm environment, Python 3.11+, and reference Vector.dot work."""

import sys
from pathlib import Path

import pytest

from week1.day5_matrix_oop import ShapeMismatchError, Vector


def test_python_version_is_modern() -> None:
    assert sys.version_info >= (3, 11)


def test_sample_log_file_exists() -> None:
    log_file = Path(__file__).resolve().parents[1] / "data" / "sample_server.log"
    assert log_file.is_file()


def test_reference_vector_dot_product() -> None:
    user_vec = Vector([2, -1, 3])
    item_vec = Vector([4, 5, 1])
    assert user_vec.dot(item_vec) == 6.0


def test_reference_vector_dot_shape_mismatch() -> None:
    with pytest.raises(ShapeMismatchError):
        Vector([1, 2]).dot(Vector([1, 2, 3]))
