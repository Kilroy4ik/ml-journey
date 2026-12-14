"""Unit tests for Day 2: Dictionaries, Sets, and Aggregations."""

from week1.day2_collections import (
    aggregate_transactions_by_category,
    count_word_frequencies,
    find_common_purchases,
)


def test_count_word_frequencies() -> None:
    words = ["ML", "Python", "ml", "", "   ", "PYTHON", "Data"]
    assert count_word_frequencies(words) == {"ml": 2, "python": 2, "data": 1}


def test_find_common_purchases() -> None:
    user_a = ["laptop", "mouse", "mouse", "keyboard"]
    user_b = ["monitor", "mouse", "keyboard", "desk"]
    assert find_common_purchases(user_a, user_b) == {"mouse", "keyboard"}
    assert find_common_purchases(["book"], ["pen"]) == set()


def test_aggregate_transactions_by_category() -> None:
    txs = [
        ("groceries", 15.20),
        ("subscriptions", 9.99),
        ("groceries", 24.80),
        ("transport", 5.55),
        ("subscriptions", 5.01),
    ]
    assert aggregate_transactions_by_category(txs) == {
        "groceries": 40.0,
        "subscriptions": 15.0,
        "transport": 5.55,
    }
