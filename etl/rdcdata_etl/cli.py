"""rdcdata-etl: HDX + Banco Mundial → D1/R2 locais.

    uv run --project etl rdcdata-etl            # usa o cache; baixa só o que falta
    uv run --project etl rdcdata-etl --dry-run  # gera SQL/Parquet sem tocar no wrangler
    uv run --project etl rdcdata-etl --refresh  # baixa tudo de novo (6 requisições)
"""

from __future__ import annotations

import argparse
import json

from . import harmonize, load
from .model import Bundle
from .sources import hdx, worldbank


def main() -> None:
    ap = argparse.ArgumentParser(prog="rdcdata-etl")
    ap.add_argument("--refresh", action="store_true", help="ignora o cache e baixa de novo")
    ap.add_argument("--dry-run", action="store_true", help="não chama o wrangler")
    args = ap.parse_args()

    print("1/4 Fontes")
    geo = hdx.admin_boundaries(args.refresh)
    pop = hdx.population_adm1(args.refresh)
    wb = worldbank.wdi(args.refresh)

    print("2/4 Harmonização")
    harmonize.check_areas(geo.areas)
    data = Bundle(
        datasets=pop.datasets + wb.datasets,
        indicators=pop.indicators + wb.indicators,
        observations=pop.observations + wb.observations,
        raw_files=pop.raw_files + wb.raw_files,
    )
    for msg in harmonize.to_current_pcodes(data, geo.areas) + harmonize.coverage(data, geo.areas):
        print("  · " + msg)

    print("3/4 Carga" + (" (dry-run)" if args.dry_run else " em D1/R2 locais"))
    report = load.load_all(geo, data, dry_run=args.dry_run)

    print("4/4 Resumo")
    print(json.dumps(report, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
