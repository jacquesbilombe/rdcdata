# Export mensuel des données de la BCC

> Guide du porteur, préparé le 2026-12-29. Cadre : ADR 0027 (FMI automatisé, BCC à la main) et rapport 13 §3.2.
> Durée estimée : 10 à 15 minutes par mois.

## Pourquoi à la main

Les mentions légales de la BCC (https://www.bcc.cd/mentions-legales) permettent la reproduction « à des fins
d'information, d'étude ou de recherche », avec la source et la date, mais interdisent « l'extraction massive, la
collecte automatisée (crawling ou scraping), l'archivage systématique » et la rediffusion automatisée par scripts.
Le FMI couvre automatiquement la plupart des séries, avec des mois de retard ; l'export manuel ne sert qu'à ce que
seule la BCC publie, ou publie plus tôt.

## Ce que la BCC apporte et le FMI non

| Série | FMI (automatique) | BCC (export manuel) |
|---|---|---|
| Change CDF/USD | mensuel, jusqu'à 2026-01 | **quotidien**, 21 devises, depuis 2017 |
| Taux directeur | mensuel, jusqu'à 2026-06 | mensuel, jusqu'à 2026-11 |
| M2 | absent (le « Broad Money » du FMI n'est pas le M2) | **mensuel, depuis 2007** |
| Base monétaire | jusqu'à 2026-03 | jusqu'à 2026-12 |
| Réserves internationales | jusqu'à 2024-08 | à jour |
| IPC | arrêté en 2017 | à jour (contrôle des chiffres de l'INS) |

## Les cinq exports

Chaque page de https://www.bcc.cd/statistiques a des « Paramètres d'analyse » et deux boutons d'export. Pour
toutes les pages :

- **Transformation** : « Profil par défaut / niveau » (jamais de variation ni d'indice : on veut les niveaux) ;
- **Format** : **CSV** ;
- **Période** : « Toute la série » au premier export ; ensuite « 1 an », pour récupérer les révisions des mois
  précédents.

| N° | Page | Fréquence | Nom du fichier (celui proposé par la page) |
|---|---|---|---|
| 1 | Secteur extérieur → Cours de change (`/statistiques/secteur-exterieur/cours-de-change`) | Quotidien | `cours-de-change.csv` |
| 2 | Secteur monétaire → Taux d'intérêt (`/statistiques/secteur-monetaire/taux-interet`) | Mensuel | `taux-interet.csv` |
| 3 | Secteur monétaire → Situation monétaire (`/statistiques/secteur-monetaire/situation-monetaire`) | Mensuel | `situation-monetaire.csv` |
| 4 | Secteur extérieur → Indicateurs du secteur extérieur (`/statistiques/secteur-exterieur/indicateurs-du-secteur-exterieur`) | Mensuel | `indicateurs-du-secteur-exterieur.csv` |
| 5 | Secteur réel → Inflation / IPC (`/statistiques/secteur-reel/inflation`) | Mensuel | `inflation.csv` |

Garder ces noms : l'ETL les cherche tels quels. Format constaté au premier export : CSV UTF-8 avec BOM, champs
entre guillemets, virgule comme séparateur, point décimal ; montants en milliards (CDF ou USD).

## Où ranger les fichiers

```
data/cache/bcc/
  2026-12-29/                      ← date de l'export (AAAA-MM-JJ) ; premier export, toute la série
  2027-01-05/                      ← exports suivants, fenêtre d'un an
    cours-de-change.csv
    taux-interet.csv
    situation-monetaire.csv
    indicateurs-du-secteur-exterieur.csv
    inflation.csv
    export.yml
```

`data/cache/` n'est pas versionné : les fichiers de la BCC ne sont jamais publiés tels quels ni poussés sur
GitHub. `export.yml` garde la trace de l'export :

```yaml
date: 2027-01-05
par: porteur
fichiers:
  cours-de-change.csv: {page: /statistiques/secteur-exterieur/cours-de-change, frequence: quotidien, periode: 1 an}
  taux-interet.csv: {page: /statistiques/secteur-monetaire/taux-interet, frequence: mensuel, periode: 1 an}
  situation-monetaire.csv: {page: /statistiques/secteur-monetaire/situation-monetaire, frequence: mensuel, periode: 1 an}
  indicateurs-du-secteur-exterieur.csv: {page: /statistiques/secteur-exterieur/indicateurs-du-secteur-exterieur, frequence: mensuel, periode: 1 an}
  inflation.csv: {page: /statistiques/secteur-reel/inflation, frequence: mensuel, periode: 1 an}
remarques: ""
```

## Contrôles après l'export

1. **Ne pas ouvrir puis enregistrer les CSV dans Excel ou LibreOffice** : le tableur peut changer les décimales
   et les dates. Pour les regarder, ouvrir sans enregistrer.
2. Comparer la dernière valeur de chaque fichier avec la valeur affichée en haut de la page (par exemple taux
   directeur 12,50 % en 2026-11, M2 55 734,62 Mds CDF en 2026-12).
3. Noter dans `remarques` tout ce qui surprend : série qui disparaît, colonne renommée, valeur révisée.

## Ce que fait l'ETL

L'adaptateur `bcc.export_manuel` (`etl/rdcdata_etl/sources/bcc.py`, agrégat 13002) :

- lit **tous** les dossiers d'export de `data/cache/bcc/`, du plus ancien au plus récent ; pour une même date,
  la valeur du dernier export l'emporte (révisions) ; **n'appelle jamais `bcc.cd`** ;
- exige `export.yml`, dont la date doit être celle du dossier, et chaque fichier qu'il déclare ;
- s'arrête si une colonne attendue a disparu ou changé de nom ;
- exclut les cours du jour aberrants (plus de 15 % d'écart à la médiane des voisins) et les signale ;
- garde les seules séries déclarées dans le catalogue (source `bcc.statistiques`) ;
- compare les mois communs avec le FMI (taux directeur, base monétaire, change mensuel) et signale tout écart :
  les deux sont affichés, la BCC comme référence (ADR 0027, point 5) ;
- publie ces séries en `link_only` : affichées et citées (« Banque Centrale du Congo », date de publication,
  lien), sans téléchargement en masse ni accès par `/data`.

## Calendrier

- **Premier export** : fait le 2026-12-29 (« Toute la série », cinq pages).
- **Ensuite** : la première semaine de chaque mois, période « 1 an ».
- Un mois oublié n'est pas grave : le suivant rattrape (fenêtre d'un an).

## À ne pas faire

- aucun script, extension de navigateur, robot ou outil d'automatisation sur `bcc.cd` (y compris par un agent
  d'IA qui piloterait le navigateur) ;
- pas d'export d'autres pages « au cas où » (archivage systématique interdit) ;
- pas de dépôt des fichiers bruts ailleurs que dans `data/cache/bcc/`.
