"""HDX via API CKAN: COD-AB (limites/P-codes) e COD-PS (população por província)."""

from __future__ import annotations

import csv
import re

import openpyxl

from .. import config
from ..cache import Cached, fetch
from ..model import Area, Bundle, Dataset, Indicator, Observation


def _package(dataset_id: str, refresh: bool) -> tuple[dict, Cached]:
    c = fetch(config.HDX_API.format(id=dataset_id), refresh=refresh, suffix=".json")
    body = c.json()
    if not body.get("success"):
        raise RuntimeError(f"HDX package_show falhou para {dataset_id}: {body.get('error')}")
    return body["result"], c


def _resource(pkg: dict, name: str) -> dict:
    for res in pkg["resources"]:
        if res.get("name", "").lower() == name.lower():
            return res
    names = [r.get("name") for r in pkg["resources"]]
    raise RuntimeError(f"Recurso {name!r} não encontrado em {pkg['name']}: {names}")


def _reference_period(dataset_date: str | None) -> str | None:
    # HDX: "[2019-01-01T00:00:00 TO 2024-09-30T23:59:59]" -> "2019-01-01/2024-09-30"
    m = re.findall(r"(\d{4}-\d{2}-\d{2})", dataset_date or "")
    return "/".join(dict.fromkeys(m)) or None


def _dataset(pkg: dict, raw: Cached, theme: str, raw_key: str) -> Dataset:
    spdx, url = config.HDX_LICENSES.get(pkg["license_id"], (pkg["license_id"], pkg.get("license_url")))
    org = (pkg.get("organization") or {}).get("title")
    notes = (pkg.get("caveats") or "").strip() or None
    return Dataset(
        id=f"hdx-{pkg['name']}",
        source="hdx",
        title=pkg["title"],
        landing_url=config.HDX_DATASET_PAGE.format(id=pkg["name"]),
        api_url=raw.url,
        license_id=spdx,
        license_url=pkg.get("license_url") or url,
        attribution="; ".join(x for x in [pkg.get("dataset_source"), org, "via HDX"] if x),
        reference_period=_reference_period(pkg.get("dataset_date")),
        source_updated=pkg.get("last_modified"),
        retrieved_at=raw.retrieved_at,
        theme=theme,
        raw_object_key=raw_key,
        notes=notes,
    )


def admin_boundaries(refresh: bool = False) -> Bundle:
    """COD-AB: tabela de P-codes níveis 0-2 (formato novo 'COD.001' + código antigo 'CD10')."""
    cfg = config.HDX_COD_AB
    pkg, meta = _package(cfg["id"], refresh)
    res = _resource(pkg, cfg["resource_name"])
    raw = fetch(res["url"], refresh=refresh)
    key = f"raw/hdx/{pkg['name']}/{raw.retrieved_at[:10]}/{cfg['resource_name']}"
    ds = _dataset(pkg, raw, theme="geo", raw_key=key)

    wb = openpyxl.load_workbook(raw.path, read_only=True, data_only=True)
    areas: list[Area] = []
    for level in cfg["levels"]:
        ws = wb[f"cod_admin{level}"]
        rows = ws.iter_rows(values_only=True)
        header = list(next(rows))
        for row in rows:
            r = dict(zip(header, row))
            if not r.get(f"adm{level}_pcode"):
                continue
            areas.append(Area(
                pcode=r[f"adm{level}_pcode"],
                legacy_pcode=_legacy(level, r),
                admin_level=level,
                name=r[f"adm{level}_name"],
                parent_pcode=r.get(f"adm{level - 1}_pcode") if level else None,
                area_sqkm=round(r["area_sqkm"], 2) if r.get("area_sqkm") else None,
                valid_from=r["valid_from"].date().isoformat() if r.get("valid_from") else None,
                dataset_id=ds.id,
            ))
    return Bundle(datasets=[ds], areas=areas, raw_files=[(key, raw.path), (key.rsplit("/", 1)[0] + "/package_show.json", meta.path)])


def _legacy(level: int, r: dict) -> str | None:
    # O país usa '118' como srcid; o código antigo OCHA do país é 'CD'.
    if level == 0:
        return "CD"
    return r.get(f"adm{level}_srcid")


def population_adm1(refresh: bool = False) -> Bundle:
    """COD-PS 2020 por província. A fonte usa P-codes antigos (CD10...): convertidos depois."""
    cfg = config.HDX_COD_PS
    pkg, meta = _package(cfg["id"], refresh)
    res = _resource(pkg, cfg["resource_name"])
    raw = fetch(res["url"], refresh=refresh)
    key = f"raw/hdx/{pkg['name']}/{raw.retrieved_at[:10]}/{cfg['resource_name']}"
    ds = _dataset(pkg, raw, theme=cfg["theme"], raw_key=key)

    indicators = [
        Indicator(
            id=f"hdx-cod-ps:{code}", dataset_id=ds.id, source_code=col, theme=cfg["theme"],
            name_fr=fr, name_en=en, unit=cfg["unit"], admin_level=1,
        )
        for col, (code, fr, en) in cfg["columns"].items()
    ]
    obs: list[Observation] = []
    with raw.path.open(encoding="utf-8-sig", newline="") as fh:
        for row in csv.DictReader(fh):
            for col, (code, _, _) in cfg["columns"].items():
                val = row.get(col)
                obs.append(Observation(
                    indicator_id=f"hdx-cod-ps:{code}",
                    pcode=row["admin1Pcode"],  # antigo; harmonize.py converte
                    period=cfg["period"],
                    value=float(val) if val not in (None, "", "<Null>") else None,
                ))
    return Bundle(datasets=[ds], indicators=indicators, observations=obs,
                  raw_files=[(key, raw.path), (key.rsplit("/", 1)[0] + "/package_show.json", meta.path)])
