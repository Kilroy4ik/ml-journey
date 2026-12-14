"""Day 2: Dictionaries, Sets, and Frequency Aggregation (FinTech & RecSys warm-up)."""


def count_word_frequencies(words: list[str]) -> dict[str, int]:
    """Count case-insensitive frequency of each non-empty word.

    Example:
        ["ML", "python", "ml", ""] -> {"ml": 2, "python": 1}
    """
    # TODO (Day 2 - Task 1): Implement using dict or collections.Counter.
    raise NotImplementedError("TODO: Implement count_word_frequencies")


def find_common_purchases(user_a_items: list[str], user_b_items: list[str]) -> set[str]:
    """Return unique items purchased by BOTH users in O(n + m) time using sets.

    In Recommendation Systems (RecSys), fast overlap calculation between user
    histories is the basis of collaborative filtering.
    """
    # TODO (Day 2 - Task 2): Implement using Python set intersection.
    raise NotImplementedError("TODO: Implement find_common_purchases")


def aggregate_transactions_by_category(
    transactions: list[tuple[str, float]],
) -> dict[str, float]:
    """Sum transaction amounts per category, rounded to 2 decimal places.

    Args:
        transactions: List of (category, amount) pairs, e.g. [("food", 12.5), ("food", 7.5)].

    Returns:
        Dictionary mapping category -> total amount.
    """
    # TODO (Day 2 - Task 3): Implement using dict.get() or collections.defaultdict.
    raise NotImplementedError("TODO: Implement aggregate_transactions_by_category")
