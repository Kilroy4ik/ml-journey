"""Day 2: Dictionaries, Sets, and Frequency Aggregation (FinTech & RecSys warm-up)."""

from collections import Counter, defaultdict


def count_word_frequencies(words: list[str]) -> dict[str, int]:
    """Count case-insensitive frequency of each non-empty word.

    Example:
        ["ML", "python", "ml", ""] -> {"ml": 2, "python": 1}
    """
    non_empty = []
    for word in words:
        word = word.strip()
        if word:
            non_empty.append(word.lower())
    return dict(Counter(non_empty))


def find_common_purchases(user_a_items: list[str], user_b_items: list[str]) -> set[str]:
    """Return unique items purchased by BOTH users in O(n + m) time using sets.

    In Recommendation Systems (RecSys), fast overlap calculation between user
    histories is the basis of collaborative filtering.
    """
    unique = set(user_a_items) & set(user_b_items)
    return unique


def aggregate_transactions_by_category(
    transactions: list[tuple[str, float]],
) -> dict[str, float]:
    """Sum transaction amounts per category, rounded to 2 decimal places.

    Args:
        transactions: List of (category, amount) pairs, e.g. [("food", 12.5), ("food", 7.5)].

    Returns:
        Dictionary mapping category -> total amount.
    """
    dictionary: defaultdict[str, float] = defaultdict(float)
    for category, amount in transactions:
        dictionary[category] += amount
    return {category: round(total, 2) for category, total in dictionary.items()}
