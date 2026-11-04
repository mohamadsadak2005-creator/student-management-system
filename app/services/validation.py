"""Small, dependency-free validation helpers shared by the services."""

from __future__ import annotations

import re
from datetime import date, datetime


EMAIL_RE = re.compile(r"^[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}$")
NAME_RE = re.compile(r"^[A-Za-zÀ-ÿ][A-Za-zÀ-ÿ \-']{1,59}$")


class ValidationError(Exception):
    """Raised when submitted data does not respect the business rules."""

    def __init__(self, errors: dict[str, str]):
        super().__init__("; ".join(f"{field}: {message}" for field, message in errors.items()))
        self.errors = errors


def clean_text(value) -> str:
    """Normalise a form value to a trimmed string."""
    if value is None:
        return ""
    if isinstance(value, str):
        return value.strip()
    return str(value).strip()


def parse_iso_date(value: str | None) -> date | None:
    """Parse ``YYYY-MM-DD`` and return ``None`` for an empty value."""
    text = clean_text(value)
    if not text:
        return None
    try:
        return datetime.strptime(text, "%Y-%m-%d").date()
    except ValueError as exc:
        raise ValueError("Use the format YYYY-MM-DD") from exc


def parse_number(value) -> float:
    """Parse a decimal number, accepting the French comma separator."""
    text = clean_text(value).replace(",", ".")
    if not text:
        raise ValueError("This field is required")
    try:
        return float(text)
    except ValueError as exc:
        raise ValueError("Enter a valid number") from exc


def to_int(value, default=None):
    """Best-effort integer conversion that never raises."""
    text = clean_text(value)
    if not text:
        return default
    try:
        return int(text)
    except ValueError:
        return default
