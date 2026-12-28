from datetime import date


def parse_search(params):
    try:
        start = date.fromisoformat(params.get("start", ""))
        end = date.fromisoformat(params.get("end", ""))
        guests = int(params.get("guests", 1))
    except (ValueError, TypeError):
        raise ValueError("Use ISO dates (YYYY-MM-DD) and an integer guest count")

    if start >= end:
        raise ValueError("End must be after start")
    if guests <= 0:
        raise ValueError("Guest count must be positive")

    return start, end, guests
