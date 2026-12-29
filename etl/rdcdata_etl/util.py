"""Petits utilitaires partagés : slugs, littéraux SQL, dates."""

from __future__ import annotations

import re
import time
import unicodedata


def slugify(text: str) -> str:
    """« Kasaï-Oriental » → « kasai-oriental » (ASCII, minuscules, tirets)."""
    s = unicodedata.normalize("NFKD", text).encode("ascii", "ignore").decode()
    s = re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-")
    return s or "sans-nom"


def sql_lit(v) -> str:
    if v is None:
        return "NULL"
    if isinstance(v, bool):
        return str(int(v))
    if isinstance(v, int):
        return str(v)
    if isinstance(v, float):
        if v != v:  # NaN
            return "NULL"
        return repr(v)
    return "'" + str(v).replace("'", "''") + "'"


def utc_now() -> str:
    return time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())
