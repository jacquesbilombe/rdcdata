"""Rapprochement de libellés de la source avec le registre territorial."""

import re
import unicodedata


def normaliser(s: str) -> str:
    """Majuscules sans accents, tout ce qui n'est ni lettre ni chiffre réduit à une espace."""
    s = unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode()
    return re.sub(r"[^A-Z0-9]+", " ", s.upper()).strip()
