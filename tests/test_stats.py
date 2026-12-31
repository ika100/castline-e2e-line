import pytest

from sandbox.stats import mean


@pytest.mark.parametrize(
    ("values", "expected"),
    [([1, 2, 6], 3.0), ([2.5], 2.5), ([-1, 1], 0.0), ([0.5, 1.5], 1.0)],
)
def test_mean(values, expected):
    assert mean(values) == expected


def test_mean_empty():
    with pytest.raises(ValueError, match="values must not be empty"):
        mean([])
