"""Unit tests for Day 5 & 6: Vector and Matrix OOP."""

import pytest

from week1.day5_matrix_oop import Matrix, ShapeMismatchError, Vector


def test_vector_add_and_scale() -> None:
    v1 = Vector([1, 2, 3])
    v2 = Vector([4, -2, 0])
    assert v1 + v2 == Vector([5, 0, 3])
    assert v1.scale(2.5) == Vector([2.5, 5.0, 7.5])

    with pytest.raises(ShapeMismatchError):
        _ = v1 + Vector([1, 2])


def test_matrix_transpose() -> None:
    m = Matrix([[1, 2, 3], [4, 5, 6]])
    assert m.shape == (2, 3)
    t = m.transpose()
    assert t.shape == (3, 2)
    assert t == Matrix([[1, 4], [2, 5], [3, 6]])


def test_matrix_addition() -> None:
    a = Matrix([[1, 2], [3, 4]])
    b = Matrix([[10, 20], [30, 40]])
    assert a + b == Matrix([[11, 22], [33, 44]])

    with pytest.raises(ShapeMismatchError):
        _ = a + Matrix([[1, 2, 3], [4, 5, 6]])


def test_matrix_multiplication() -> None:
    a = Matrix([[1, 2, 3], [4, 5, 6]])  # shape (2, 3)
    b = Matrix([[7, 8], [9, 1], [2, 3]])  # shape (3, 2)
    # Row 0: [1*7+2*9+3*2, 1*8+2*1+3*3] = [31, 19]
    # Row 1: [4*7+5*9+6*2, 4*8+5*1+6*3] = [85, 55]
    assert (a @ b) == Matrix([[31, 19], [85, 55]])

    with pytest.raises(ShapeMismatchError):
        _ = b @ b
