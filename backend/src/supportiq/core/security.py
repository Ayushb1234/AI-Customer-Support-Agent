"""Small security helpers shared across the backend."""

from __future__ import annotations

import re

_NON_DIGITS = re.compile(r"\D")


def normalize_phone(raw: str | None) -> str:
    """Return the last 10 digits of an Indian phone number.

    "+91 98765-43210", "09876543210" and "9876543210" all become "9876543210".
    Returns "" when fewer than 10 digits are present.
    """
    if not raw:
        return ""
    digits = _NON_DIGITS.sub("", raw)
    return digits[-10:] if len(digits) >= 10 else ""


def mask_phone(phone: str) -> str:
    """Show only the last 4 digits, e.g. ******3210 (safe for logs and replies)."""
    return f"******{phone[-4:]}" if len(phone) >= 4 else "****"
