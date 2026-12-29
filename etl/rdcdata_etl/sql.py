"""Génération de fichiers SQL pour D1 (ADR 0022).

- Chaque fichier commence par `PRAGMA defer_foreign_keys = true;` : les clés étrangères sont vérifiées à la
  fin de la transaction du fichier (testé en local le 2026-12-28 : un fichier en échec est annulé en entier).
- Lignes groupées par INSERT, sous la limite de 100 Ko par instruction de D1 (taille mesurée en octets UTF-8).
"""

from __future__ import annotations

from .catalog import primary_key
from .util import sql_lit

MAX_STATEMENT_BYTES = 90_000


class StatementTooLarge(ValueError):
    pass


def _size(text: str) -> int:
    return len(text.encode("utf-8"))


def _check(statement: str) -> str:
    if _size(statement) > 100_000:
        raise StatementTooLarge(f"Instruction de {_size(statement)} octets (> 100 Ko, limite D1) : {statement[:120]}…")
    return statement


def upsert(table: str, rows: list[dict], key: tuple[str, ...] | None = None,
           update: list[str] | None = None) -> list[str]:
    """INSERT … ON CONFLICT DO UPDATE. `update` restreint les colonnes réécrites (les autres sont conservées :
    une colonne remplie par une autre étape n'est jamais remise à NULL)."""
    if not rows:
        return []
    key = key or primary_key(table)
    cols = list(rows[0])
    upd = [c for c in (update if update is not None else cols) if c not in key]
    tail = (f"ON CONFLICT({', '.join(key)}) DO UPDATE SET " + ", ".join(f"{c}=excluded.{c}" for c in upd)
            if upd else f"ON CONFLICT({', '.join(key)}) DO NOTHING")
    head = f"INSERT INTO {table} ({', '.join(cols)}) VALUES\n"
    return _chunks(head, "\n" + tail + ";", [_values(r, cols) for r in rows])


def _values(r: dict, cols: list[str]) -> str:
    return "(" + ", ".join(sql_lit(r[c]) for c in cols) + ")"


def _chunks(head: str, tail: str, values: list[str]) -> list[str]:
    out, chunk, size = [], [], _size(head) + _size(tail)
    for v in values:
        n = _size(v) + 2
        if chunk and size + n > MAX_STATEMENT_BYTES:
            out.append(_check(head + ",\n".join(chunk) + tail))
            chunk, size = [], _size(head) + _size(tail)
        chunk.append(v)
        size += n
    out.append(_check(head + ",\n".join(chunk) + tail))
    return out


def insert(table: str, rows: list[dict]) -> list[str]:
    """INSERT simple : échoue en cas de conflit (préparation, millésimes)."""
    if not rows:
        return []
    cols = list(rows[0])
    head = f"INSERT INTO {table} ({', '.join(cols)}) VALUES\n"
    return _chunks(head, ";", [_values(r, cols) for r in rows])


def script(statements: list[str], comment: str) -> str:
    return "\n\n".join([f"-- {comment}", "PRAGMA defer_foreign_keys = true;", *statements]) + "\n"
