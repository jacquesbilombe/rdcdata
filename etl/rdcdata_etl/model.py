"""Estruturas intermediárias do ETL (espelham migrations/0001_init.sql)."""

from __future__ import annotations

from dataclasses import dataclass, field
from pathlib import Path


@dataclass
class Dataset:
    id: str
    source: str
    title: str
    landing_url: str
    api_url: str | None
    license_id: str
    license_url: str | None
    attribution: str | None
    reference_period: str | None
    source_updated: str | None
    retrieved_at: str
    theme: str
    is_historical: int = 0
    raw_object_key: str | None = None
    notes: str | None = None


@dataclass
class Area:
    pcode: str
    legacy_pcode: str | None
    admin_level: int
    name: str
    parent_pcode: str | None
    area_sqkm: float | None
    valid_from: str | None
    dataset_id: str


@dataclass
class Indicator:
    id: str
    dataset_id: str
    source_code: str
    theme: str
    name_fr: str | None
    name_en: str | None
    unit: str | None
    admin_level: int
    name_ln: str | None = None
    name_sw: str | None = None


@dataclass
class Observation:
    indicator_id: str
    pcode: str
    period: str
    value: float | None


@dataclass
class Bundle:
    datasets: list[Dataset] = field(default_factory=list)
    areas: list[Area] = field(default_factory=list)
    indicators: list[Indicator] = field(default_factory=list)
    observations: list[Observation] = field(default_factory=list)
    raw_files: list[tuple[str, Path]] = field(default_factory=list)  # (chave R2, arquivo local)
