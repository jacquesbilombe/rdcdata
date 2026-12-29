# ADR 0023 — Décisions de cadrage du MVP (étape E1)

- Statut : accepté (2026-12-29) ; point 11 (règle de prudence) amendé par l'ADR 0024 ; point 4 et annexe amendés par l'ADR 0025 (pauvreté au MVP)
- Décideurs : porteur du projet, décisions prises une à une à partir de la feuille de route
  (`docs/03-feuille-de-route.md`, étape E1) ; rédigé avec l'appui d'agents
- Amende : ADR 0010 (licences), 0015 (langues), 0016 point 4 (élections), 0017 (avis juridique)

## Contexte
L'étape E1 de la feuille de route regroupe les décisions qui figent des identifiants publics, conditionnent des
licences ou fixent le périmètre du MVP. Elles étaient ouvertes dans `docs/04-questions-ouvertes.md` (Q1 à Q10,
Q27, Q28).

## Décision

1. **Projet non commercial** (Q1). Ni publicité, ni vente de données, ni service payant ; financement par dons et
   subventions seulement. Les sources sous licence non commerciale (OMS en partie, FMI, D-PLACE, SlaveVoyages
   imputé, RWI, PA-X) sont admises, toujours dans des paquets séparés des sources ouvertes (ADR 0010). Revenir sur
   cette décision imposerait de retirer ces sources.

