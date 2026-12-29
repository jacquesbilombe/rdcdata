# Questions ouvertes (à trancher par des humains)

> Tenue à jour : chaque question tranchée devient une décision (ADR) et sort de cette liste.
> Les numéros entre parenthèses renvoient aux rapports de `docs/01-etat-des-lieux/`.

## Décisions du porteur

1. ~~**rdcdata est-il formellement non commercial ?**~~ Tranchée : oui (ADR 0023, point 1).
2. ~~**Licence des données produites par rdcdata**~~ Tranchée : CC BY 4.0, faits du graphe en CC0 (ADR 0023, point 2).
3. ~~**Statut juridique**~~ Tranchée pour l'instant : projet personnel ; ASBL congolaise à la recherche de financements, étape E9 (ADR 0023, point 11).
4. ~~**Valider les 25 domaines de la taxonomie**~~ Tranchée : validés, taxonomie v1.0.0 (ADR 0023, point 3).
5. **Langues** — tranchée pour le lancement : `fr`, `en`, `ln`, `sw-CD`, validées par le porteur (ADR 0023, point 8). Reste ouvert : relecteurs pour `ktu` et `lua`.
6. ~~**Faits structurés de la couche connaissance en CC0**~~ Tranchée : oui, hors faits issus de sources NC ou SA (ADR 0023, point 2).
7. **Images CC BY / CC BY-SA** : lien seulement (proposé) ou affichage avec attribution ? (12)
8. ~~**Épidémies**~~ Tranchée : par zone de santé, petits effectifs masqués (ADR 0023, point 6).
9. **Élections** — tranchée : résultats CENI et autres sources, y compris par circonscription, avec les contestations, à l'étape E7 (ADR 0023, point 7). Reste ouvert : niveau du bureau de vote.
10. **Financement et relève** — budget d'infrastructure approuvé pour E5 (ADR 0023, point 12) ; relève et financement à l'étape E9.

27. ~~**Classe de licence des indicateurs agrégés DHS**~~ Tranchée : `open`, citation obligatoire, après lecture des conditions (ADR 0023, point 5).
28. ~~**Périmètre du MVP et calendrier**~~ Tranchée : MVP complet, cible fin avril 2027 (ADR 0023, point 13).

## Démarches externes

11. Convention de réutilisation avec l'**INS** — reportée à l'étape E9 (ADR 0023, point 11) ; d'ici là, confirmation écrite demandée à titre personnel (ADR 0024, point 6) (licence, fichiers Excel des annuaires, catalogue NADA) (06, 08, 10).
12. **Avis juridique congolais** — reporté à la recherche de financements (ADR 0023, point 11) ; en attendant, règles de réutilisation de l'ADR 0024 (rapport 13 §6 pour les points que seul un juriste peut trancher). Points à couvrir : ordonnance-loi 26/015 (diffusion par des tiers, visa statistique), Code du numérique art. 13, 15, 17, 186 (06).
13. Demandes écrites : **ACLED**, SIPRI, COW, base de surveillance de la maladie du sommeil ; conventions **SNIS/DHIS2**, **BCC** (scraping interdit) (03, 11).
14. Comité de relecture **éthique** et conseil scientifique : composition (05, 08). Reportés ; en attendant, pas de contenu « élevé » ou « sévère », thèmes sensibles relus par le porteur (ADR 0023, point 11).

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
