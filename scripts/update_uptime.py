"""Write the time since START into the Uptime field of neofetch.json."""
import calendar
import json
import re
from datetime import date, datetime
from pathlib import Path
from zoneinfo import ZoneInfo

START = date(2006, 1, 25)
CONFIG = Path(__file__).resolve().parent.parent / "neofetch.json"


def plural(n, word):
    return f"{n} {word}{'' if n == 1 else 's'}"


def uptime(today, start=START):
    months = (today.year - start.year) * 12 + today.month - start.month
    days = today.day - start.day
    if days < 0:
        months -= 1
        prev_year, prev_month = (today.year, today.month - 1) if today.month > 1 else (today.year - 1, 12)
        days += calendar.monthrange(prev_year, prev_month)[1]
    return ", ".join(
        [plural(months // 12, "year"), plural(months % 12, "month"), plural(days, "day")]
    )


def main():
    value = uptime(datetime.now(ZoneInfo("Asia/Kolkata")).date())
    text = CONFIG.read_text(encoding="utf-8")
    new, count = re.subn(
        r'("key":\s*"Uptime",\s*"value":\s*")[^"]*(")',
        lambda m: m[1] + value + m[2],
        text,
    )
    if count != 1:
        raise SystemExit(f"Expected one Uptime field in {CONFIG.name}, found {count}")
    json.loads(new)
    CONFIG.write_text(new, encoding="utf-8")
    print(value)


if __name__ == "__main__":
    main()
