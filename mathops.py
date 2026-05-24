"""Basic statistics utilities."""


def mean(values: list[float]) -> float:
    """Return the arithmetic mean of a list of values.

    Args:
        values: A list of numbers.

    Returns:
        The arithmetic mean.

    Raises:
        ValueError: If the input list is empty.
    """
    if not values:
        raise ValueError("cannot compute mean of empty list")
    return sum(values) / len(values)


def median(values: list[float]) -> float:
    """Return the median of a list of values.

    For even-length input, returns the arithmetic mean of the two middle values.

    Args:
        values: A list of numbers.

    Returns:
        The median value.

    Raises:
        ValueError: If the input list is empty.
    """
    if not values:
        raise ValueError("cannot compute median of empty list")
    sorted_values = sorted(values)
    n = len(sorted_values)
    mid = n // 2
    if n % 2 == 0:
        return (sorted_values[mid - 1] + sorted_values[mid]) / 2
    return sorted_values[mid]


def mode(values: list[float]) -> float:
    """Return the most-common value in a list.

    If multiple values tie for most-common, returns the smallest.

    Args:
        values: A list of numbers.

    Returns:
        The most-common value (smallest in case of tie).

    Raises:
        ValueError: If the input list is empty.
    """
    if not values:
        raise ValueError("cannot compute mode of empty list")
    from collections import Counter

    counts = Counter(values)
    max_count = max(counts.values())
    most_common = [v for v, c in counts.items() if c == max_count]
    return min(most_common)