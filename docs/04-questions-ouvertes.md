# Questions ouvertes (à trancher par des humains)

> Tenue à jour : chaque question tranchée devient une décision (ADR) et sort de cette liste.
> Les numéros entre parenthèses renvoient aux rapports de `docs/01-etat-des-lieux/`.

## Décisions du porteur

1. **rdcdata est-il formellement non commercial ?** Conditionne l'usage des données NC (D-PLACE, OMS, SlaveVoyages imputé, Meta RWI), de Google Earth Engine et de certaines API (03, 09, 11). Recommandation : non commercial au MVP, sans publicité.
2. **Licence des données produites par rdcdata** (tables de correspondance, harmonisations, faits historiques) : CC BY 4.0 (proposé) ou CC0 ? (06, 11)
3. **Statut juridique** : ASBL congolaise + structure de soutien à l'étranger ? Lieu de résidence du porteur, tutelle (08).
4. **Valider les 25 domaines de la taxonomie** avant de figer les slugs publics (07).
5. **Variété de kikongo** (kikongo ya leta `ktu` proposé) et de tshiluba ; qui traduit et relit (05, 10).
6. **Faits structurés de la couche connaissance en CC0** (exception à CC BY 4.0) pour pouvoir contribuer à Wikidata ? Cela interdit d'y mêler des sources NC (12).
7. **Images CC BY / CC BY-SA** : lien seulement (proposé) ou affichage avec attribution ? (12)
8. **Épidémies** : publier par zone de santé (comme l'OMS) ou seulement par province ? (11)
9. **Élections** : résultats seulement nationaux et provinciaux (proposé, rapport 11 rec. 7) ou aussi par circonscription ? (11, revue M14)
10. **Financement et relève** : coût Workers Paid, temps de relecture humaine (7 à 18 jours-personne par annuaire), personnes de relève (revue §6).

27. **Classe de licence des indicateurs agrégés DHS** : l'API impose la citation, sans clause contre la redistribution des agrégats (03 §2.2) ; le rapport 06 classe DHS en `contractual` tant que les conditions complètes n'ont pas été lues (06 R2, Q5). Vingt des trente indicateurs du MVP en dépendent (feuille de route, E1).
28. **Périmètre du MVP et calendrier** : avec ses portes, le plan place le MVP technique fin avril 2027 ; tenir le T1 2027 demande de réduire le périmètre (feuille de route, §2).

## Démarches externes

11. Convention de réutilisation avec l'**INS** (licence, fichiers Excel des annuaires, catalogue NADA) (06, 08, 10).
12. **Avis juridique congolais** : ordonnance-loi 26/015 (diffusion par des tiers, visa statistique), Code du numérique art. 13, 15, 17, 186 (06).
13. Demandes écrites : **ACLED**, SIPRI, COW, base de surveillance de la maladie du sommeil ; conventions **SNIS/DHIS2**, **BCC** (scraping interdit) (03, 11).
14. Comité de relecture **éthique** et conseil scientifique : composition (05, 08).

## Vérifications techniques restantes

15. Appel d'un Container depuis une étape de Workflow (non documenté) : prototype (02).
16. Statut GA de la réplication en lecture D1 ; accès Basin SQL depuis un Worker (02).
17. Prise en charge d'`Intl` (`fr-CD`, `sw-CD`, `ln`) dans workerd (05, 06).
18. Tokeniseur FTS5 pour le lingala et le swahili ; traitement de l'apostrophe et du trait d'union (02, revue M9).
19. En staging : atomicité d'un fichier `d1 execute --file` en remote, support de `WITHOUT ROWID` et des index partiels (vérifiés seulement en local) (ADR 0022, revue §6).
20. Rang de priorité des codes OBS_STATUS ajoutés en v2.3 (R, X, _U) et liste complète de CL_CONF_STATUS v1.4.
21. ~~Licence de D-PLACE~~ : tranché par le rapport 12 — l'ancien dépôt `dplace-data` est CC BY 4.0, le dépôt actuel `dplace-cldf` et l'Ethnographic Atlas v3.2.1 sont CC BY-NC 4.0 → classe `non_commercial`.
22. Licences GRID3/WOPR, alertes GFW, tourbières, CMIP6, GDACS, CAMS non vérifiées (03, 09).
23. Dates historiques marquées « non vérifié » dans les rapports 04, 05 et 11 : relecture par un historien.
24. Calendrier exact du RGPH-2 (dénombrement annoncé pour juillet 2027) (03, 08).
25. **Requêtes par millésime passé** (`?release=`) : depuis la revue de code, chaque observation garde le millésime où sa valeur est apparue (`first_release` dans l'API) et `observation_revision` les valeurs remplacées : la reconstitution est possible. Reste à décider l'interface (paramètre, coût des requêtes) et à l'implémenter (ADR 0007 point 4).
26. **Licence de la COD-AB** — *tranchée pour l'usage de rdcdata (2026-12-28), confirmation OCHA facultative.* Les métadonnées HDX donnent CC BY-IGO 3.0 : c'est la licence sous laquelle OCHA diffuse le paquet. Les avertissements donnent CC BY 4.0 : c'est la licence des aires de santé GRID3 (CIESIN, Columbia University, MSPHP) dont les limites, noms et codes sont dérivés (champ « methodology »). Il n'y a pas de conflit pour nous : les deux licences autorisent copie, adaptation et usage commercial à condition de citer. On respecte les deux : licence enregistrée CC BY-IGO 3.0 (celle de la diffusion), attribution complète OCHA + CIESIN, MSPHP, GRID3 dans `catalog/sources.yml`, reprise dans chaque réponse de l'API. Reste à demander à OCHA, par le contact du jeu de données sur HDX, si la mention CC BY-IGO est voulue (simple question de cohérence de leurs métadonnées, sans effet sur notre usage). Sources : https://creativecommons.org/licenses/by/3.0/igo/legalcode, https://creativecommons.org/licenses/by/4.0/legalcode, https://data.humdata.org/dataset/cod-ab-cod.
