# ADR 0005 — Référentiel territorial versionné à identifiants internes

- Statut : accepté (proposition v2, 2026-12-28, corrigée après la revue indépendante `docs/05-revues/revue-du-plan.md`)
- Décideurs : porteur du projet ; rédigé avec l'appui d'agents de recherche et de revue

## Contexte
La COD-AB 2026 a changé le format des P-codes (CD10 → COD.001, non dérivable) et réattribué six codes de zones de santé ; les codes ISO ont été réutilisés en 2016. La RDC a connu au moins dix découpages depuis 1885. Les zones de santé ne s'emboîtent pas dans les territoires. Le Congo historique déborde les frontières actuelles (royaume Kongo, côte de Loango), et certaines séries portent sur des points (marchés, ports) ou des pays étrangers (diaspora).

## Décision
1. Chaque unité a un **identifiant interne stable et non hiérarchique** : `<pays ISO 3166-1 alpha-2>.<préfixe du type>.<slug>`, ex. `cd.prov.kinshasa`, `cd.zs.barumbu`, `cd.ter.kasongo-lunda` (type connu), `cd.adm2.kasongo-lunda` (niveau 2 de la COD-AB, qui ne distingue pas villes et territoires), `cd.hist.province-orientale-1962`, `cd.marche.gambela`, `ao.hist.cabinda`. Le pays seul : `cd`, `ao`. Le parent n'est **jamais** dans l'identifiant. Homonymes : suffixe numérique `-2`, `-3` (jamais un nom de parent).
2. Tous les codes externes sont dans `unit_code` (système + code + dates + version de la source). **On ne résout jamais un code sans son système.** Pour la COD-AB : `pcode_codab_2026` (format `COD.001`), `pcode_grid3` (codes GRID3 / ministère de la Santé livrés avec l'édition 2026, `CD10`) et `pcode_v01` (édition v01), ce dernier limité au pays et aux provinces : sous ce niveau, le même code v01 a pu désigner une autre unité, et il ne sera enregistré qu'avec la table de correspondance v01 → 2026.
3. Une unité = une extension territoriale ; si les limites changent, nouvelle unité reliée par `territorial_event` et `correspondence` (identité, inclusion, surface, population, expert).
4. **Hiérarchies multiples et extensibles** (`ref_hierarchy`) : ADM, SANTE, INS, ELECT, EDUC, RELIG, MIL, JUD, HIST, MONDE, POINTS ; versions dans `division_version`, appartenance dans `unit_membership`.
5. **Espaces hors RDC et ponctuels** : pays étrangers et régions transfrontalières historiques sous leur préfixe ISO dans les hiérarchies MONDE et HIST ; lieux ponctuels (`geometry_type = 'point'`) dans POINTS, rattachés à l'unité administrative qui les contient.
6. Règle d'emploi : un **pays partenaire** (commerce, diaspora, réfugiés) est une **dimension** (codelist territoriale), pas l'unité de l'observation ; l'unité reste le territoire congolais décrit.
7. Les observations pointent vers `unit_id` dans la géographie de publication d'origine ; une série harmonisée est une série dérivée qui déclare sa méthode.

## Conséquences
Les limites COD-AB sont affichées comme « limites indicatives ». Versions à construire : adm-2015, sante-codab-2026, adm-1988 (fusion exacte), puis 1960-1966 par correspondance experte.

## Sources
Rapport 04 §3 ; loi organique 15/006 ; caveats COD-AB sur HDX ; revue du plan I7, I15, B2.
