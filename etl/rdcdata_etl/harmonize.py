"""Harmonização: P-codes OCHA e checagens antes de carregar."""

from __future__ import annotations

from collections import Counter

from .model import Area, Bundle

EXPECTED_PROVINCES = 26


def check_areas(areas: list[Area]) -> None:
    levels = Counter(a.admin_level for a in areas)
    if levels[0] != 1:
        raise ValueError(f"Esperado 1 país no nível 0, achei {levels[0]}")
    if levels[1] != EXPECTED_PROVINCES:
        raise ValueError(f"Esperadas {EXPECTED_PROVINCES} províncias, achei {levels[1]}")
    by_code = {a.pcode for a in areas}
    orphans = [a.pcode for a in areas if a.parent_pcode and a.parent_pcode not in by_code]
    if orphans:
        raise ValueError(f"Áreas com pai inexistente: {orphans[:5]}")
    legacy = [a.legacy_pcode for a in areas if a.legacy_pcode]
    dup = [k for k, n in Counter(legacy).items() if n > 1]
    if dup:
        raise ValueError(f"P-codes antigos duplicados: {dup[:5]}")


def to_current_pcodes(bundle: Bundle, areas: list[Area]) -> list[str]:
    """Converte P-codes antigos (CD10) para o formato atual (COD.001), no próprio bundle.

    Devolve avisos; levanta erro se algum P-code não for reconhecido (nada é descartado
    em silêncio).
    """
    current = {a.pcode for a in areas}
    legacy = {a.legacy_pcode: a.pcode for a in areas if a.legacy_pcode}
    converted, unknown = Counter(), set()
    for o in bundle.observations:
        if o.pcode in current:
            continue
        if o.pcode in legacy:
            converted[o.indicator_id.split(":")[0]] += 1
            o.pcode = legacy[o.pcode]
        else:
            unknown.add(o.pcode)
    if unknown:
        raise ValueError(f"P-codes sem correspondência na COD-AB: {sorted(unknown)}")
    return [f"{n} observações de {src} convertidas de P-code antigo para o atual"
            for src, n in converted.items()]


def coverage(bundle: Bundle, areas: list[Area]) -> list[str]:
    """Avisa quando um indicador provincial não cobre as 26 províncias."""
    provinces = {a.pcode for a in areas if a.admin_level == 1}
    notes = []
    per = {}
    for o in bundle.observations:
        if o.pcode in provinces:
            per.setdefault((o.indicator_id, o.period), set()).add(o.pcode)
    for (ind, period), got in sorted(per.items()):
        if got != provinces:
            notes.append(f"{ind} {period}: {len(got)}/{len(provinces)} províncias")
    return notes
