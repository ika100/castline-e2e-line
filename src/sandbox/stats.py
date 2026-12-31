"""Statistics helpers."""


def mean(values: list[float]) -> float:
    """Arithmetic mean of `values`: [1, 2, 6] -> 3.0."""
    if not values:
        raise ValueError("values must not be empty")
    return sum(values) / len(values)
