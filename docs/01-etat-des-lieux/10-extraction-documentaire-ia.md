# 10 — Extraction documentaire (PDF, scans, archives) et usage responsable de l'IA

> Mission 10 de l'état des lieux de rdcdata.org. Rédigé le 2026-12-28.
> Convention : **[doc]** = confirmé par la documentation officielle citée, lue pendant cette mission ;
> **[éditeur]** = chiffre publié par l'éditeur de l'outil lui-même (benchmark « maison », non indépendant) ;
> **[secondaire]** = vu seulement dans un résultat de recherche ou une source tierce ;
> **[déduit]** = inférence de l'auteur, non vérifiée ; **[mesuré]** = mesure faite pendant cette mission.
> Aucune commande `wrangler --remote`, aucun déploiement, aucun appel payant à une API d'IA n'a été fait.
> Une seule ressource de données a été téléchargée : le fichier de métriques public de NLLB-200 (13 Ko),
> pour lire les scores par langue (§2.6).
> Rapports liés : 02 (plateforme Cloudflare), 06 (gouvernance, licences, provenance PROV-O).

---

## 1. Résumé

1. Le différenciateur de rdcdata.org repose sur une chaîne **« PDF → tableau vérifié »**. Le principe : **deux extractions indépendantes**, une comparaison cellule par cellule, des **contrôles arithmétiques** (totaux), puis une **revue humaine obligatoire** avant publication. Les modèles de langage servent de **deuxième lecteur**. Ils ne font jamais foi seuls.
2. **PDF natifs** (INS récents, BCC, rapports d'agences de l'ONU) : **Docling** (MIT, modèle de tableaux TableFormer, coordonnées de chaque cellule) en méthode A, **pdfplumber** ou **Camelot** (MIT) en méthode B. Tout tourne sur CPU, dans un Container Cloudflare.
3. **Scans** (archives coloniales, vieux annuaires, Journal officiel ancien) : l'OCR classique reste faible sur les **« vieux scans »**. Même les meilleurs outils plafonnent à environ 48-50/100 dans olmOCR-Bench. Les modèles vision-langage **inventent ou « normalisent » des contenus** de façon silencieuse. Les scans exigent donc une double extraction : **Docling ou PaddleOCR** d'un côté, **VLM** (Claude ou Gemini, offre payante) de l'autre, avec une revue humaine de **toutes** les divergences.
4. **Cloudflare** : `toMarkdown` de Workers AI **ne fait pas d'OCR**. Pour les PDF, il lit seulement la couche texte ou la structure balisée (*tagged PDF*). Pour les images, il produit une **description**, pas une transcription. Il est donc inutile pour les tableaux. Les **Containers n'ont pas de GPU**. Les **Workflows** offrent `step.waitForEvent` (jusqu'à 5 ans), adapté à une file de revue humaine.
5. Le coût machine est négligeable : de l'ordre de **3 à 10 $ de LLM** par annuaire de 400 pages en mode batch [déduit]. **Le coût réel est le temps humain** : environ **7 à 10 jours-personne** pour un annuaire natif et **12 à 18** pour un annuaire scanné. Ces chiffres sont à recalibrer après un pilote.
6. **Traduction** : NLLB-200 obtient un chrF++ de 45 environ pour FR→lingala, contre 67 pour EN→FR, et de 34 environ pour EN→tshiluba [mesuré sur le fichier officiel]. Les LLM généralistes font en moyenne **moins bien** que la traduction automatique spécialisée sur les langues africaines (AfroBench). Conséquence : traduction automatique **uniquement en brouillon**, relue par des locuteurs. Le kikongo et le tshiluba restent **entièrement humains** au départ.
7. **Politique IA** (§3, R12) : aucun chiffre produit par l'IA, chaque valeur reliée à une cellule source, aucune publication sans relecteur nommé, pas d'offre gratuite qui réutilise les données envoyées, pas de modèles sous licence non commerciale en production.

---

## 2. Constats détaillés

### 2.1 Le corpus : types de documents, emplacements, conditions de réutilisation

| Famille | Exemples | Où (constaté) | Nature probable | Réutilisation |
|---|---|---|---|---|
| **Annuaires statistiques INS** | Annuaire statistique RDC 2014 (lancé en oct. 2015, « 20 ans après » le précédent) ; **Annuaire 2020** (publié le 18/10/2021, PDF d'environ 19,8 Mo, appui de la BAD) | PNUD RDC (https://www.undp.org/fr/node/222216 **[secondaire : 403 à la lecture]**) ; MediaCongo pour 2014 **[secondaire]** | PDF natif [déduit, à vérifier] | Non déclarée. Rapport 06 : les publications de l'INS sont probablement protégées par le droit d'auteur (ordonnance-loi 86-033), d'où le besoin d'une **convention avec l'INS** |
| **Site de l'INS** | Le rapport EDS-RDC III cite `ins-rdc.org` ; une autre édition cite `ins.cd` **[secondaire]** | `www.ins.cd` : **DNS introuvable** ; `ins-rdc.org` : **403** à la lecture automatique | — | **Inaccessible** pendant la mission |
| **Enquêtes ménages** | ECVM 2024 (rapport final, hébergé par le PNUD) ; EDS-RDC III 2023-2024 (DHS Program) ; RGE (recensement des entreprises) | undp.org ; dhsprogram.com ; caid.cd **[secondaire]** | PDF natifs. Pour l'EDS, des **microdonnées et une API** existent en dehors du PDF (à traiter par la mission « sources ») | Variable. Toujours préférer la source machine-lisible au PDF |
| **Banque centrale du Congo** | « Condensés d'informations statistiques » (hebdomadaires), notes de conjoncture, publications | https://www.bcc.cd/ **[doc : page lue]**. Pied de page « Tous droits réservés » ; mentions légales non lues | PDF natifs [déduit] | **Non déclarée** : à demander |
| **Historique BCC** | *Condensé d'informations statistiques* (époque Banque du Zaïre) ; *Bulletin trimestriel* à partir de 1979 | Catalogue de la bibliothèque de l'AfricaMuseum (exemplaires papier) **[secondaire]** | **Papier uniquement** : numérisation à prévoir | Droit d'auteur à vérifier |
| **Journal officiel RDC** | Numéros de 2003 à 2016 (exemples) | Archives PDF sur `leganet.cd/Legislation/JO/{année}/…` **[secondaire]** (certificat TLS invalide à la lecture) ; site officiel `journalofficiel.cd` / `jordc.cd`. Selon ses CGU, les publications en ligne ont la même valeur que le papier **[secondaire]** | Mélange de natifs et de scans [déduit] | Actes officiels probablement exclus du droit d'auteur (art. 28, rapport 06) **[secondaire]** |
| **Bulletin officiel du Congo belge** | BOCB 1885-1959 (et 1960) | **Académie royale des sciences d'outre-mer (KAOW/ARSOM)** : PDF en accès libre, environ 6 pages de liste, projet mené avec l'IFA (https://kaowarsom.be/en/digital-library/digitised-sources/bulletin-officiel-du-congo-belge) **[doc : page lue]**. Quelques volumes (1908, 1886) en **accès intégral sur HathiTrust** via l'Online Books Page **[doc]**. Volumes de 1909 et 1912 numérisés par la SUB Hambourg, sous **Public Domain Mark 1.0**, sur la Deutsche Digitale Bibliothek **[secondaire]** | Scans. Présence d'une couche OCR inconnue | KAOW : licence **non indiquée** (« Copyright © KAOW ») : à demander via leur formulaire. SUB Hambourg : domaine public |
| **Rapports annuels coloniaux** | *Rapport sur l'administration du Congo belge* (ex. année 1921), présentés aux Chambres | `lachambre.be/digidoc/DPS/…` **[secondaire]**. Le PDF testé dépasse 10 Mo (non lu) | Scans parlementaires | Documents parlementaires : réutilisation à vérifier |
| **Annuaires du Congo belge** | *Annuaire statistique de la Belgique et du Congo belge* (39 vol., 1911-1959) ; *Bulletin annuel des statistiques du Congo belge* ; *Rapport annuel* | Library of Congress (notice seule) ; AfricaMuseum (papier) ; HathiTrust « **US access only** » pour le *Rapport annuel* **[doc : Online Books Page]** | Scans ou papier | Voir HathiTrust ci-dessous |
| **Archives africaines** | Inventaires AIMO, AGRI… | Archives de l'État en Belgique (`arch.be/docs/invent/archives-africaines/…`) **[secondaire]** | Inventaires PDF. Fonds non numérisés pour l'essentiel [déduit] | Consultation sur place |

**Conditions des grandes bibliothèques numériques**

- **HathiTrust** : le code de droits `pdus` signifie « domaine public **uniquement vu depuis les États-Unis** ». Depuis une adresse IP non américaine, les ouvrages publiés hors des États-Unis entre environ 95 et 125 ans auparavant ne s'ouvrent pas. Les guides consultés donnent des **dates limites contradictoires** **[secondaire]** (https://hathitrust.org/copyright, https://cdlib.org/services/consortial-partnerships/hathitrust/hathitrust-rights-copyright-issues/). La page officielle des conditions renvoie **403** à la lecture automatique. → [déduit] Une partie du corpus colonial postérieur à 1900 ne sera pas accessible en accès intégral depuis la RDC ou l'Europe.
- **Gallica (BnF)** : la réutilisation **non commerciale est libre et gratuite** avec la mention « Source gallica.bnf.fr / BnF ». La réutilisation **commerciale est soumise à redevance** (minimum 3 € HT) **[secondaire : bnf.fr, Assemblée nationale]** (https://www.bnf.fr/fr/faire-une-utilisation-commerciale-dune-reproduction). La page Gallica des conditions renvoie **403**. → [déduit] rdcdata (non commercial, Apache-2.0 pour le code) peut réutiliser des *données extraites*. La redistribution des **images de pages** sous une licence ouverte permettant l'usage commercial (CC BY) poserait problème.
- **KBR, Internet Archive, Google Books** : aucune notice pertinente trouvée pour les séries ciblées pendant la mission. Aucune condition lue. **Non vérifié.**

**PDF natif ou scan : un triage automatique est nécessaire.** Un PDF natif contient une couche texte (`pdfplumber` expose chaque caractère avec `x0, x1, top, bottom`) **[doc]** (https://github.com/jsvine/pdfplumber). Un scan n'en a pas, ou a une couche OCR ancienne de qualité inconnue. Les fichiers mixtes sont fréquents (pages de garde natives, tableaux scannés). Le triage doit donc se faire **page par page** [déduit].

### 2.2 État de l'art des outils non génératifs

| Outil | Licence | Ce qu'il fait | Points clés (sources) |
|---|---|---|---|
| **pdfplumber** | MIT | Tableaux par lignes tracées ou alignement du texte (`lines`, `lines_strict`, `text`, `explicit`), coordonnées des caractères, débogage visuel (`debug_tablefinder`) | « Works best on machine-generated, rather than scanned, PDFs ». **Pas d'OCR** **[doc]** https://github.com/jsvine/pdfplumber |
| **Camelot** | MIT | Analyseurs `lattice`, `stream`, `network`, `hybrid`, plus `ml` (neuronal) ; `flavor="auto"` | Rapport de qualité par tableau : *accuracy*, *whitespace*, *confidence*. Les scans demandent `camelot-py[ml,ocr]` avec `flavor="ml"`. Moteur pdfium sans dépendance système **[doc]** https://github.com/camelot-dev/camelot |
| **tabula-java** | MIT | Modes `lattice` (`-l`) et `stream` (`-t`), sur la JVM | Copyright 2014-2020, CI sur travis-ci.org : maintenance incertaine **[doc / déduit]** https://github.com/tabulapdf/tabula-java |
| **PyMuPDF** | **AGPL** ou commerciale (Artifex) | Rendu, texte et tableaux très rapides, passerelle Tesseract | Benchmarks rapides **[éditeur]**. L'AGPL est à éviter dans un dépôt Apache-2.0 qui pourrait l'embarquer [déduit] https://pymupdf.readthedocs.io/en/latest/about.html |
| **Docling (IBM / LF AI)** | **MIT** | Mise en page, ordre de lecture, **structure des tableaux** (TableFormer, modes `FAST` et `ACCURATE`, `do_cell_matching`), OCR intégrable (Tesseract, RapidOCR, SuryaOCR…), VLM GraniteDocling, **exécution locale** | **`DoclingDocument` conserve la provenance** : `ProvenanceItem{page_no, bbox, charspan}`. **`TableCell{bbox, row_span, col_span, start/end_row_offset_idx, start/end_col_offset_idx, column_header, row_header, text}`** **[doc]** https://docling-project.github.io/docling/, https://docling-project.github.io/docling/reference/docling_document/ ; mode ACCURATE par défaut **[secondaire]** (catalogue de modèles) |
| **Marker** (Datalab) | Code Apache-2.0. **Poids OpenRAIL-M modifiés** : gratuits pour la recherche, l'usage personnel et les structures sous 5 M$ de financement ou de revenus | PDF vers Markdown/JSON/HTML ; `TableConverter` ; `--use_llm` (Gemini, Claude, OpenAI, Ollama…) | Tableaux selon OmniParseBench **[éditeur]** : Marker `vllm` 78,3 ; docling 72,0 ; LlamaParse 92,6 https://github.com/datalab-to/marker |
| **Surya** (Datalab) | Idem Marker ; **interdiction d'un usage qui concurrence l'API Datalab** | OCR (90+ langues), mise en page, tableaux en HTML (`rowspan`/`colspan`) | Modèle d'environ 0,69 Md de paramètres ; GPU NVIDIA ou CPU via llama.cpp **[doc]** https://github.com/datalab-to/surya |
| **PaddleOCR 3.x** (PP-OCRv6, PP-StructureV3, PaddleOCR-VL-1.8) | **Apache-2.0** | OCR « 100+ langues » (46 langues latines dans PP-OCRv6) ; PP-StructureV3 donne les **coordonnées des cellules** ; VL fusionne les tableaux sur plusieurs pages | OmniDocBench v1.6 : 97,44 **[éditeur]** https://github.com/PaddlePaddle/PaddleOCR |
| **docTR** (Mindee) | Apache-2.0 | Détection puis reconnaissance ; `detect_tables=True` reconstruit une grille | Hiérarchie Page > Bloc > Ligne > Mot exportable en JSON. Couverture du français non affichée dans le README **[doc]** https://github.com/mindee/doctr |
| **Tesseract** | Apache-2.0 | OCR classique | Modèles **`fra` et `swa` disponibles** (tessdata, `_best`, `_fast`). **Aucun modèle lingala, kikongo ou tshiluba** **[doc]** https://tesseract-ocr.github.io/tessdoc/Data-Files-in-different-versions.html |
| **olmOCR (AI2)** | Apache-2.0 | VLM de 7 Md de paramètres pour la conversion de PDF (GPU requis) | Moins de 200 $ par million de pages **[éditeur]** https://github.com/allenai/olmocr |
| **Nougat (Meta)** | Code MIT, **poids CC-BY-NC** | Articles scientifiques (arXiv, PMC) | « Works best with English papers » **[doc]** → **à écarter** https://github.com/facebookresearch/nougat |
| **unstructured** | Apache-2.0 (version libre) | Découpage de documents | Précision sur le contenu des cellules : 0,426 en libre contre 0,866 pour l'API payante **[éditeur]** https://github.com/Unstructured-IO/unstructured |

**Benchmarks publiés et leurs limites**

- **OmniDocBench** (OpenDataLab), classement « v1.6_full », TEDS tableaux **[doc]** (https://github.com/opendatalab/OmniDocBench) :

  | Groupe | Modèle | Global | TEDS tableaux |
  |---|---|---|---|
  | VLM spécialisés | PaddleOCR-VL-1.8 | 97,43 | 96,63 |
  | | MinerU2.5-Pro | 95,75 | 93,42 |
  | | dots.ocr | 90,77 | 87,18 |
  | | DeepSeek-OCR 2 | 90,25 | 83,89 |
  | VLM généralistes | Gemini 3 Pro | 92,91 | 89,15 |
  | | Gemini 3 Flash | 92,62 | 89,29 |
  | | Qwen3-VL-235B | 89,78 | 83,07 |
  | | GPT-5.2 | 86,59 | 82,95 |
  | Chaînes classiques | MinerU-Pipeline | 86,47 | 81,88 |
  | | Marker | 78,44 | 65,77 |

  **Limites** : documents surtout en **anglais et chinois**. Docling et Claude **ne sont pas notés**. Le score TEDS mesure la structure et le texte, **pas l'exactitude d'un chiffre**. Un tableau à 96 % TEDS peut contenir un total faux [déduit].
- **olmOCR-Bench** (7 000 cas de test, 1 400 documents), catégories « Tables » et « Old scans » **[doc]** (https://github.com/allenai/olmocr) :

  | Système | Tableaux | **Vieux scans** | Global |
  |---|---|---|---|
  | Chandra OCR 0.1.0 | 88,0 | **50,4** | 83,1 |
  | olmOCR v0.4.0 | 84,9 | **47,7** | 82,4 |
  | MinerU 2.5.4 | 84,9 | 33,7 | 75,2 |
  | DeepSeek-OCR | 80,2 | 33,3 | 75,7 |
  | Marker 1.10.1 | 72,9 | 33,5 | 76,1 |
  | Mistral OCR API | 60,6 | 29,3 | 72,0 |

  → **Constat central pour les archives coloniales** : sur les vieux scans, **aucun outil ne dépasse 50/100**. La revue humaine n'y est pas une option.
- **Benchmarks d'éditeurs** (OmniParseBench de Datalab, chiffres PaddleOCR, comparatif unstructured) : ils sont utiles comme indication, mais **à ne pas retenir comme preuve**. Chacun mesure sur son propre terrain.
- **Aucun benchmark trouvé sur des tableaux statistiques francophones africains** ou des annuaires coloniaux belges → R10 (créer notre propre jeu de référence).

### 2.3 Extraction par modèles de langage et de vision (Claude, Gemini, GPT, Mistral)

| | Claude (Anthropic) | Gemini (Google) | OpenAI | Mistral OCR |
|---|---|---|---|---|
| Traitement des PDF | Chaque page est convertie **en image et en texte extrait**, les deux sont envoyés au modèle **[doc]** | Pages rendues en images d'environ 2 mégapixels (288 DPI) ; les scans sont traités comme les pages natives **[doc]** | Texte extrait et images des pages **[doc]** | Markdown par page ; tableaux en HTML avec `rowspan`/`colspan` ; boîtes par bloc (OCR 4.1) ; scores de confiance **[doc]** |
| Limites | 600 pages par requête (100 si le contexte fait moins de 1 M de tokens) ; 128 Mo **[doc]** | 1 000 pages ; 50 Mo **[doc]** | 50 Mo par requête **[doc]** | Non lues |
| Tokens par page | Texte : 1 500 à 3 000 tokens ; image : 1 568 tokens au plus **[doc]** | Gemini 3/4 : 280, 560 ou 1 120 tokens (`low`, `medium`, `high`) ; Gemini 2.5 : 258 **[doc]** | Non chiffré | — |
| Prix (par M de tokens, entrée / sortie) | Sonnet 5.6 : 2 $ / 10 $ (batch : 1 $ / 5 $) ; Haiku 5.5 : 0,10 $ / 0,50 $ ; Opus 5.6 : 4 $ / 20 $ ; batch −50 % **[doc]** | 3.8 Flash : 0,75 $ / 3,75 $ jusqu'au 31/12/2026, **puis 1,50 $ / 7,50 $** ; 3.5 Flash-Lite : 0,30 $ / 2,50 $ ; batch −50 % **[doc]** | Non lu | Non lu |
| Données envoyées | **Pas d'entraînement sans permission expresse** ; prompts et sorties non conservés par défaut, sauf pour les « Covered Models » (30 jours) ; Files API : conservation jusqu'à suppression **[doc]** | **Offre gratuite : contenus utilisés pour améliorer les produits, relecteurs humains possibles**, « ne soumettez pas d'informations sensibles ». Offre payante : pas d'usage pour l'amélioration, journalisation limitée **[doc]** | Non lu | Non lu |

Sources : https://platform.claude.com/docs/en/build-with-claude/pdf-support, https://platform.claude.com/docs/en/build-with-claude/vision, https://platform.claude.com/docs/en/about-claude/pricing, https://platform.claude.com/docs/en/manage-claude/api-and-data-retention, https://aistudio.google.com/docs/document-processing, https://aistudio.google.com/docs/terms, https://aistudio.google.com/docs/pricing, https://developers.openai.com/api/docs/guides/pdf-files, https://docs.mistral.ai/capabilities/document_ai/basic_ocr/.

**Hallucinations : ce que disent les fournisseurs et la recherche**

- Anthropic, dans sa page « Limitations » sur la vision : Claude « might hallucinate or make mistakes » sur les images de mauvaise qualité, tournées ou très petites. Les coordonnées et boîtes sont « **approximate** ». La page recommande de **ne pas l'utiliser pour des tâches exigeant une précision parfaite sans supervision humaine** **[doc]**. → Les boîtes renvoyées par un LLM **ne peuvent pas servir de traçabilité**. Les coordonnées doivent venir d'un moteur géométrique (Docling, pdfplumber, OCR).
- Google demande de redresser les pages et d'éviter les scans flous ou peu contrastés **[doc]**.
- Recherche :
  - Sur des documents historiques uruguayens, les VLM ont un **taux d'erreur par caractère plus bas** que l'OCR classique. Mais ils **normalisent l'orthographe, génèrent du contenu parasite et substituent des mots** sans que la métrique le révèle ; les entités nommées sont les plus touchées (arXiv 2607.24077, résumé lu).
  - Une autre étude (arXiv 2602.14524, résumé lu) observe une « régularisation silencieuse » chez les VLM, contre des **erreurs en cascade** chez l'OCR classique (TrOCR).
  - KIE-HVQA (arXiv 2506.20168) montre des VLM qui **lisent des valeurs absentes** de documents dégradés **[secondaire]**.
  - → [déduit] Pour des **chiffres**, le risque n'est pas l'erreur visible, mais **le nombre plausible et faux**. D'où la double extraction indépendante et les contrôles arithmétiques.

**Cloudflare Workers AI : y a-t-il des modèles utiles ?**

- **`toMarkdown`** (binding `env.AI.toMarkdown` ou REST) : formats PDF, images, HTML, XML, Office, ODF, CSV, Numbers **[doc]** (https://developers.cloudflare.com/workers-ai/features/markdown-conversion/supported-formats/). Pour un **PDF** : « Each page is parsed in sequence ». L'outil lit l'arbre de structure (`StructTree`) quand il existe, **sinon « we extract the text of the page as-is »**. **Aucune mention d'OCR ni de tableaux** **[doc]** (https://developers.cloudflare.com/workers-ai/features/markdown-conversion/how-it-works/). Pour une **image** : détection d'objets (`detr-resnet-50`), puis **description** par `gemma-4-26b-a4b-it`, avec redimensionnement au-delà de 1280×720 **[doc]**. → **Inutilisable pour transcrire un tableau scanné.** Son seul usage : un aperçu texte rapide d'un PDF natif pour l'indexation.
- **Modèles vision** au catalogue **[doc]** (https://developers.cloudflare.com/workers-ai/models/) : `llama-3.2-11b-vision-instruct`, `llama-4-scout-17b-16e-instruct`, `mistral-small-3.1-24b-instruct`, `gemma-4-26b-a4b-it`, `qwen3.8-27b`, ainsi que **`moondream3.1-9B-A2B`**, le seul dont la fiche mentionne l'OCR. Prix : 0,011 $ pour 1 000 neurones, 10 000 neurones gratuits par jour ; par exemple, gemma-4-26b coûte 0,10 $ / 0,30 $ par M de tokens **[doc]** (https://developers.cloudflare.com/workers-ai/platform/pricing/). **Aucun benchmark de tableaux publié par Cloudflare** pour ces modèles. → [déduit] Candidats possibles pour une **3ᵉ lecture bon marché**, à évaluer sur notre jeu de référence. Pas de choix par défaut.
- **Containers : aucun GPU** dans les types d'instance, configuration limitée à vCPU, mémoire et disque **[doc]** (https://developers.cloudflare.com/containers/platform-details/limits/). → Les OCR à base de VLM (PaddleOCR-VL, olmOCR, Surya en mode VLM) **ne tournent pas raisonnablement dans un Container** [déduit]. Docling avec TableFormer, Tesseract, pdfplumber et Camelot sont adaptés au CPU.

### 2.4 Processus fiable avec revue humaine

**Double extraction indépendante.** Les deux méthodes ne doivent **pas partager le même modèle d'erreur** [déduit]. Exemples : un moteur géométrique (Docling ou pdfplumber, qui lit la couche texte) face à un VLM (qui lit l'image), ou un OCR classique (Tesseract ou PaddleOCR) face à un VLM pour les scans. La méthode B ne reçoit **jamais** le résultat de A. Sinon, elle le recopie (biais d'ancrage).

**Comparaison automatique.** Elle se fait après normalisation numérique : espaces des milliers, virgule décimale, `-`, `—`, `…`, `n.d.`, appels de note `(1)` ou `*`, parenthèses pour les négatifs. Les tableaux sont d'abord alignés par position, puis cellule par cellule. Chaque cellule reçoit un statut : `identique`, `diffère`, `manquant_A`, `manquant_B`.

**Contrôles arithmétiques** [déduit ; voir aussi pandera, rapport 06 §2.2] :
1. sommes de lignes et de colonnes face aux totaux imprimés, avec une tolérance d'arrondi d'une unité de la dernière décimale ;
2. somme des provinces égale au total national ;
3. pourcentages qui somment à 100 ± 0,1 ;
4. cohérence entre tableaux (la même population dans deux tableaux) ;
5. cohérence temporelle (variation d'une année sur l'autre au-delà de seuils, à signaler et non à rejeter) ;
6. nombre de chiffres plausible (un 0 manquant multiplie par 10) ;
7. bornes (taux entre 0 et 100, effectifs positifs).

Le cas des **totaux faux dans la source** est fréquent dans les annuaires [déduit]. La valeur est alors transcrite **telle qu'imprimée**, avec un drapeau `incoherence_source`, **jamais corrigée en silence**.

**Traçabilité au niveau de la cellule.** Docling fournit `page_no` et `bbox` pour chaque élément et `TableCell.bbox` pour chaque cellule **[doc]**. pdfplumber donne les coordonnées de chaque caractère **[doc]**. Les coordonnées de la méthode géométrique sont stockées, ainsi que l'image de la page dans R2. L'interface peut alors afficher l'extrait exact derrière chaque chiffre publié.

**Interface de validation.**
- **Label Studio** (Apache-2.0) propose un modèle OCR : `Image`, `Rectangle` ou `Polygon`, `TextArea perRegion` **[doc]** (https://labelstud.io/templates/optical_character_recognition). Il importe des prédictions via un backend ML **[doc]** (https://github.com/HumanSignal/label-studio).
- Mais **le flux de revue, le rôle de relecteur et l'affectation sont réservés à l'édition Enterprise** **[secondaire : article du support HumanSignal]** (https://support.humansignal.com/hc/en-us/articles/47912437654413-Troubleshooting-review-workflows-and-reviewer-assignments). Label Studio ne connaît pas non plus les contrôles arithmétiques et ne s'intègre pas à D1.
- **doccano** (MIT) annote uniquement du texte (classification, séquences), **pas d'image** **[doc]** (https://github.com/doccano/doccano) → **inadapté**.
- → **Interface maison** (Worker et front, voir R6) pour la revue de production. Label Studio Community peut servir **seulement** à constituer le jeu de référence (annotation de pages tests).

**Intégration Cloudflare**, à partir de la documentation lue ici et dans le rapport 02 :
- **R2** : PDF bruts immuables (clé = sha256, rapport 06 R9), images des pages (PNG à 200-300 DPI), sorties JSON des extractions (le retour d'une étape de Workflow est limité à **1 MiB** : on passe des clés R2, pas les données ; rapport 02 §2.5).
- **Containers** : chaîne Python sur CPU (pypdfium2 ou pdfplumber, Docling, Tesseract `fra`, Camelot). Accès à R2 et D1 via `interceptOutboundHttp()` et un `WorkerEntrypoint` (rapport 02 §2.4). **Aucun exemple officiel Workflows + Container** (rapport 02).
- **Workflows** : une instance par document. `step.do()` pour chaque étape idempotente, puis **`step.waitForEvent(name, { type, timeout })`** pour la revue humaine. Paramètres : délai par défaut **24 h**, configurable de 1 s à 5 ans. **À l'expiration, l'instance échoue** (d'où un `try/catch`). Les événements sont **mis en tampon** s'ils arrivent avant l'attente. Le `type` doit respecter `^[a-zA-Z0-9_][a-zA-Z0-9-_]*$`, sans point, 100 caractères au plus. Envoi par `instance.sendEvent({ type, payload })` ou par l'API REST **[doc]** (https://developers.cloudflare.com/workflows/build/events-and-parameters/). Maximum **10 000 étapes** par instance en offre payante (rapport 02), suffisant pour 300 tableaux.
- **D1** : métadonnées d'extraction, cellules, comparaisons, contrôles, file de revue et journal des corrections, dans une base dédiée **`rdcdata-extraction`** (séparée des bases thématiques publiées).
- **Appels aux LLM** depuis le Worker ou le Container, en batch (Anthropic ou Gemini payant). Les clés restent dans les *secrets* Workers. Ne jamais les committer.

### 2.5 Autres usages de l'IA dans le portail

**Recherche en langage naturel sur le catalogue.**
- Option déjà retenue par le rapport 02 (R9) : FTS5 au MVP, puis `bge-m3` (multilingue, 0,012 $ par M de tokens **[doc]**) avec Vectorize ou AI Search.
- Bonne pratique [déduit] : le LLM **traduit la question en filtres structurés** (indicateur, province en P-code, période), validés contre le catalogue. La réponse est **une liste de jeux de données ou une requête d'API**, jamais une phrase contenant un chiffre généré.

**Textes explicatifs.**
- Les chiffres d'une phrase (« La population du Kasaï est de … ») sont **injectés par gabarit** depuis D1, avec leur source. Le LLM peut **proposer** la prose méthodologique, publiée seulement après relecture humaine. Mention « rédigé avec assistance IA, relu par … » [déduit, cohérent avec la charte du rapport 06, engagement 3].

### 2.6 Traduction FR → LN / SW / KG / LUA : qualité réelle des modèles

**Langues nationales de la RDC.** Le « kikongo » des usages officiels congolais est le **kikongo ya leta**, aussi appelé **kituba**. Il est distinct du **kikongo** (`kon`) de FLORES-200 [secondaire / à valider par des linguistes]. Google Translate propose d'ailleurs les **deux** séparément (§ ci-dessous). Il faut décider **lequel** le portail publie (question ouverte).

**NLLB-200, modèle distillé de 600 M de paramètres** : chrF++ sur FLORES-200, d'après le fichier officiel de métriques **[mesuré]** (https://dl.fbaipublicfiles.com/large_objects/nllb/models/nllb_200_dense_distill_600m/metrics.csv, via https://huggingface.co/facebook/nllb-200-distilled-600M) :

| Direction | chrF++ |
|---|---|
| eng → fra (référence d'une langue bien dotée) | **67,0** |
| eng → swh (swahili) | 58,0 |
| eng → lin (lingala) | 46,9 |
| **fra → lin** | **45,1** |
| eng → kon (kikongo) | 45,2 |
| eng → kik (kikuyu, à ne pas confondre) | 34,9 |
| eng → lua (tshiluba) | **33,7** |
| lin → eng / kon → eng / lua → eng | 46,7 / 41,4 / 38,0 |

Le fichier ne contient pas fra→swh, fra→kon ni fra→lua. **Licence NLLB : CC-BY-NC**. Le modèle est « not released for production deployment », non prévu pour les textes de domaine spécialisé ni pour la traduction de documents **[doc]**. → **Pas en production**.

**LLM face à la traduction automatique spécialisée.**
- Robinson et al. (2023), sur FLORES-200 : les modèles GPT font **moins bien que la traduction automatique classique pour 84,1 % des langues** ; le niveau de ressources de la langue est le meilleur prédicteur ; les langues africaines sont particulièrement désavantagées **[doc : résumé]** (https://arxiv.org/abs/2309.07423).
- **AfroBench** (64 langues africaines), chrF moyen en traduction en/fr→xx : NLLB 3,3B 40,4 ; Gemini 1.5 Pro 37,6 ; GPT-4o 35,1 ; Gemma 2 27B 27,9. Les LLM interrogés par prompt sont « often » moins bons que les modèles affinés. **Claude n'est pas évalué** **[doc : article lu en partie]** (https://arxiv.org/html/2311.07978v5).
- **IrokoBench** classe le lingala parmi les langues aux scores les plus bas (compréhension, pas traduction) **[secondaire]**.
- **Anthropic** ne publie que des scores **Global-MMLU** (compréhension) : swahili à 97,7 % de l'anglais pour Sonnet 5.6, 94,0 % pour Haiku 5.5 ; yoruba entre 87 et 98,5 %. **Rien sur le lingala, le kikongo ou le tshiluba**, et rien en traduction **[doc]** (https://platform.claude.com/docs/en/build-with-claude/multilingual-support).

**Services disponibles.**
- **Google Translate** : lingala ajouté en 2022 ; **kikongo et kituba** ajoutés en juin 2024 ; **tshiluba introuvable** dans la liste lue **[doc]** (https://support.google.com/translate/answer/15139004).
- **Workers AI `m2m100-1.2b`** : MIT ; le modèle d'origine couvre **`ln` et `sw`, mais ni `kg` ni `lua`** **[doc]** (https://huggingface.co/facebook/m2m100_1.2B, https://developers.cloudflare.com/workers-ai/models/m2m100-1.2b/).
- Limite méthodologique : chrF++ reste un compromis, faute de métriques neuronales pour ces langues (AfroBench). Des incohérences ont été signalées dans FLORES **[secondaire]**.

**Conclusion [déduit]** :
- swahili : brouillon automatique et relecture légère par un locuteur ;
- lingala : brouillon automatique et **relecture lourde** ;
- kikongo (ya leta) et tshiluba : **traduction humaine** au départ, avec un glossaire terminologique statistique dans les 4 langues, construit avec des locuteurs. Ce glossaire servira ensuite à évaluer les modèles.

---

## 3. Recommandations pour rdcdata.org

### (a) Chaîne d'extraction recommandée, étape par étape

**R1. Préférer la source machine-lisible au PDF.** Avant d'extraire un PDF, vérifier s'il existe une API, un fichier Excel ou CSV, ou des microdonnées : DHS, MICS, Banque mondiale, HDX, FMI. Le PDF n'est extrait que lorsqu'il est **la seule source** ou qu'il porte la **désagrégation provinciale** absente ailleurs. *Justification* : chaque extraction coûte des heures humaines (§3d).

**R2. Chaîne en 12 étapes** (Workflow `ExtractionDocument`, une instance par document) :

| # | Étape | Outil retenu | Où | Justification |
|---|---|---|---|---|
| 0 | **Collecte** : téléchargement unique, sha256, copie immuable dans R2 (`sources/{sha256}.pdf`), fiche source (URL, date, licence, statut des droits) | ETL Python existant | Local ou Container | Rapport 06 R9 (PROV-O) |
| 1 | **Triage par page** : couche texte présente ? Qualité (ratio de caractères valides) ? Rotation ? Pages contenant des tableaux ? | pdfplumber (MIT) ; rendu pypdfium2 [licence à vérifier] plutôt que PyMuPDF (AGPL) | Container CPU | La couche texte se lit au caractère près [doc] |
| 2 | **Rendu des pages** en PNG à 200-300 DPI dans R2 (`pages/{sha256}/{n}.png`) | pypdfium2 | Container | Nécessaire pour l'interface de revue et les VLM |
| 3 | **Prétraitement des scans** : redressement, rotation, contraste | OpenCV ou fonctions de Docling [déduit] | Container | Exigé par Google et Anthropic [doc] |
| 4 | **Extraction A (géométrique)** — *natif* : Docling, TableFormer en mode `ACCURATE`, export de `TableCell.bbox` ; *scan* : Docling avec OCR **Tesseract `fra`** (CPU) ou **PaddleOCR PP-StructureV3** (Apache-2.0, coordonnées des cellules), si le temps CPU reste acceptable | Docling (MIT) | Container CPU (standard-3 ou 4) | Seul outil libre, permissif et maintenu qui donne la **provenance par cellule** [doc] |
| 5 | **Extraction B (indépendante)** — *natif* : **Camelot** (`lattice` ou `stream`, avec son rapport de qualité) ou pdfplumber ; *scan* : **VLM par page** (Claude Sonnet en batch, ou Gemini Flash **payant**) avec un schéma JSON imposé, consigne « transcrire, `null` si illisible, ne rien calculer », **sans** le résultat de A | Camelot (MIT) ; API Anthropic ou Google | Container ou Worker | Erreurs non corrélées ; coût de quelques dollars par annuaire (§3d) |
| 6 | **Normalisation** des nombres et symboles (format français, `-`, `…`, notes) ; détection des unités (« en milliers », « en millions de CDF ») | Code Python avec tests | Container | Source principale d'écarts parasites [déduit] |
| 7 | **Alignement et comparaison** cellule par cellule → taux de concordance par tableau | Code Python | Container | §2.4 |
| 8 | **Contrôles arithmétiques et de plausibilité** (7 contrôles, §2.4) | pandera (rapport 06) | Container | Attrapent les « chiffres plausibles et faux » des VLM |
| 9 | **Routage** : (i) concordance de 100 % et contrôles OK → revue *rapide* du tableau ; (ii) sinon → revue *cellule par cellule* des divergences ; (iii) page illisible → saisie manuelle | Règles en D1 | Worker | Concentre le temps humain là où est le risque |
| 10 | **Revue humaine** : `step.waitForEvent('revue', { type: 'revue_terminee', timeout: '365 days' })` dans un `try/catch` ; l'interface envoie `sendEvent` | Workflows [doc] | Worker | File durable sans serveur dédié |
| 11 | **Quatre yeux** pour les tableaux qui alimentent des indicateurs phares (population, PIB, santé maternelle) : un second relecteur | Interface | — | Charte qualité, engagement 3 (rapport 06) |
| 12 | **Publication** : écriture des `observations` avec `provenance_cell_id` ; la page publique affiche « Annuaire statistique 2020, p. 123, tableau 4.2 » et l'**extrait de l'image** | Worker vers base thématique | — | Chaque chiffre est relié à sa source |

**R3. Aucune valeur extraite n'est publiée sans le statut `verifie_humain`.** C'est déjà l'engagement 3 de la charte (rapport 06). Il est ici mis en œuvre par le statut de la table et le journal des corrections.

**R4. Ne pas utiliser `toMarkdown` de Workers AI pour les tableaux.** Le limiter à l'indexation plein texte des PDF natifs. *Justification* : pas d'OCR, description des images plutôt que transcription [doc].

**R5. Pas de calcul VLM lourd dans les Containers.** Pour les VLM, utiliser les **API batch** (Anthropic ou Gemini payant). Si un OCR-VLM libre s'impose (PaddleOCR-VL, olmOCR), le faire tourner **hors Cloudflare**, sur un poste avec GPU, et ne pousser que des JSON versionnés dans R2, avec l'empreinte du modèle dans `extraction_run`. *Justification* : aucun GPU dans Containers [doc].

**R6. Interface de revue maison**, en écran partagé :
- à gauche, l'image de la page avec les **boîtes des cellules** (issues de Docling) ;
- à droite, la grille A/B où les divergences et les échecs de contrôle sont **surlignés** ;
- navigation au clavier : Entrée pour valider, Tab pour passer à la divergence suivante ;
- saisie forcée d'un **motif** pour toute correction ;
- affichage du **total recalculé en direct**.

Authentification des relecteurs via Cloudflare Access (rapport 02). *Justification* : Label Studio Community n'a pas de flux de revue [secondaire] et ne connaît pas nos contrôles ; doccano ne traite pas les images [doc].

**R7. Label Studio Community seulement pour le jeu de référence** (R10), en local, sans l'exposer publiquement.

### (b) Modèle de données de traçabilité de l'extraction (base D1 `rdcdata-extraction`)

Ce modèle prolonge `source_files` et `etl_runs` du rapport 06 (R9) **[déduit, à intégrer dans une migration]**.

```text
source_documents            -- un document publié (1 ligne par fichier unique)
  id                 TEXT PK  -- sha256 du fichier = identifiant (cf. source_files du rapport 06)
  institution        TEXT     -- 'INS', 'BCC', 'JO-RDC', 'KAOW', 'HathiTrust'…
  titre, edition, annee_reference, date_publication
  url_origine, url_archive    -- URL exacte et copie d'archive (Wayback ou R2)
  r2_key             TEXT     -- sources/{sha256}.pdf
  nb_pages           INTEGER
  nature             TEXT CHECK (nature IN ('natif','scan','mixte'))
  langue             TEXT     -- 'fr', 'nl'…
  periode_historique TEXT     -- 'coloniale', 'post-independance', 'actuelle' (étiquette « référence historique »)
  licence, statut_droits      -- 'ouvert', 'convention', 'a_demander', 'interdit'
  collecte_le, collecte_par

document_pages
  document_id, page_no (PK composite), page_label_imprime
  largeur_pt, hauteur_pt, rotation, dpi_rendu
  r2_image_key, couche_texte BOOLEAN, qualite_texte REAL
  contient_tableau BOOLEAN

extraction_runs              -- une exécution d'UNE méthode sur UN document
  id (uuid), document_id, methode   -- 'docling', 'camelot', 'pdfplumber', 'tesseract', 'paddle', 'llm'
  outil_version, modele             -- ex. 'docling 2.x / TableFormer accurate', 'claude-sonnet-5-6'
  parametres_json, prompt_sha256    -- prompt versionné dans le dépôt
  image_conteneur_digest, git_commit
  demarre_le, termine_le, cout_usd, statut

extracted_tables
  id, run_id, document_id
  page_debut, page_fin, bbox_json   -- [x0,y0,x1,y1] en points PDF, par page
  numero_imprime, titre_imprime, unite, notes_bas_de_page
  n_lignes, n_colonnes, confiance_outil   -- score Camelot, Docling, etc.

extracted_cells
  id, table_id, ligne, colonne, row_span, col_span
  est_entete_ligne, est_entete_colonne
  texte_brut         -- exactement ce que l'outil a lu
  valeur_num REAL, type_valeur  -- 'nombre', 'texte', 'vide', 'tiret', 'non_disponible', 'confidentiel'
  page_no, bbox_json            -- coordonnées (méthode géométrique uniquement)
  confiance REAL, drapeaux_json -- 'note', 'illisible', 'incoherence_source'

table_pairs                     -- appariement des tableaux A et B
  id, table_a_id, table_b_id, taux_concordance REAL

cell_comparisons
  pair_id, ligne, colonne, cell_a_id, cell_b_id
  statut TEXT CHECK (statut IN ('identique','differe','manquant_a','manquant_b'))

check_results
  id, table_id (canonique), type_controle   -- 'somme_ligne', 'somme_colonne', 'total_general',
                                              -- 'inter_tableaux', 'temporel', 'bornes', 'pourcentage'
  cible_json, attendu, observe, ecart, resultat ('ok','echec','avertissement')

canonical_tables                -- LA version qui fait foi après revue
  id, document_id, pair_id, version INTEGER
  statut TEXT CHECK (statut IN ('extrait_auto','concordant','en_revue','corrige',
                                'verifie_humain','double_verifie','publie','rejete'))
  workflow_instance_id
  verifie_par, verifie_le, second_verificateur, second_verifie_le

canonical_cells                 -- valeurs retenues (copie A, B ou saisie humaine)
  table_id, ligne, colonne, valeur_texte, valeur_num, origine ('a','b','humain')
  source_cell_id                -- cellule A ou B d'origine (bbox)

review_tasks
  id, canonical_table_id, motif ('divergences','controle_echoue','illisible','echantillon')
  priorite, assigne_a, cree_le, cloture_le, statut

corrections_log                 -- AJOUT SEUL (jamais d'UPDATE ni de DELETE)
  id, canonical_table_id, ligne, colonne
  ancienne_valeur, nouvelle_valeur, motif TEXT NOT NULL
  relecteur, horodatage_utc, run_id_contexte

-- Lien vers la publication (bases thématiques) :
observations.provenance_cell_ref  -- 'rdcdata-extraction:canonical_cells:{table_id}:{l}:{c}'
```

Remarques :
- Le journal est **en ajout seul** : un déclencheur SQLite `BEFORE UPDATE`/`BEFORE DELETE` lève une erreur [déduit ; à tester sur D1].
- Les **jointures entre bases D1 étant impossibles** (rapport 02), la référence de provenance est une **chaîne stable** résolue par l'API.
- Ordre de grandeur : environ 30 000 cellules × 2 méthodes par annuaire, soit quelques Mo. Très loin des 10 Go par base [déduit].

### (c) Politique IA du projet (à publier sur `/fr/methodes/ia`)

**R12. Charte d'usage de l'IA de rdcdata.org.**

**Permis** (toujours avec traçabilité et relecture) :
1. L'IA comme **lecteur** de documents : OCR et extraction de tableaux en **seconde méthode**, comparée à une méthode indépendante. Le résultat n'est jamais publié sans relecteur nommé.
2. L'IA comme **aide au traducteur** : brouillon FR → SW/LN relu par un locuteur nommé. Mention « traduction assistée, relue par … ».
3. L'IA pour la **recherche** : interprétation d'une question en filtres du catalogue ; réponses = liens vers des jeux de données ou des requêtes d'API.
4. L'IA pour **proposer** des textes méthodologiques ou pédagogiques **sans chiffres**. Les chiffres sont insérés par gabarit depuis la base.
5. L'IA comme aide au développement (code, tests), relue en revue de code.

**Interdit** :
1. **Tout chiffre généré, estimé, interpolé ou « corrigé » par l'IA.** Une valeur publiée provient toujours d'une cellule source identifiée (document, page, tableau, cellule) ou d'un calcul déterministe documenté (ex. une densité).
2. Publier une extraction ou une traduction **sans validation humaine**.
3. Utiliser des coordonnées renvoyées par un LLM comme preuve de provenance (« approximate » selon Anthropic [doc]).
4. Envoyer des documents à une **offre gratuite qui réutilise les contenus** (Gemini non payant : amélioration des produits et relecture humaine [doc]). Envoyer des **données personnelles** (listes nominatives, microdonnées non anonymisées) à une API externe, quelle qu'elle soit.
5. Utiliser en production des modèles sous **licence non commerciale ou « recherche seulement »** : NLLB-200 (CC-BY-NC, « not released for production »), poids de Nougat (CC-BY-NC). Utiliser les poids Marker et Surya **sans revue juridique** (OpenRAIL-M modifiée, clause de non-concurrence avec Datalab).
6. Produire par IA des contenus sur les **ethnies** autres que patrimoniaux et géographiques. Aucun décompte ethnique, conformément au cadrage du projet.
7. Générer des images « historiques » réalistes ou des cartes présentées comme des sources.

**Obligations** :
- registre des modèles utilisés (nom, version, date, prompt versionné dans le dépôt) ;
- mention visible de l'usage de l'IA sur chaque page concernée ;
- réévaluation annuelle des outils sur le jeu de référence.

**R10. Créer un jeu de référence (« vérité terrain »)** : environ 60 pages annotées à la main (20 natives INS, 20 BCC ou JO, 20 scans coloniaux), avec cellules et boîtes, dans Label Studio. Il permet de mesurer, pour chaque méthode : exactitude par cellule numérique, taux de tableaux entièrement justes, taux de « chiffres plausibles et faux ». *Justification* : aucun benchmark public ne couvre nos documents (§2.2).

**R11. Pilote avant le choix définitif** : un annuaire INS natif (2020) et 30 pages du BOCB, traités avec deux couples de méthodes. Mesure du temps de revue réel pour recalibrer (d).

**R13. Traduction** : glossaire statistique dans les 4 langues (environ 300 termes) construit avec des locuteurs **avant** tout usage de traduction automatique. Brouillons via Google Translate (API Cloud, conditions à lire) ou un LLM payant pour SW et LN. `m2m100` (Workers AI) seulement comme solution de repli pour LN et SW. **Aucune traduction automatique pour KG et LUA** tant qu'une évaluation humaine sur 100 phrases du glossaire n'est pas concluante.

### (d) Estimation de l'effort pour un annuaire statistique type [déduit — à recalibrer par le pilote R11]

**Hypothèses** : 400 pages, environ 250 tableaux, environ 120 cellules par tableau, soit environ 30 000 cellules. Pour ordre de grandeur, l'annuaire de 1979 compte 495 pages selon le catalogue de l'AfricaMuseum [secondaire].

**Coûts machine** (prix lus le 2026-12-28) :

| Poste | Calcul | Ordre de grandeur |
|---|---|---|
| VLM Claude Sonnet 5.6 en batch | environ 3 600 tokens d'entrée par page (1 568 image + environ 2 000 texte) × 1 $/M, plus environ 2 000 tokens de sortie × 5 $/M ≈ 0,014 $ par page | **environ 6 $ par annuaire** |
| VLM Gemini 3.8 Flash en batch (tarif 2027) | 560 tokens × 0,75 $/M + 2 000 × 3,75 $/M ≈ 0,008 $ par page | **environ 3 $** |
| AWS Textract Tables (référence) | 15 $ pour 1 000 pages [doc] | environ 6 $ |
| Container CPU (Docling) | Inclus dans le forfait payant à faible volume (rapport 02) | ≈ 0 à 2 $ |

**Temps humain** :

| Tâche | Annuaire natif (ex. INS 2020) | Annuaire scanné (ex. Congo belge 1950) |
|---|---|---|
| Collecte, fiche source, droits | 0,5 j | 0,5 j |
| Paramétrage (gabarits, unités, normalisation) — 1ʳᵉ édition d'une série | 2 à 3 j (0,5 j pour les éditions suivantes) | 2 à 3 j |
| Prétraitement des scans | — | 1 j |
| Revue des tableaux concordants et contrôlés (environ 2 min par tableau) | 70 % de 250 → environ 6 h | 30 % de 200 → environ 2 h |
| Revue des tableaux divergents (environ 12 min en natif, 30 min en scan) | 75 → environ 15 h | 140 → environ 70 h |
| Métadonnées : titre, unité, liaison aux indicateurs et P-codes (environ 3 à 5 min par tableau) | environ 13 h | environ 17 h (plus l'harmonisation territoriale historique, chantier à part) |
| Quatre yeux sur environ 30 tableaux phares | environ 5 h | environ 5 h |
| **Total** | **environ 7 à 10 jours-personne** (puis 4 à 6 pour les éditions suivantes) | **environ 12 à 18 jours-personne** |

→ Au rythme d'**une personne à mi-temps**, il faut compter environ 1 annuaire natif par mois. **Le temps humain est le goulot d'étranglement** : il faut prioriser les tableaux à désagrégation provinciale qui n'existent nulle part ailleurs (R1).

---

## 4. Risques et points d'attention

1. **Chiffres plausibles et faux** produits par les VLM sur les scans : normalisation silencieuse, contenu inventé [doc : arXiv 2607.24077, 2602.14524]. Mitigation : double extraction, contrôles, revue de 100 % des divergences.
2. **Erreurs corrélées** si A et B reposent sur le même moteur : Marker et Surya, ou Docling avec SuryaOCR et un VLM qui reçoit le texte OCR. Il faut garantir l'indépendance : ne jamais donner la sortie de A à B.
3. **Droits** : les PDF de l'INS et de la BCC sont sans licence déclarée (« Tous droits réservés » sur bcc.cd). KAOW n'indique pas de licence. HathiTrust `pdus` est inaccessible hors des États-Unis. Gallica impose une redevance commerciale aux images. → Publier des **données extraites** et des **extraits d'image** courts, en lien vers l'original. Ne pas republier les PDF entiers sans accord (rapport 06).
4. **Sites sources instables** : `ins.cd` introuvable, `ins-rdc.org` en 403, certificat invalide sur `leganet.cd`, 403 au PNUD. → **Archivage immédiat dans R2** de chaque PDF trouvé, avec son empreinte.
5. **Licences des modèles** : poids Marker et Surya (OpenRAIL-M modifiée, clause anti-concurrence), NLLB et Nougat (NC), PyMuPDF (AGPL). → Liste blanche : MIT et Apache-2.0 (Docling, pdfplumber, Camelot, Tesseract, PaddleOCR, docTR, olmOCR).
6. **Confidentialité** : offre Gemini gratuite exclue. Chez Anthropic, conservation de 30 jours pour les « Covered Models » [doc]. → Vérifier le modèle choisi. N'envoyer que des documents **publics**.
7. **Évolution rapide des prix et des modèles** : le prix de Gemini 3.8 Flash double au 1ᵉʳ janvier 2027 [doc]. Le tokenizer Claude 4.7 et suivants produit environ 30 % de tokens en plus [doc]. → Prompts et modèles versionnés ; coût suivi par `extraction_runs.cout_usd`.
8. **`waitForEvent` expire par défaut au bout de 24 h et fait échouer l'instance** [doc]. Il faut un délai long explicite et un `try/catch`, sinon les documents en attente de revue sont perdus.
9. **Fatigue des relecteurs et biais d'automatisation** : un relecteur qui valide en masse les tableaux « concordants ». Mitigation : injecter de temps en temps des **erreurs témoins** connues dans la file pour mesurer la vigilance [déduit] ; quatre yeux sur les indicateurs phares.
10. **Kikongo ambigu** (kikongo ya leta/kituba ou kikongo `kon`) et **tshiluba mal servi** par la traduction automatique : risque de publier des traductions fausses dans des langues que l'équipe ne peut pas vérifier.

## 5. Questions ouvertes

1. **Convention avec l'INS** : peut-on obtenir les **fichiers sources** (Excel ou CSV) des annuaires ? Cela supprimerait l'essentiel de l'extraction.
2. Langues publiées : le contexte du projet cite FR, LN, SW, EN ; la mission évoque aussi KG et LUA. **Lesquelles au MVP ?** Et quel « kikongo » ?
3. Qui sont les **relecteurs** (bénévoles, statisticiens congolais, universités) ? Quelle rémunération ? Ils sont la ressource critique (§3d).
4. Fournisseur LLM principal pour la méthode B sur les scans : Anthropic, Gemini payant ou les deux ? Décision à prendre **après** R10 et R11 sur le jeu de référence.
5. Licence de pypdfium2 et faisabilité de PaddleOCR PP-StructureV3 sur CPU dans un Container de 4 vCPU (temps par page) : **à mesurer**.
6. Conditions exactes de KAOW (BOCB), de Gallica (page 403), de HathiTrust (page 403), de la KBR et d'Internet Archive : **à lire manuellement ou à demander par écrit**.
7. Le BOCB numérisé par KAOW contient-il une couche OCR exploitable ? À tester sur un fichier.
8. Faut-il exposer publiquement le **taux de concordance** et l'historique des corrections par tableau (transparence maximale) ?

## 6. Sources

| URL | Statut |
|---|---|
| https://developers.cloudflare.com/workers-ai/features/markdown-conversion/ | lue |
| https://developers.cloudflare.com/workers-ai/features/markdown-conversion/supported-formats/ | lue |
| https://developers.cloudflare.com/workers-ai/features/markdown-conversion/how-it-works/ | lue |
| https://developers.cloudflare.com/workers-ai/models/ | lue |
| https://developers.cloudflare.com/workers-ai/platform/pricing/ | lue |
| https://developers.cloudflare.com/workers-ai/models/m2m100-1.2b/ | lue |
| https://developers.cloudflare.com/workflows/build/events-and-parameters/ | lue |
| https://developers.cloudflare.com/containers/platform-details/limits/ | lue |
| https://docling-project.github.io/docling/ | lue |
| https://docling-project.github.io/docling/concepts/docling_document/ | lue |
| https://docling-project.github.io/docling/reference/docling_document/ | lue (premiers 100 000 caractères) |
| https://docling-project.github.io/docling/usage/ | redirection (non suivie) |
| https://github.com/jsvine/pdfplumber | lue |
| https://github.com/camelot-dev/camelot | lue |
| https://camelot-py.readthedocs.io/en/master/ | inaccessible (404) |
| https://github.com/tabulapdf/tabula-java | lue |
| https://pymupdf.readthedocs.io/en/latest/about.html | lue |
| https://github.com/datalab-to/marker | lue |
| https://github.com/datalab-to/surya | lue |
| https://github.com/PaddlePaddle/PaddleOCR | lue |
| https://github.com/mindee/doctr | lue |
| https://tesseract-ocr.github.io/tessdoc/Data-Files-in-different-versions.html | lue |
| https://github.com/facebookresearch/nougat | lue |
| https://github.com/Unstructured-IO/unstructured | lue |
| https://github.com/opendatalab/OmniDocBench | lue |
| https://github.com/allenai/olmocr | lue |
| https://platform.claude.com/docs/en/build-with-claude/pdf-support | lue |
| https://platform.claude.com/docs/en/build-with-claude/vision | lue |
| https://platform.claude.com/docs/en/about-claude/pricing | lue |
| https://platform.claude.com/docs/en/manage-claude/api-and-data-retention | lue |
| https://platform.claude.com/docs/en/build-with-claude/multilingual-support | lue |
| https://aistudio.google.com/docs/document-processing | lue |
| https://aistudio.google.com/docs/terms | lue |
| https://aistudio.google.com/docs/pricing | lue (premiers 100 000 caractères) |
| https://developers.openai.com/api/docs/guides/pdf-files | lue |
| https://docs.mistral.ai/capabilities/document_ai/basic_ocr/ | lue |
| https://aws.amazon.com/textract/pricing/ | lue |
| https://huggingface.co/facebook/nllb-200-distilled-600M | lue |
| https://dl.fbaipublicfiles.com/large_objects/nllb/models/nllb_200_dense_distill_600m/metrics.csv | téléchargée (13 Ko), lue |
| https://huggingface.co/facebook/m2m100_1.2B | lue |
| https://arxiv.org/abs/2309.07423 | lue (résumé) |
| https://arxiv.org/html/2311.07978v5 | lue (partiellement) |
| https://arxiv.org/abs/2607.24077 | lue (résumé) |
| https://arxiv.org/abs/2602.14524 | lue (résumé) |
| https://arxiv.org/pdf/2506.20168 | résultat de recherche seulement |
| https://arxiv.org/html/2406.03368v2 (IrokoBench) | résultat de recherche seulement |
| https://support.google.com/translate/answer/15139004 | lue |
| https://blog.google/products/translate/google-translate-new-languages-2024/ | résultat de recherche seulement |
| https://labelstud.io/templates/optical_character_recognition | lue |
| https://github.com/HumanSignal/label-studio | lue |
| https://support.humansignal.com/hc/en-us/articles/47912437654413-Troubleshooting-review-workflows-and-reviewer-assignments | résultat de recherche seulement |
| https://github.com/doccano/doccano | lue |
| https://kaowarsom.be/en/BOCB | lue |
| https://kaowarsom.be/en/digital-library/digitised-sources/bulletin-officiel-du-congo-belge | lue |
| https://www.deutsche-digitale-bibliothek.de/ (BOCB 1909, 1912) | résultat de recherche seulement |
| https://onlinebooks.library.upenn.edu/webbin/who/Belgian%20Congo | lue |
| https://www.bcc.cd/ | lue |
| https://www.ins.cd/ | inaccessible (DNS introuvable) |
| https://ins-rdc.org/ | inaccessible (403) |
| https://www.undp.org/fr/node/222216 | inaccessible (403) ; contenu vu en résultat de recherche |
| https://www.undp.org/sites/g/files/zskgke326/files/2026-02/undp-cd-rapport_final_ecvm_rdc_2024_1.pdf | résultat de recherche seulement |
| https://www.leganet.cd/ | inaccessible (certificat auto-signé) |
| https://www.journalofficiel.cd/utilisation | inaccessible (404) ; contenu vu en résultat de recherche |
| https://www.lachambre.be/digidoc/DPS/K3048/K30481079/K30481079.pdf | inaccessible (fichier de plus de 10 Mo) |
| https://www.hathitrust.org/the-collection/terms-conditions/acceptable-use-policy/ | inaccessible (403) |
| https://www.hathitrust.org/the-collection/terms-conditions/copyright-review/ | inaccessible (403) |
| https://hathitrust.org/copyright ; https://cdlib.org/services/consortial-partnerships/hathitrust/hathitrust-rights-copyright-issues/ | résultats de recherche seulement |
| https://gallica.bnf.fr/edit/und/conditions-dutilisation-des-contenus-de-gallica | inaccessible (403) |
| https://www.bnf.fr/fr/faire-une-utilisation-commerciale-dune-reproduction | résultat de recherche seulement |
| https://www.loc.gov/item/49036129 | résultat de recherche seulement |
| https://www.arch.be/docs/invent/archives-africaines/AIMO-GG.pdf | résultat de recherche seulement |
| https://www.africamuseum.be/ (catalogue de la bibliothèque du Congo indépendant) | résultats de recherche seulement |
| Rapports internes 02 et 06 (`docs/01-etat-des-lieux/`) | lus (dépôt local) |
