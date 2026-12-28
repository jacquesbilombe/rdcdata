"""Banco Mundial, API v2 (World Development Indicators, source=2).

Duas chamadas no total: dados + nomes em inglês, e a mesma consulta em /fr/ só pelos
nomes em francês. O endpoint de metadados /v2/indicator/ não aceita vários códigos
separados por ';' (testado: erro 120), por isso os nomes vêm da resposta de dados.
"""

from __future__ import annotations

from .. import config
from ..cache import fetch
from ..model import Bundle, Dataset, Indicator, Observation

COUNTRY_PCODE = "COD"  # P-code nível 0 no formato atual da COD-AB


def _get(lang: str, refresh: bool):
    codes = ";".join(config.WB_INDICATORS)
    c = fetch(config.WB_DATA_URL.format(lang=lang, codes=codes), refresh=refresh, suffix=".json")
    body = c.json()
    if not isinstance(body, list) or len(body) < 2:
        raise RuntimeError(f"Resposta inesperada do Banco Mundial: {str(body)[:300]}")
    header, rows = body[0], body[1] or []
    if header.get("pages", 1) != 1:
        # per_page=20000 cobre ~60 anos x 60 indicadores; se um dia não couber, falhar alto.
        raise RuntimeError(f"Resposta paginada ({header}); aumente per_page ou trate paginação.")
    return c, header, rows


def wdi(refresh: bool = False) -> Bundle:
    en, header, rows = _get("", refresh)
    _, _, rows_fr = _get("fr/", refresh)
    names_fr = {r["indicator"]["id"]: r["indicator"]["value"] for r in rows_fr}

    # Um registro de dataset por tema, porque cada tema vive num banco D1 próprio.
    key = f"raw/worldbank/wdi/{en.retrieved_at[:10]}/cod_indicators_en.json"
    datasets = {
        theme: Dataset(
            id="wb-wdi", source="world_bank", title="World Development Indicators",
            landing_url=config.WB_LANDING, api_url=en.url,
            license_id=config.WB_LICENSE[0], license_url=config.WB_LICENSE[1],
            attribution=config.WB_ATTRIBUTION,
            reference_period=None, source_updated=header.get("lastupdated"),
            retrieved_at=en.retrieved_at, theme=theme, raw_object_key=key,
        )
        for theme in {t for t, _ in config.WB_INDICATORS.values()}
    }

    seen: dict[str, Indicator] = {}
    obs: list[Observation] = []
    years = []
    for r in rows:
        code = r["indicator"]["id"]
        theme, unit = config.WB_INDICATORS[code]
        if code not in seen:
            seen[code] = Indicator(
                id=f"wb:{code}", dataset_id="wb-wdi", source_code=code, theme=theme,
                name_en=r["indicator"]["value"], name_fr=names_fr.get(code),
                unit=unit, admin_level=0,
            )
        if r["value"] is None:
            continue
        if r["countryiso3code"] != "COD":
            raise RuntimeError(f"País inesperado na resposta: {r['countryiso3code']}")
        obs.append(Observation(f"wb:{code}", COUNTRY_PCODE, str(r["date"]), float(r["value"])))
        years.append(str(r["date"]))

    for ds in datasets.values():
        ds.reference_period = f"{min(years)}/{max(years)}" if years else None
    missing = set(config.WB_INDICATORS) - set(seen)
    if missing:
        raise RuntimeError(f"Indicadores sem resposta do Banco Mundial: {sorted(missing)}")

    return Bundle(datasets=list(datasets.values()), indicators=list(seen.values()),
                  observations=obs, raw_files=[(key, en.path)])

