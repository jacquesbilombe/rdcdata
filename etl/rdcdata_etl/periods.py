"""Grammaire des périodes (ADR 0004) et conversion en années décimales astronomiques.

Observations : AAAA | AAAA-Sn | AAAA-Qn | AAAA-MM | AAAA-Wnn | AAAA-MM-JJ | intervalle « début/fin ».
Base histoire : en plus, sous-ensemble EDTF (années négatives, qualificatifs « ~ » et « ? »).
Les bornes renvoyées sont [début, fin) en années décimales : 2020 → (2020.0, 2021.0).
L'an 1 av. J.-C. vaut 0 (année astronomique) ; −999 = 1000 av. J.-C.
"""

from __future__ import annotations

import re
from datetime import date

_YEAR = r"-?\d{4}"
PATTERNS = [
    (re.compile(rf"^({_YEAR})$"), "A"),
    (re.compile(r"^(\d{4})-S([12])$"), "S"),
    (re.compile(r"^(\d{4})-Q([1-4])$"), "Q"),
    (re.compile(r"^(\d{4})-(0[1-9]|1[0-2])$"), "M"),
    (re.compile(r"^(\d{4})-W(0[1-9]|[1-4]\d|5[0-3])$"), "W"),
    (re.compile(r"^(\d{4})-(0[1-9]|1[0-2])-(0[1-9]|[12]\d|3[01])$"), "D"),
]


def _decimal(d: date) -> float:
    start = date(d.year, 1, 1)
    days = (date(d.year + 1, 1, 1) - start).days
    return d.year + (d - start).days / days


def _single(p: str, historical: bool) -> tuple[float, float]:
    try:
        return _parse(p, historical)
    except ValueError as e:  # dates impossibles (30 février, semaine 53 inexistante…)
        if str(e).startswith("Période"):
            raise
        raise ValueError(f"Période invalide : {p!r}") from None


def _parse(p: str, historical: bool) -> tuple[float, float]:
    q = p.rstrip("~?%") if historical else p
    for rx, kind in PATTERNS:
        m = rx.match(q)
        if not m:
            continue
        y = int(m.group(1))
        if y < 1 and not historical:
            break  # années ≤ 0 : réservées à la base histoire
        if kind == "A":
            return float(y), float(y + 1)
        if y < 1:
            break
        if kind == "S":
            s = int(m.group(2))
            return y + (s - 1) / 2, y + s / 2
        if kind == "Q":
            n = int(m.group(2))
            a = date(y, 3 * (n - 1) + 1, 1)
            b = date(y + 1, 1, 1) if n == 4 else date(y, 3 * n + 1, 1)
            return _decimal(a), (y + 1.0 if n == 4 else _decimal(b))
        if kind == "M":
            mo = int(m.group(2))
            a = date(y, mo, 1)
            return _decimal(a), (y + 1.0 if mo == 12 else _decimal(date(y, mo + 1, 1)))
        if kind == "W":
            a = date.fromisocalendar(y, int(m.group(2)), 1)
            b = date.fromordinal(a.toordinal() + 7)
            return _decimal(a), (b.year + 0.0 if b == date(b.year, 1, 1) else _decimal(b))
        if kind == "D":
            a = date(y, int(m.group(2)), int(m.group(3)))
            b = date.fromordinal(a.toordinal() + 1)
            return _decimal(a), (float(b.year) if b == date(b.year, 1, 1) else _decimal(b))
    raise ValueError(f"Période invalide : {p!r}")


def bounds(period: str, *, historical: bool = False) -> tuple[float, float]:
    """Bornes [début, fin) d'une période ; lève ValueError si la grammaire n'est pas respectée."""
    if "/" in period:
        a, b = period.split("/", 1)
        start, _ = _single(a, historical)
        _, end = _single(b, historical)
        if start >= end:
            raise ValueError(f"Intervalle inversé : {period!r}")
        return start, end
    return _single(period, historical)


def edtf_bounds(edtf: str) -> tuple[float | None, float | None, float | None, float | None]:
    """Intervalle EDTF « début/fin » → (start_min, start_max, end_min, end_max). « .. » = ouvert (None).

    Les qualificatifs « ~ » et « ? » ne modifient pas les bornes numériques (leur largeur n'est pas définie
    par la norme) : ils restent dans la chaîne EDTF, qui fait foi.
    """
    parts = edtf.split("/")
    if len(parts) > 2:
        raise ValueError(f"Intervalle EDTF invalide : {edtf!r}")
    if len(parts) == 1:
        a = _single(parts[0], True)
        return a[0], a[1], a[0], a[1]

    def side(x: str):
        return (None, None) if x in ("..", "") else _single(x, True)

    sa, ea = side(parts[0]), side(parts[1])
    return sa[0], sa[1], ea[0], ea[1]
