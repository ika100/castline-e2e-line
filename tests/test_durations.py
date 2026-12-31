import pytest

from sandbox.durations import format_duration


@pytest.mark.parametrize(
    ("seconds", "expected"),
    [
        (0, "0s"),
        (3, "3s"),
        (60, "1m"),
        (3600, "1h"),
        (3723, "1h 2m 3s"),
        (3603, "1h 3s"),
        (125, "2m 5s"),
        (7200, "2h"),
        (90000, "25h"),
    ],
)
def test_format_duration(seconds, expected):
    assert format_duration(seconds) == expected


def test_format_duration_rejects_negative():
    with pytest.raises(ValueError, match="seconds must not be negative"):
        format_duration(-1)
