"""Convert Keepa epoch-minute timestamps to UTC ISO-8601 dates."""

from datetime import datetime, timezone


def keepa_minutes_to_iso(keepa_minutes: int) -> str:
    unix_seconds = (keepa_minutes + 21564000) * 60
    return datetime.fromtimestamp(unix_seconds, tz=timezone.utc).strftime("%Y-%m-%d %H:%M UTC")


if __name__ == "__main__":
    print("Keepa 7800000 ->", keepa_minutes_to_iso(7800000))
