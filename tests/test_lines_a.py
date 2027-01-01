from sandbox.lines_a import count_lines_a


def test_empty_text_gives_zero() -> None:
    assert count_lines_a("") == 0


def test_counts_non_empty_lines() -> None:
    assert count_lines_a("a\nb\nc") == 3


def test_skips_empty_lines() -> None:
    assert count_lines_a("a\n\nb\n") == 2


def test_only_newlines_gives_zero() -> None:
    assert count_lines_a("\n\n") == 0
