"""Append errors from test runs to the year's Runtime Error Log, under today's date."""

from datetime import date
from pathlib import Path

MAX_LEN = 200


def crash_message(report) -> str | None:
    """First line of what went wrong, e.g. "ValueError: invalid literal for int() ...", or None."""
    crash = getattr(report.longrepr, "reprcrash", None)
    if crash is not None:
        message = crash.message
    else:  # collection errors such as a SyntaxError only come as text
        lines = [l[1:].strip() for l in str(report.longrepr).splitlines() if l.startswith("E ")]
        message = lines[-1] if lines else ""
    message = message.strip().splitlines()[0] if message.strip() else ""
    if not message:
        return None
    message = message.replace("`", "'")
    return message if len(message) <= MAX_LEN else message[: MAX_LEN - 1] + "…"


def log_error(year_dir: Path, message: str, today: date | None = None) -> bool:
    """Add `message` as a bullet under today's heading. Returns False if it was already logged today."""
    readme = year_dir / "README.md"
    text = readme.read_text(encoding="utf-8") if readme.exists() else ""
    heading = f"### {(today or date.today()).isoformat()}"
    bullet = f"-   `{message}`"

    if heading not in text:
        text = text.rstrip("\n") + f"\n\n{heading}\n\n"
    start = text.index(heading) + len(heading)
    end = text.find("\n### ", start)
    end = len(text) if end == -1 else end
    section = text[start:end]
    if bullet in section:
        return False

    if section.strip():
        section = section.rstrip("\n") + f"\n{bullet}\n"
    else:
        section = f"\n\n{bullet}\n"
    rest = text[end:].lstrip("\n")
    readme.write_text(text[:start] + section + (f"\n{rest}" if rest else ""), encoding="utf-8")
    return True