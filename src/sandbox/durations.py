"""Duration helpers."""


def format_duration(seconds: int) -> str:
    """Hours, minutes and seconds without zero parts: 3723 -> "1h 2m 3s", 0 -> "0s"."""
    if seconds < 0:
        raise ValueError("seconds must not be negative")
    hours, rest = divmod(seconds, 3600)
    minutes, secs = divmod(rest, 60)
    parts = [
        f"{value}{unit}" for value, unit in ((hours, "h"), (minutes, "m"), (secs, "s")) if value
    ]
    return " ".join(parts) or "0s"
