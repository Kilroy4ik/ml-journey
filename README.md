# AI/ML Engineering Journey — Stage 1 (Week 1)

Hands-on Python engineering workspace covering core data structures, constant-memory generators, decorators, OOP linear algebra primitives, unit testing (`pytest`), and code quality (`ruff`).

## Quick Start

Run commands from the project root terminal:

```powershell
# Run environment verification test (should be GREEN right now!)
uv run pytest tests/test_day1_setup.py

# Run tests for a specific day as you solve tasks:
uv run pytest tests/test_day2_collections.py
uv run pytest tests/test_day3_generators.py
uv run pytest tests/test_day4_decorators.py
uv run pytest tests/test_day5_matrix_oop.py

# Run code linter & formatter check:
uv run ruff check .
```

## Week 1 Roadmap Structure

- `src/week1/day2_collections.py` — Hash maps (`dict`), `set` intersections for recommendations, FinTech transaction aggregation.
- `src/week1/day3_generators.py` — Streaming large server logs in `O(1)` memory with `yield`.
- `src/week1/day4_decorators.py` — `@retry` decorator for flaky API calls and input validation decorators.
- `src/week1/day5_matrix_oop.py` — Pure-Python `Vector` and `Matrix` classes with type hints and `ShapeMismatchError`.
- `GUIDE_RU.md` — Detailed instructions and daily workflow in Russian.
