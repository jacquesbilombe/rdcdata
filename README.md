# rdcdata.org — protótipo

Portal de dados abertos sobre a RD Congo. Esta é a primeira etapa: o pipeline
**HDX + Banco Mundial → R2/D1**, rodando **só localmente** (D1 e R2 do wrangler local).

## Pré-requisitos
- Node 20+ e `npm install` (instala o wrangler local)
- [uv](https://docs.astral.sh/uv/) (Python 3.12; o ambiente do ETL fica isolado em `etl/.venv`)

## Uso

```bash
npm install
npm run etl        # baixa o que falta (cache em data/cache/), harmoniza e carrega D1/R2 locais
npm run dev        # API em http://127.0.0.1:8787
```

`npm run etl:dry` gera SQL/CSV/Parquet em `data/out/` sem chamar o wrangler.
`uv run --project etl rdcdata-etl --refresh` ignora o cache e baixa de novo: são 6 requisições.

### Endpoints (protótipo)
| Rota | O que devolve |
|---|---|
| `/api/themes` | temas = bancos D1 |
| `/api/areas?level=1` | P-codes (COD-AB): 0 país, 1 províncias (26), 2 territórios/villes |
| `/api/{tema}/datasets` | fonte, licença, atribuição, datas |
| `/api/{tema}/indicators[/{id}]` | indicadores; o detalhe traz licença e fonte |
| `/api/{tema}/observations?indicator=wb:SP.POP.TOTL&pcode=COD&from=2000&to=2025` | série |
| `/files/{chave}` | arquivos brutos/processados no R2 |

## Estrutura

```
migrations/0001_init.sql   esquema: datasets, areas, indicators, observations
wrangler.jsonc             Worker + 3 D1 (population, health, economy) + R2 rdcdata-files
worker/src/index.ts        API pública (Workers + D1 + R2)
etl/rdcdata_etl/
  cache.py                 GET com cache em disco: uma requisição por URL, nunca repetida
  config.py                fontes, indicadores, temas, licenças
  sources/hdx.py           CKAN package_show → COD-AB (P-codes) e COD-PS 2020 (população por província)
  sources/worldbank.py     API v2, WDI: 14 indicadores nacionais numa chamada (+1 em francês)
  harmonize.py             checagens (26 províncias, pais/filhos) e conversão de P-codes antigos
  load.py                  SQL por tema → `wrangler d1 execute --local`; arquivos → `wrangler r2 object put --local`
```

Layout no R2: `raw/{fonte}/{dataset}/{data-do-download}/{arquivo}` e `processed/{tema}/observations.{parquet,csv}`.

## Decisões e o que as embasa
- **Um D1 por tema**: a área de referência (COD-AB) é copiada em cada banco, para que as
  chaves estrangeiras valham dentro de cada um. Limites (doc D1 *Limits*): 10 GB por banco,
  100 KB por statement. Por isso os INSERTs são gerados em lotes de 100 linhas.
- **Somente local**: `load.py` recusa qualquer chamada ao wrangler sem `--local` ou com
  `--remote`. Os `database_id` em `wrangler.jsonc` são marcadores; funcionam localmente
  (a doc não dizia isso; foi testado). `npm run deploy` está bloqueado de propósito.
- **Banco Mundial**: a chamada com vários indicadores separados por `;` exige `source=` e
  aceita até 60 indicadores (doc *API Basic Call Structures*). O endpoint de metadados
  `/v2/indicator/A;B` **não** aceita `;`: foi testado e devolve o erro 120. Os nomes em EN e FR vêm
  então da própria resposta de dados (`/v2/fr/...`). A API devolve `unit` vazio, então a
  unidade está em `config.py`. Licença: CC BY 4.0 (termos de datasets do Banco Mundial).
- **HDX**: API CKAN `package_show`, sem chave. A licença vem de `license_id`/`license_url`
  de cada dataset; as ressalvas (`caveats`) vão para `datasets.notes`.
- **Nomes em LN/SW**: as colunas existem, mas ficam vazias. Precisam de tradutores; não
  geramos traduções automáticas.

## Achados nos dados (para revisão)
1. **P-codes mudaram.** A COD-AB atual (v. 2026-11-26) usa `COD`, `COD.001`… O código antigo
   (`CD`, `CD10`…) ficou em `adm*_srcid` e está guardado em `areas.legacy_pcode`. A COD-PS 2020
   ainda usa os códigos antigos: as 130 observações foram convertidas, sem nenhum órfão.
   ACLED, DHS etc. provavelmente também usam os antigos.
2. **Licença divergente na COD-AB.** Os metadados do HDX dizem CC BY-IGO 3.0, mas as ressalvas
   do próprio dataset dizem "Licence CC BY 4.0: cite CIESIN, Columbia University, MSPHP and
   GRID3". Gravamos a dos metadados; precisa de confirmação.
3. **Totais diferentes.** População 2020: soma das províncias na COD-PS = 103,2 milhões;
   Banco Mundial = 96,0 milhões. O portal deve sempre mostrar a fonte junto do número.
4. COD-PS 2020, Equateur: população feminina = masculina (1 224 568), um provável artefato
   de estimativa. As colunas `*_adulte`/`*_agee` ficaram de fora porque a fonte não define as faixas etárias.

## Licenças
- **Código:** [Apache-2.0](LICENSE).
- **Documentação:** CC BY 4.0.
- **Dados:** cada dataset mantém a licença da fonte, registrada em `datasets.license_id`
  (ex.: CC BY 4.0 no Banco Mundial, CC BY-IGO 3.0 no HDX). Os dados **não** são versionados
  neste repositório (`data/` está no `.gitignore`). Fontes com redistribuição restrita
  (ACLED, ou a parte CC BY-NC do SlaveVoyages) nunca entram no git.

## Próximos passos sugeridos
- Indicador "canônico" (uma página por indicador) que agrupe séries de várias fontes.
- Eixo de períodos históricos e flag `is_historical` (já no esquema) para a parte de história.
- Mover o ETL para Cloudflare Containers + Workflows/Cron (fase de produção, com aprovação).
- Acelerar a carga: hoje cada `wrangler` é um processo separado (~3 min por execução completa).
