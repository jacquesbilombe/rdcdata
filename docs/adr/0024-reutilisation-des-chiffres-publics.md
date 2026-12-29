# ADR 0024 — Réutilisation des chiffres publics congolais sans entité juridique

- Statut : accepté (2026-12-29) ; point 2 amendé pour l'INSP par l'ADR 0026
- Décideurs : porteur du projet (demande de vérification de l'INS et des ministères) ; rédigé avec l'appui
  d'agents de recherche
- Amende : ADR 0023, point 11 (règle de prudence)

## Contexte
L'ADR 0023 (point 11) mène rdcdata comme un projet personnel, sans ASBL ni avis juridique avant la recherche de
financements. Elle posait une règle de prudence : ne publier que des sources sous licence expresse, aucun chiffre
tiré d'un document sans licence. Le porteur a demandé de vérifier si cette règle était nécessaire.

La vérification (rapport 13) conclut :
- aucun texte lu n'exige une personne morale pour obtenir ou republier des chiffres publics ;
- l'art. 7 de l'ordonnance-loi 86-033 exclut les actes officiels du droit d'auteur, mais protège les publications
  des pouvoirs publics ; un chiffre brut n'est pas une œuvre ; l'art. 24 permet la citation avec la source ;
- le Code du numérique oblige les administrations à publier ou communiquer leurs documents (art. 169), sans
  régler la réutilisation ;
- l'ordonnance-loi 26/015 (statistique, 2026) crée un « visa statistique » dont la portée est inconnue (texte non
  trouvé) ;
- l'INS publie désormais ses indicateurs sur `ins.gouv.cd`, avec export CSV et Excel, sous la seule mention
  « Tous droits réservés » ; l'ITIE-RDC publie ses données sous ODC-By ; la BCC permet la reproduction non
  commerciale avec citation mais interdit la collecte automatisée.

La règle de l'ADR 0023 écartait donc, sans base juridique, des données publiées par leur producteur pour être
consultées.

## Décision
1. **Sources sous licence ouverte** (ITIE-RDC, ITIE, DHS, organisations internationales…) : publiées selon leur
   licence (ADR 0010).
2. **Chiffres publiés par un organisme public congolais sans licence** (INS, ministères, INSP, CENI) : publiés
   comme faits, dans le format de rdcdata, avec la source, le lien et la date de consultation, la mention
   « droits réservés à la source » et la classe de licence `unknown` / `link_only` déjà prévue par l'ADR 0010.
   Concrètement :
   - pas de copie ni de miroir des documents eux-mêmes (PDF, classeurs, mise en page) : on renvoie à la source ;
   - pas de téléchargement en masse de ces séries (`/data` et `/files` répondent 403, ADR 0019) ;
   - pas de série reproduisant la totalité d'une publication (un annuaire entier, par exemple) : on prend les
     indicateurs dont on a besoin ;
   - les chiffres extraits d'un PDF passent par la chaîne de contrôle de l'étape E8 avant publication.
3. **Conditions explicites d'une source** : toujours respectées, même si elles sont plus strictes que la loi.
   BCC : téléchargement manuel de séries choisies, aucune collecte automatisée ; pour l'automatisation, le FMI
   (SDMX) ou le portail de l'INS.
4. **Jamais « statistique officielle »** : rdcdata ne présente aucun chiffre comme statistique officielle ni sous
   le sceau d'un organisme (ordonnance-loi 26/015 ; ADR 0017). La source officielle est nommée ; le chiffre est
   « publié par l'INS », pas « statistique officielle de rdcdata ».
5. **Retrait sur demande** : une source qui demande le retrait de ses chiffres est retirée sous 7 jours, et la
   demande est notée publiquement sur `/sources`.
6. **Demande de confirmation** : le porteur peut écrire à titre personnel à l'INS (et à d'autres producteurs)
   pour confirmer que la réutilisation avec citation est permise. Une réponse écrite fait passer la source en
   licence explicite. Cette démarche ne demande pas d'ASBL.
7. **Ce qui attend une entité ou une convention** (étape E9) : accès au SNIS/DHIS2 et republication de la santé de
   routine ; collecte automatisée à la BCC ; tableaux plus fins que la province et données non publiées de l'INS
   (projections, RGPH-2) ; microdonnées (jamais redistribuées en tout état de cause).

## Conséquences
- La porte de mise en ligne demande le respect de cette décision (points 2 à 5) au lieu de la règle de prudence.
- La pauvreté par province (ECVM 2024, publiée par l'INS sur `ins.gouv.cd`) peut revenir au MVP, à côté des prix
  du PAM ; la période de référence est à confirmer contre le rapport ECVM.
- Les transferts aux provinces (`budget.gouv.cd`, PDF) restent en E8, faute de chaîne d'extraction, mais ne sont
  plus bloqués juridiquement.
- Le cadastre minier et les recettes extractives (ITIE-RDC, ODC-By) entrent dans le catalogue comme sources
  ouvertes.
- Risque résiduel : la portée du visa statistique (26/015) et la valeur d'un « Tous droits réservés » sans
  conditions publiées ; l'avis juridique (E9) les tranchera. Le risque pénal principal d'un portail de données
  reste l'accusation de fausse information (Code du numérique, art. 360) : d'où la citation systématique et la
  correction publique des erreurs.

## Sources
Rapport `docs/01-etat-des-lieux/13-sources-publiques-congolaises.md` ; ordonnance-loi 86-033, art. 4, 7, 24
(https://www.wipo.int/wipolex/fr/text/492193) ; Code du numérique, art. 169-170 ; décret 09/45, art. 4 ;
mentions légales de la BCC (https://www.bcc.cd/mentions-legales) ; politique de données ouvertes de l'ITIE-RDC
(2017) ; https://ins.gouv.cd/statistiques.
