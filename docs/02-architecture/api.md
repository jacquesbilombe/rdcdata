# API publique v1 — référence

Décisions : [ADR 0019](../adr/0019-api-publique.md). Code : [`apps/api/src/`](../../apps/api/src/).
État : **local uniquement** (`npm run dev`). La description OpenAPI reste à écrire (feuille de route, phase 1).

## Conventions
- Chemins et champs en anglais (ADR 0002) ; contenus en français ; `?lang=en|ln|sw-CD|ktu|lua` pour les libellés
  traduits (repli sur le français si la traduction manque). Aujourd'hui, seuls les libellés anglais de la taxonomie
  sont chargés (statut « à relire ») ; les titres d'agrégats n'ont pas encore de traduction.
- Lecture seule : `GET`, `HEAD`, `OPTIONS` ; CORS ouvert ; `cache-control: public, max-age=300`.
- Erreurs : `{"error": {"status": 404, "message": "…"}}` ; 400 pour un paramètre invalide (catégorie inconnue,
  langue non prise en charge, entier mal formé, chemin mal encodé) ; 403 si la licence d'une source interdit la
  redistribution en masse (`redistribution` = `link_only` ou `none`, ADR 0010).
- Licences : chaque réponse de données et chaque fiche d'agrégat portent `attribution` et `licences` ; le CSV les
  rattache par des en-têtes `Link` (`rel="describedby"` vers la fiche, `rel="license"`). Les listes de métadonnées
  (thèmes, territoires, vocabulaires) sont produites par rdcdata.
- Pagination : `limit` et `offset` ; la réponse donne `count` et `next` (lien de la page suivante, ou `null`).
- Couches séparées (ADR 0003) : la statistique contemporaine sous `/v1/aggregates`, l'histoire sous
  `/v1/history/…` (chaque réponse porte `"status": "historical_reference"`), la connaissance sous `/v1/knowledge/…`.
  Demander un agrégat dans la mauvaise branche renvoie 404 avec le bon chemin.

## Points d'accès

| Chemin | Réponse |
|---|---|
| `/` | description de l'API et liste des points d'accès |
| `/v1/themes?level=&parent=&lang=` | taxonomie (domaines, thèmes, sous-thèmes), couches, nombre d'agrégats |
| `/v1/themes/{id}` | fiche d'un thème : cibles ODD, enfants, agrégats |
| `/v1/aggregates?theme=&db=&lang=` | agrégats statistiques ; `theme` filtre aussi les sous-thèmes (`population` inclut `population.*`) |
| `/v1/aggregates/{id}` | fiche complète : variables, dimensions et catégories, niveaux, sources et licences, notes, millésime courant, liens d'export |
| `/v1/aggregates/{id}/data` | observations (voir ci-dessous) |
| `/v1/history/aggregates[/{id}[/data]]` | mêmes formes, pour les agrégats de la base histoire |
| `/v1/periods` (alias `/v1/history/periods`) | périodes historiques (EDTF + bornes numériques) |
| `/v1/territories?level=&division=&parent=&q=` | unités territoriales (paginé) |
| `/v1/territories/{id}` | fiche : codes externes datés, noms, appartenances, nombre d'enfants par niveau |
| `/v1/territories/resolve?system=&code=[&all=true]` | code externe → identifiant interne (`system` obligatoire) ; attributions en vigueur, ou toutes avec `all=true` |
| `/v1/territories/systems` | systèmes de codes connus (`pcode_codab_2026`, `pcode_grid3`, `pcode_v01` pour le pays et les provinces, `iso3166_1`, `m49`) |
| `/v1/sources[/{id}]` | sources, citation, attribution, licence ; fichiers téléchargés et agrégats alimentés |
| `/v1/licences` | licences et conditions de redistribution |
| `/v1/releases?aggregate=` · `/v1/releases/{id}` | millésimes ; le détail donne l'exécution ETL et les fichiers d'entrée (provenance) |
| `/v1/vocabularies[/{name}]` | vocabulaires : `obs-status`, `conf-status`, `data-nature`, `periodicity`, `unit-of-measure`… |
| `/v1/knowledge/entities?kind=` | fiches de connaissance **publiées** uniquement |
| `/v1/knowledge/entities/{id}[/claims\|/estimates]` | fiche, assertions citées, estimations (bilans avec intervalle). Une unité plus fine que `min_geo_level` de la fiche est retirée (`unit_id: null`, `unit_withheld: true`, ADR 0016) |
| `/files/{clé}` | exports immuables des millésimes (R2) : `agregats/{id}/{version}/observations.{parquet,csv}`, `datapackage.json` |

Les fichiers bruts des sources ne sont pas servis par l'API : leur redistribution dépend de chaque licence (ADR 0010).

## Données d'un agrégat

```
/v1/aggregates/1001/data?SEXE=F,M&AGE=_T&level=ADM1&from=2015&to=2020&format=csv
```

| Paramètre | Effet |
|---|---|
| `variable=code[,code]` | variables de l'agrégat (code, pas l'identifiant numérique) |
| `<DIMENSION>=code[,code]` | catégories, par identifiant de dimension (`SEXE`, `AGE`…) ; codes SDMX (`_T` = total) |
| `unit=id[,id]` | identifiants internes (`cd.prov.kinshasa`) — jamais des P-codes : utiliser `resolve` |
| `level=ADM1` (`division=adm-2015`) | toutes les unités d'un niveau |
| `from`, `to` | années, bornes incluses ; une période appartient à l'année qui contient son milieu (`2020-W01`, commencée le 30/12/2019, est en 2020) |
| `format=json\|csv` | JSON par défaut ; le CSV est paginé comme le JSON (en-tête `Link: rel="next"`) |
| `limit` (≤ 10 000), `offset` | pagination, 1 000 par défaut ; un paramètre vide (`SEXE=`) est ignoré |

Chaque observation porte : `variable`, `series`, une colonne par dimension (`SEXE`, `AGE`…), `unit`, `unit_name`,
`period`, `value`, `value_code`, `published_value` (si différente), `status` (SDMX `OBS_STATUS`), `flags`,
`lower_bound`, `upper_bound` et `first_release`, le millésime où la valeur est apparue. La réponse JSON donne aussi
le millésime courant (`release`), `attribution`, `licences`, `next` et `full_export` (Parquet complet).

Les exports complets d'un millésime (`/files/agregats/{id}/{version}/observations.parquet|csv`) ont les mêmes
colonnes, sans `first_release` (le fichier entier est un millésime), et sont décrits par `datapackage.json`.

## Limites connues
- Pas encore de requête par millésime passé (`?release=`) : les données nécessaires sont conservées
  (`first_release`, `observation_revision`), l'interface reste à faire (ADR 0007, question ouverte 25).
- Pas de vue « cube » (ADR 0019) ni d'export SDMX-CSV (phase 2).
- Pas de cache edge versionné (KV) tant que l'API n'est pas déployée.
