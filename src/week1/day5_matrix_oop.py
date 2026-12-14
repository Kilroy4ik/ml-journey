"""Day 5 & 6: Object-Oriented Programming, Type Hints, and Pure-Python Linear Algebra."""


class ShapeMismatchError(ValueError):
    """Raised when vector or matrix dimensions are incompatible for an operation."""


class Vector:
    """1D mathematical vector implemented in pure Python."""

    def __init__(self, values: list[float]) -> None:
        if not values:
            raise ValueError("Vector cannot be empty")
        self.values: list[float] = [float(v) for v in values]

    def __len__(self) -> int:
        return len(self.values)

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, Vector):
            return False
        return self.values == other.values

    def __repr__(self) -> str:
        return f"Vector({self.values})"

    def dot(self, other: "Vector") -> float:
        """Compute dot product (scalar product) of two vectors.

        NOTE: This method is ALREADY IMPLEMENTED as a reference example!
        Compare it with Question 6 from your math diagnostic test:
        Vector([2, -1, 3]).dot(Vector([4, 5, 1])) == 6.0
        """
        if len(self) != len(other):
            raise ShapeMismatchError(
                f"Cannot compute dot product for lengths {len(self)} and {len(other)}"
            )
        return sum(a * b for a, b in zip(self.values, other.values, strict=True))

    def __add__(self, other: "Vector") -> "Vector":
        """Element-wise vector addition: v1 + v2. Raise ShapeMismatchError if lengths differ."""
        # TODO (Day 5 - Task 1): Check lengths and return a new Vector.
        raise NotImplementedError("TODO: Implement Vector.__add__")

    def scale(self, factor: float) -> "Vector":
        """Multiply every element by scalar `factor` and return a new Vector."""
        # TODO (Day 5 - Task 2): Return a new scaled Vector.
        raise NotImplementedError("TODO: Implement Vector.scale")


class Matrix:
    """2D mathematical matrix implemented in pure Python."""

    def __init__(self, rows: list[list[float]]) -> None:
        if not rows or not rows[0]:
            raise ValueError("Matrix cannot be empty")
        row_len = len(rows[0])
        if any(len(row) != row_len for row in rows):
            raise ShapeMismatchError("All matrix rows must have the same length")
        self.rows: list[list[float]] = [[float(x) for x in row] for row in rows]

    @property
    def shape(self) -> tuple[int, int]:
        """Return (num_rows, num_cols)."""
        return (len(self.rows), len(self.rows[0]))

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, Matrix):
            return False
        return self.rows == other.rows

    def __repr__(self) -> str:
        return f"Matrix({self.rows})"

    def transpose(self) -> "Matrix":
        """Swap rows and columns: shape (R, C) becomes (C, R)."""
        # TODO (Day 5 - Task 3): Implement matrix transposition.
        raise NotImplementedError("TODO: Implement Matrix.transpose")

    def __add__(self, other: "Matrix") -> "Matrix":
        """Element-wise matrix addition. Raise ShapeMismatchError if shapes differ."""
        # TODO (Day 5 - Task 4): Check shapes and return a new Matrix.
        raise NotImplementedError("TODO: Implement Matrix.__add__")

    def __matmul__(self, other: "Matrix") -> "Matrix":
        """Matrix multiplication using the `@` operator: A @ B.

        If A has shape (M, K) and B has shape (K, N), result has shape (M, N).
        If A.shape[1] != B.shape[0], raise ShapeMismatchError.
        """
        # TODO (Day 5 - Task 5): Implement matrix multiplication.
        raise NotImplementedError("TODO: Implement Matrix.__matmul__")