2. **Licence des contenus produits par rdcdata** (Q2, Q6). Textes, tables de correspondance et séries
   harmonisées : CC BY 4.0. **Faits structurés de la couche connaissance : CC0**, pour pouvoir contribuer à
   Wikidata ; un fait tiré d'une source non commerciale ou à partage identique n'entre pas dans l'export CC0
   (drapeau d'export de `claim`, ADR 0018).

3. **Taxonomie** (Q4). Les 25 domaines de la v0.2.0 sont validés tels quels ; leurs slugs sont figés et la
   taxonomie passe en v1.0.0. Thèmes et sous-thèmes peuvent encore s'ajouter.

4. **Indicateurs provinciaux du MVP** (rapport 03 §2.17). Les 30 retenus par le rapport, sauf E1 (incidence de la
   pauvreté, ECVM 2024), disponible seulement en PDF : il passe à l'étape E8. Il est remplacé par la réserve R2
   (prix moyen d'un panier alimentaire sur les marchés du PAM). Liste en annexe.

5. **Indicateurs agrégés DHS : classe `open`, citation obligatoire** (Q27). Les conditions de l'API, lues le
   2026-12-29 (https://api.dhsprogram.com/html/terms.cfm), imposent seulement une citation sur « any application,
   website, tool or document » qui reçoit ses données. Les conditions générales
   (https://dhsprogram.com/data/terms-of-use.cfm) portent sur les jeux de microdonnées téléchargés : pas de
   redistribution des microdonnées, pas d'usage commercial. rdcdata n'utilise pas de microdonnées DHS et il est non
   commercial (point 1). Les agrégats de l'API peuvent donc être téléchargés et servis par l'API, avec la citation
   fournie par `https://api.dhsprogram.com/rest/dhs/info/citation`.

6. **Épidémies par zone de santé** (Q8), comme l'OMS : petits effectifs masqués (statut de confidentialité),
   aucun cas individuel, date du bulletin toujours affichée. Les séries hebdomadaires arrivent avec l'extraction
   documentaire (E8) ; le MVP ne contient que le catalogue des épisodes.

7. **Élections et neutralité** (Q9). À l'étape E7, rdcdata présente les résultats de la CENI et ceux des autres
   sources (Cour constitutionnelle, missions d'observation), y compris par circonscription, côte à côte, avec les
   contestations et les contre-arguments documentés. Le niveau du bureau de vote n'est pas décidé. Principe valable
   pour tout le projet : **rdcdata montre des données sans prendre position ; les conclusions appartiennent à
   l'utilisateur.** Il précise la neutralité de l'ADR 0017 et la règle de l'ADR 0011 (les divergences entre sources
   sont affichées, jamais arbitrées).

8. **Langues au lancement** (Q5, ADR 0015). Interface et pages principales en `fr`, `en`, `ln` et `sw-CD`.
   Traduction : brouillon par un modèle de langue, relecture croisée par des agents, **validation finale par le
   porteur**, locuteur des quatre langues ; cette validation tient lieu de la relecture humaine exigée par
   l'ADR 0015. Un terme sans équivalent reste en français (emprunt) et est noté dans le glossaire. `ktu` et `lua`
   attendent d'autres relecteurs (E7).

9. **Format des nombres** (rapport 05 Q6, 06 R21). Français, lingala et swahili : convention `fr-CD`
   (`1 234 567,8`, espace fine insécable pour les milliers, virgule décimale). Anglais : `1,234,567.8`.

10. **Contour national** (rapport 04 §5.9). Superficies, densités et cartes reposent sur la variante `_em` de la
    COD-AB 2026, qui garde le contour v01 : les lacs frontaliers restent dans les provinces, et les superficies
    restent comparables à la superficie officielle du pays (2 345 409 km²). La source de chaque superficie est
    indiquée.

11. **Statut juridique et démarches** (Q3, Q12 ; amende l'ADR 0017). rdcdata est mené pour l'instant comme un
    projet personnel du porteur, sans entité et sans avis juridique. Une ASBL de droit congolais sera créée quand
    le projet cherchera des financements (étape E9) ; la convention INS, le conseil scientifique et l'avis
    juridique attendent ce moment. Tant qu'aucun comité de relecture n'existe, les contenus de sensibilité
    « élevée » ou « sévère » ne sont pas publiés (ADR 0016 point 9) et les thèmes statistiques signalés sensibles
    sont relus par le porteur. **Règle de prudence en attendant** : le site publié ne redistribue que des sources dont la licence
    l'autorise expressément. Les chiffres tirés de documents sans licence (PDF de l'INS, des ministères, de la CENI
    hors données publiées) ne sont pas publiés.

12. **Budget** (Q10). Environ 60 à 150 US$ par an au MVP, approuvé en principe pour l'étape E5 : Workers Paid
    (5 US$ par mois), domaine `rdcdata.org` comme zone Cloudflare, Zero Trust gratuit. Le porteur souscrit
    lui-même et configure les alertes de facturation.

13. **Calendrier** (Q28). MVP complet (30 indicateurs, histoire, carte), cible fin avril 2027 ; c'est un objectif,
    pas une échéance.

## Conséquences
- La porte de mise en ligne de la feuille de route ne demande plus l'avis juridique ni une entité : elle demande
  l'accord explicite du porteur et le respect de la règle de prudence (point 11).
- ADR 0015 : `ln` et `sw-CD` sont au lancement, validés par le porteur.
- ADR 0016 point 4 : le niveau circonscription est admis à l'étape E7, avec toutes les sources et les
  contestations.
- Le catalogue reçoit une fiche de source et une licence DHS à l'étape E2 ; la collection `profils-provinciaux`
  s'y construit à mesure que les agrégats du MVP sont créés.
- Questions ouvertes closes : Q1 à Q4, Q6, Q8, Q10, Q27, Q28 ; Q5, Q9 et Q12 partiellement (voir la liste).

## Sources
`docs/03-feuille-de-route.md` (E1) ; rapports 03 §2.2 et §2.17, 04 §5.9, 05 Q6, 06 R2, R7 et R21, 08 R12 et §5,
11 R7, 12 R5 ; conditions DHS citées au point 5.

## Annexe — Indicateurs provinciaux du MVP

| Domaine | Indicateurs | Source principale |
|---|---|---|
| Population (10) | P1 population totale ; P2 densité ; P3 part des 0-14 ans ; P4 indice synthétique de fécondité ; P5 âge médian au premier mariage ; P6 enfants avec acte de naissance ; P7-P8 alphabétisation des femmes et des hommes ; P9 taux net de fréquentation du primaire ; P10 personnes déplacées internes | COD-PS, COD-AB, WorldPop, EDS 2023-24, OIM DTM |
| Santé (13) | S1-S3 mortalité néonatale, infantile, infanto-juvénile ; S4 vaccination complète ; S5-S6 retard de croissance, émaciation ; S7 accouchement assisté ; S8 4 consultations prénatales ou plus ; S9 contraception moderne ; S10 ménages avec une MII ; S11 paludisme ; S12 établissements de santé pour 10 000 habitants ; S13 nombre de zones de santé | EDS 2023-24, Malaria Atlas Project, GRID3, COD-AB |
| Économie (7) | E2 population du quintile le plus pauvre ; E3 électricité ; E4 eau améliorée ; E5 assainissement amélioré ; E6 perte de couvert arboré ; E7 luminosité nocturne ; R2 prix moyen d'un panier alimentaire | EDS 2023-24, Hansen GFC, VIIRS, PAM |

Les indicateurs P10 (et, s'ils sont un jour pris en réserve, R1 et R3) relèvent de thèmes sensibles et passent par
la relecture prévue à l'étape E2.
