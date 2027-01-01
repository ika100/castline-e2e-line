"""Line-counting helpers."""


def count_lines_a(text: str) -> int:
    """Number of lines in `text` that are not empty: "a\n\nb" -> 2."""
    return sum(1 for line in text.splitlines() if line)
