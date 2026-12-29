# 02 — Plateforme Cloudflare : état des lieux au 2026-12-28

> Mission 02 de l'état des lieux de rdcdata.org. Sources : uniquement `developers.cloudflare.com`
> (docs + changelogs officiels) et, à la marge, `blog.cloudflare.com` / `cloudflare.com` (tarifs Zero Trust).
> Convention : **[doc]** = confirmé par la documentation officielle (URL citée) ; **[déduit]** = inférence
> de l'auteur, non vérifiée ; **[constaté]** = observé dans le dépôt local.
> Aucune commande `--remote`, `deploy` ni opération sur un compte Cloudflare n'a été exécutée.

---

## 1. Résumé

1. La pile imposée (Workers + D1 + R2 + Workflows + Cron + Containers) est **entièrement disponible et GA** sauf deux briques en bêta qui nous concernent : la **réplication en lecture D1** (bêta publique depuis 2025) et le **SDK Python des Workflows**. Containers est GA depuis le 2026-04-13 (Workers Paid uniquement).
2. **Workers Paid (5 $/mois) est obligatoire** : Containers n'existe pas en Free, et la stratégie « une base D1 par thème » × 3 environnements dépasse la limite Free de 10 bases.
3. D1 : 10 Go par base (non extensible), 50 Mo max par résultat (depuis le 2026-11-04), 100 paramètres liés par requête, **aucune jointure inter-bases** documentée, une base = un seul thread. FTS5 et fonctions JSON disponibles. **Pas d'emplacement D1 en Afrique** : primaire en Europe de l'Ouest (`weur`) + cache edge agressif.
4. R2 : egress gratuit, 5 TiB/objet, accès public via **domaine personnalisé** (r2.dev réservé au dev). Prix Standard passé à 0,0185 $/Go-mois.
5. **Renommages majeurs au 2026-10-01** : R2 Data Catalog → **Basin Catalog**, R2 SQL → **Basin SQL** (GA, jointures et agrégats supportés, 2,50 $/To scanné). Intéressant plus tard pour microdonnées / grilles H3, inutile au MVP.
6. **Pages n'est plus recommandé** pour un nouveau site : la doc dit d'utiliser Workers (+ Static Assets).
7. Nouvelle CLI **`cf` 1.0 GA le 2026-12-08**, « CLI par défaut recommandée » ; mais la conversion Wrangler → `cf` ne convertit ni Workflows ni Containers, et l'outil de test Vitest documenté ne référence que la config Wrangler. Recommandation : rester sur **Wrangler v4 + `wrangler.jsonc`** pour la fondation, ADR de réévaluation.
8. `@cloudflare/vitest-pool-workers` est **remplacé** par `@cloudflare/vitest-plugin`.
9. Livrable clé : architecture cible en §3 (R1), avec la répartition D1 / R2 / KV / Basin et les seuils de bascule (§3, R3).

---

## 2. Constats détaillés

### 2.1 D1 (SQLite serverless)

**Limites** — source : https://developers.cloudflare.com/d1/platform/limits/ [doc]

| Limite | Workers Free | Workers Paid |
|---|---|---|
| Bases par compte | 10 | 1 000 000 (100 000 incluses, puis 0,10 $/base/mois) |
| Taille max d'une base | 500 Mo | **10 Go — « cannot be increased »** |
| Stockage par compte | 5 Go | 1 To (augmentable sur demande) |
| Time Travel | 7 jours | 30 jours |
| Requêtes par invocation Worker | 1 000 | 10 000 (configurable jusqu'à 10 M) |
| Colonnes par table / par résultat | 100 | 100 |
| Taille max chaîne / BLOB / ligne | 2 Mo | 2 Mo |
| Longueur max d'une instruction SQL | 100 Ko | 100 Ko |
| **Paramètres liés par requête** | **100** | **100** |
| Termes SELECT dans un composé (UNION…) | 5 | 5 |
| Longueur motif LIKE/GLOB | 50 octets | 50 octets |
| Bindings par script Worker | ~5 000 | ~5 000 |
| Durée max d'une requête | 30 s | 30 s |
| Import de fichier (`d1 execute`) | 5 Go | 5 Go |
| **Taille max d'un résultat** | **50 Mo (appliqué depuis le 2026-11-04)** | idem |

- Connexions simultanées : **6 par invocation de Worker** [doc, même page].
- Chaque base est **mono-thread** : ~1 000 req/s si la requête moyenne dure 1 ms, ~10 req/s à 100 ms ; au-delà, file d'attente puis erreur « overloaded ». `batch()` réduit le surcoût par requête [doc, même page].
- Le changelog confirme la limite de 50 Mo (import/export REST exemptés) : https://developers.cloudflare.com/changelog/product/d1/ [doc]
- Depuis le 2026-09-01, en Free, les requêtes échouent quand le quota journalier de lignes lues/écrites est dépassé (jusqu'à minuit UTC) [doc, changelog D1].

**Tarification** — https://developers.cloudflare.com/d1/platform/pricing/ [doc]

| | Free | Paid |
|---|---|---|
| Lignes lues | 5 M/jour | 25 milliards/mois inclus, puis 0,001 $/M |
| Lignes écrites | 100 000/jour | 50 M/mois inclus, puis 1,00 $/M |
| Stockage | 5 Go | 5 Go inclus, puis 0,75 $/Go-mois |

- Les « lignes lues » comptent les lignes **parcourues**, pas renvoyées : un scan complet de 5 000 lignes = 5 000 lignes lues. Un index ajoute une écriture par écriture touchant la colonne indexée. Pas d'egress facturé. Les requêtes lancées depuis le dashboard / CLI sur une base distante sont facturées [doc].
- Une base vide ≈ 12 Ko [doc].

**Réplication en lecture et Sessions API** — https://developers.cloudflare.com/d1/best-practices/read-replication/ [doc]
- Statut : la page ne dit pas « GA » ; le changelog ne contient que l'annonce **« Public Beta » (2025-04-10)** et aucune entrée GA en 2026 → **considérer comme bêta** [doc : https://developers.cloudflare.com/changelog/product/d1/ ; statut actuel = déduit de l'absence d'annonce GA].
- Activation par base (dashboard, `cf d1 edit … --read-replication-mode auto`, ou API REST). Désactivation : jusqu'à 24 h.
- Sans la Sessions API, **toutes** les requêtes vont au primaire. `withSession()` / `"first-unconstrained"` (défaut), `"first-primary"`, ou reprise d'un *bookmark* (`getBookmark()`, typiquement transmis dans l'en-tête `x-d1-bookmark`). Cohérence séquentielle (lecture de ses propres écritures, lectures monotones…).
- Répliques automatiques dans ENAM, WNAM, WEUR, EEUR, APAC, OC. Aucun surcoût. Sessions API **uniquement via le binding Worker** (pas via REST).
- En local, `served_by_region` / `served_by_primary` sont `undefined`.

**Emplacement** — https://developers.cloudflare.com/d1/configuration/data-location/ [doc]
- Indices : `wnam`, `enam`, `weur`, `eeur`, `apac`, `oc`. **« D1 location hints are not currently supported for … Africa (`afr`) … D1 databases do not run in these locations. »**
- Juridictions `eu`, `fedramp`, `us` (fixées à la création uniquement).

**Time Travel** — https://developers.cloudflare.com/d1/reference/time-travel/ [doc]
- Toujours actif, gratuit, restauration à la minute près sur 7 j (Free) / 30 j (Paid). Restauration **destructive** (écrase la base, annule les requêtes en cours) ; elle renvoie un bookmark permettant d'annuler. Pas de clonage/fork (prévu). Pour une rétention plus longue, la doc suggère d'exporter vers R2 avec Workflows.

**Import / export** — https://developers.cloudflare.com/d1/best-practices/import-export-data/ [doc]
- Import : `wrangler d1 execute --file` ou API REST `/import`, fichiers ≤ 5 GiB ; `.sqlite3` bruts non importables (passer par `sqlite3 .dump` et retirer `BEGIN TRANSACTION`/`COMMIT`/`_cf_KV`). Ordre des tables à respecter pour les clés étrangères (`PRAGMA defer_foreign_keys = true`).
- Export : `wrangler d1 export` (table seule, schéma seul, données seules). **Un export en cours bloque les autres requêtes de la base.** Précision numérique limitée à 52 bits (grands int64).
- Tables virtuelles (FTS5) : **contradiction documentaire** — la page dit « Export is not supported for virtual tables, including databases with virtual tables » ; le changelog du 2026-11-12 dit que l'export est désormais possible mais que le dump « ne fonctionne qu'avec la CLI SQLite et ne peut pas être réimporté dans D1 » (https://developers.cloudflare.com/changelog/product/d1/). Dans les deux cas : **une base contenant du FTS5 n'est pas restaurable simplement par export/import**.
- La CLI `cf` n'a pas encore de commande d'export (même page).

**Migrations** — https://developers.cloudflare.com/d1/reference/migrations/ [doc]
- Fichiers `.sql` numérotés dans `migrations/` ; table de suivi `d1_migrations` ; clés `migrations_dir`, `migrations_table`, `migrations_pattern` (sous-dossiers, depuis le 2026-05-29). Commandes `create` / `list` / `apply`. **Aucun mécanisme de rollback (down-migration) documenté.** `cf` et Wrangler sont « wire-compatible » (même table de suivi).

**SQL disponible** — https://developers.cloudflare.com/d1/sql-api/sql-statements/ [doc]
- Extensions : **FTS5** (dont `fts5vocab`), **fonctions JSON**, fonctions mathématiques.
- PRAGMA supportés : `table_list`, `table_info`, `index_list`, `foreign_key_list`, `quick_check`, `foreign_key_check`, `foreign_keys`, `defer_foreign_keys`, `optimize`, etc. (valables pour la transaction en cours seulement).
- **Rejet de `BEGIN` / `COMMIT` / `ROLLBACK` / `SAVEPOINT`** via binding et REST : utiliser `env.DB.batch([...])`, qui s'exécute dans une seule transaction (https://developers.cloudflare.com/d1/worker-api/d1-database/).
- `ATTACH` : non mentionné par la doc. **Requêtes inter-bases : aucune documentation ne les décrit** ; la doc décrit un binding par base (https://developers.cloudflare.com/d1/reference/faq/, https://developers.cloudflare.com/d1/platform/limits/). → **[déduit] jointures inter-bases impossibles en SQL ; à faire dans le Worker ou dans l'ETL.**
- JSON (https://developers.cloudflare.com/d1/sql-api/query-json/) [doc] : `json_extract`, `->`, `->>`, `json_each`, `json_tree`, `json_group_array`, `json_set`/`json_patch`… ; colonnes générées `STORED` indexables à partir de chemins JSON. JSONB : non mentionné.
- Index (https://developers.cloudflare.com/d1/best-practices/use-indexes/) [doc] : index multi-colonnes (préfixe gauche), index partiels, `PRAGMA optimize` après création, `EXPLAIN QUERY PLAN` (`SEARCH … USING INDEX` vs `SCAN`). Index non modifiables (drop + create).
- D1 Insights recommande des index manquants (bêta, 2026-11-25) [doc, changelog D1].

**Stratégie « une base par thème »**
- La doc encourage explicitement la mise à l'échelle horizontale : « D1 is designed for horizontal scale out across multiple, smaller (10 GB) databases » (https://developers.cloudflare.com/d1/reference/faq/) [doc].
- Conséquences [déduit] : pas de jointure SQL entre thèmes ; une requête Worker ne peut ouvrir que 6 connexions D1 simultanées → un écran « profil de province » agrégeant 8 thèmes ne doit pas interroger 8 bases en direct à chaque requête.

**Développement local** — https://developers.cloudflare.com/d1/best-practices/local-development/ [doc]
- `wrangler dev` émule D1 localement (même moteur SQLite, via Miniflare/workerd), persistance par défaut, `--persist-to` pour un emplacement partagé/CI. `"remote": true` permet de cibler la base distante (« Any changes … cannot be undone » → **à proscrire dans ce projet**).
- [constaté] Le prototype utilise déjà 3 bases locales dans `.wrangler/` ; `package.json` épingle `wrangler ^4.161.0`, version installée **4.177.0**.

### 2.2 R2 (stockage objet) et Basin (ex-R2 Data Catalog / R2 SQL)

**Limites R2** — https://developers.cloudflare.com/r2/platform/limits/ [doc]
- Buckets : 1 000 000 (100 000 inclus, puis 0,10 $/mois). Objets et stockage par bucket : illimités.
- Objet : 5 TiB (4,995 TiB effectifs) ; PUT unique : 5 GiB ; multipart : 10 000 parts max. Clé : 1 024 octets ; métadonnées : 8 192 octets.
- 100 domaines personnalisés par bucket ; **1 écriture/s sur une même clé** (sinon 429) ; r2.dev : limité (« hundreds of requests per second »), non destiné à la production ; API REST : 1 200 req / 5 min.
- Parts multipart : 5 MiB à 5 GiB, toutes de même taille sauf la dernière ; Wrangler limité à 315 Mo par upload, rclone conseillé pour le volume ; URL présignées disponibles ; API compatible S3 (boto3) (https://developers.cloudflare.com/r2/objects/upload-objects/) [doc].

**Tarification R2** — https://developers.cloudflare.com/r2/pricing/ [doc]

| | Standard | Infrequent Access |
|---|---|---|
| Stockage | **0,0185 $/Go-mois** (0,015 $ conservé jusqu'au 2027-03-15 pour les abonnements antérieurs au 2027-01-01) | 0,01 $/Go-mois |
| Classe A (écritures) | 4,50 $/M | 9,00 $/M |
| Classe B (lectures) | 0,36 $/M | 0,90 $/M |
| Récupération | — | 0,01 $/Go |
| **Egress Internet** | **gratuit** | gratuit |
| Durée minimale | — | 30 jours |

Gratuit (Standard seulement) : 10 Go-mois, 1 M opérations A, 10 M opérations B.

**Accès public** — https://developers.cloudflare.com/r2/buckets/public-buckets/ [doc]
- r2.dev : « intended for non-production traffic », limité en débit, pas de WAF.
- **Domaine personnalisé** (zone dans le même compte) : recommandé en production, cache Cloudflare (règle « Cache Everything » pour tout cacher), WAF, Access possibles. Avertissement : désactiver r2.dev quand on utilise WAF/Access.

**Notifications d'événements** — https://developers.cloudflare.com/r2/buckets/event-notifications/ [doc]
- `object-create` / `object-delete` → **Queue** ; filtres préfixe/suffixe ; 100 règles par bucket ; 5 000 msg/s par queue. Statut et support local : non précisés par la page.

**Basin (renommage du 2026-10-01)** — https://developers.cloudflare.com/changelog/post/2026-10-01-basin-ga/ [doc]
- Cloudflare Data Platform → **Basin** ; Pipelines → **Basin Pipelines** ; R2 Data Catalog → **Basin Catalog** ; R2 SQL → **Basin SQL**. Tous **GA**. Les anciennes ressources/API « continueront de fonctionner et seront dépréciées avec le temps » (sans date).
- **Basin Catalog** (https://developers.cloudflare.com/basin-catalog/) : catalogue Apache Iceberg REST géré, intégré au bucket R2 ; maintenance automatique (compaction, expiration de snapshots, optimisation des manifestes). Exemples de connexion : Spark, Snowflake, PyIceberg, Trino, StarRocks, **DuckDB (≥ 1.4.0 pour écrire ; DELETE sur tables partitionnées non supporté)** (https://developers.cloudflare.com/basin-catalog/config-examples/duckdb/, https://developers.cloudflare.com/basin-catalog/config-examples/pyiceberg/).
- **Basin SQL** (https://developers.cloudflare.com/basin-sql/, https://developers.cloudflare.com/basin-sql/reference/limitations-best-practices/) : moteur SQL distribué en lecture seule (« No writes ») ; SELECT, JOIN, CTE, fonctions fenêtres, ensembles, `EXPLAIN`. Pas de `UNNEST`/`PIVOT`/`LATERAL`. Requêtes coûteuses rejetées d'avance (400) ou en timeout ; aucune latence garantie. Interrogation documentée via `wrangler basin sql query` ; **accès depuis un Worker non documenté**.
- **Tarifs Basin** (https://developers.cloudflare.com/basin/platform/pricing/) : Catalog — 1 M opérations/mois incluses puis 9 $/M ; compaction 10 Go inclus puis 0,005 $/Go ; SQL — 10 Go scannés/mois inclus puis **0,0025 $/Go (2,50 $/To)**, minimum 10 Mo par requête ; Pipelines — ingestion gratuite, transformations 0,04 $/Go au-delà de 50 Go. Stockage R2 en sus. Disponibilité en Free : non précisée.
- Développement local : non couvert par la doc [doc : https://developers.cloudflare.com/basin/].
- **Intérêt pour rdcdata [déduit]** : pertinent pour des tables volumineuses (microdonnées d'enquêtes, grilles H3 fines, séries longues) interrogées de façon analytique, **pas** pour l'API publique interactive (latence non garantie, pas de binding Worker documenté). À évaluer en phase 2+.

### 2.3 Workers

**Limites** — https://developers.cloudflare.com/workers/platform/limits/ [doc]

| | Free | Paid |
|---|---|---|
| Requêtes | 100 000/jour | illimité |
| CPU par requête HTTP | 10 ms | 30 s par défaut, jusqu'à 5 min (`cpu_ms`) |
| CPU par Cron | 10 ms | 30 s (intervalle < 1 h) ; 15 min (intervalle ≥ 1 h) |
| Durée (wall) | HTTP illimitée tant que le client reste connecté ; Cron / Queue / alarme DO : 15 min | idem |
| Mémoire | 128 Mo par isolat | 128 Mo |
| Sous-requêtes | 50 | 10 000 (jusqu'à 10 M) |
| Connexions simultanées | 6 | 6 |
| Taille du Worker (non compressé) | 64 MiB | 64 MiB |
| Workers par compte | 100 | 500 |
| Cron Triggers par compte | 5 | 1 000 |
| Fichiers statiques par version | 20 000 | 100 000 |
| Taille d'un fichier statique | 25 MiB | 25 MiB |

- Corps de requête : 100 Mo selon le plan du **domaine** ; cache CDN : 512 Mo/objet (Free/Pro/Business).
- **Tarifs** (https://developers.cloudflare.com/workers/platform/pricing/) [doc] : Paid = minimum 5 $/mois ; 10 M requêtes/mois incluses (+0,30 $/M) ; 30 M ms CPU inclus (+0,02 $/M ms). **Requêtes vers les assets statiques gratuites et illimitées.**

**Static Assets vs Pages**
- Page d'accueil Pages : **« For new static and full-stack applications, use Cloudflare Workers. »** Pas de langage de dépréciation (https://developers.cloudflare.com/pages/) [doc].
- Fonctions réservées à Workers : déploiements progressifs, plugin Vite Cloudflare, Workers Logs, Cron, Containers, routes non-racine (https://developers.cloudflare.com/workers/static-assets/migration-guides/migrate-from-pages/) [doc].
- Static Assets (https://developers.cloudflare.com/workers/static-assets/) [doc] : `assets.directory`, binding `ASSETS`, `not_found_handling` (`single-page-application` / `404-page`), `run_worker_first` (motifs, exclusions `!`). **Les requêtes `Range` reçoivent un 200 complet, pas un 206** (https://developers.cloudflare.com/workers/static-assets/billing-and-limitations/) → les fichiers lus par plage (PMTiles, gros Parquet) doivent être servis depuis R2 ou via le Worker.
- Assets servis sous un préfixe d'URL (ex. `/blog/`) depuis le 2026-11-11 (https://developers.cloudflare.com/changelog/product/cf/) [doc].

**Frameworks** — https://developers.cloudflare.com/workers/framework-guides/ [doc]
- Listés : React + Vite, **Astro**, **React Router**, **Next.js (+ adaptateur OpenNext)**, Vue, RedwoodSDK, TanStack Start, **SvelteKit**, Vike, Nuxt, Qwik, Solid, Angular, Hono, etc. Aucun marqué bêta.
- Astro (https://developers.cloudflare.com/workers/framework-guides/web-apps/astro/) : `@astrojs/cloudflare` (v13+ avec Astro 6 pour `import { env } from "cloudflare:workers"`), site entièrement pré-rendu possible sans adaptateur ; **Astro 6.x/7.x exige Node.js ≥ 22.12.0** ; les sessions utilisent un KV `SESSION` provisionné automatiquement.
- SvelteKit (https://developers.cloudflare.com/workers/framework-guides/web-apps/sveltekit/) : `@sveltejs/adapter-cloudflare` ; piège : premier déploiement qui échoue si `worker-configuration.d.ts` n'existe pas (`wrangler types --check`).
- Le choix du framework relève d'une autre mission ; ici, tous les candidats sont supportés.

**Placement (ex-Smart Placement)** — https://developers.cloudflare.com/workers/configuration/placement/ [doc]
- Modes `smart`, `region` (ex. proche d'un cloud), `host`/`hostname` (expérimental). Seul `fetch()` de l'entrypoint par défaut est déplacé (pas `scheduled()`, ni RPC). Smart nécessite un trafic régulier, jusqu'à 15 min d'analyse. Vérifier via l'en-tête `cf-placement`.

**Cache API** — https://developers.cloudflare.com/workers/runtime-apis/cache/ [doc]
- `caches.default` ; **cache par datacenter**, non répliqué ; `delete` ne purge qu'un datacenter ; `Cache-Tag` honoré à l'écriture (purge par tag ensuite) mais non renvoyé par `match()` ; pas de `stale-while-revalidate` ; incompatible avec le Tiered Cache pour `cache.put`. Fonctionnel sur domaine personnalisé.

**Routes / domaines** : 1 000 routes par zone, 100 domaines personnalisés par zone [doc, page limites].

**Observabilité** — https://developers.cloudflare.com/workers/observability/logs/workers-logs/ [doc]
- `observability.enabled`, rétention max 7 jours, ingestion 0,5 Go/jour (Free) / 5 To (Paid), `head_sampling_rate`. Facturation Observability à partir du 2026-12-01 (tarif unitaire non lu).

### 2.4 Containers

- **GA depuis le 2026-04-13**, Workers Paid uniquement (https://developers.cloudflare.com/changelog/post/2026-04-13-containers-sandbox-ga/, https://developers.cloudflare.com/containers/) [doc]. Évolutions : `exec()` (2026-06-18), images Google Artifact Registry (2026-07-01), snapshots et politique `durable_object` en bêta publique (2026-09) [doc, changelog Containers via recherche].
- Modèle : chaque instance est pilotée par un **Durable Object** (`this.ctx.container`), démarrée à la demande, arrêtée sur inactivité (`inactivityTimeout`) ; config par Dockerfile + `max_instances`.
- **Types d'instance** (https://developers.cloudflare.com/containers/platform-details/limits/) [doc] :

| Type | vCPU | Mémoire | Disque |
|---|---|---|---|
| lite | 1/16 | 256 MiB | 2 Go |
| basic | 1/4 | 1 GiB | 4 Go |
| standard-1 | 1/2 | 4 GiB | 8 Go |
| standard-2 | 1 | 6 GiB | 12 Go |
| standard-3 | 2 | 8 GiB | 16 Go |
| standard-4 | 4 | 12 GiB | 20 Go |

  Types personnalisés jusqu'à 8 vCPU / 24 GiB / 40 Go par instance. Image ≤ disque de l'instance ; 50 Go de stockage d'images par compte.
- **Cycle de vie** (https://developers.cloudflare.com/containers/platform-details/architecture/) [doc] : **disque éphémère** ; démarrage à froid « souvent 1 à 3 s » ; `SIGTERM` possible avant arrêt planifié (délai non précisé) ; durée max d'exécution **non documentée** ; l'emplacement peut changer entre deux démarrages.
- **Tarifs** (https://developers.cloudflare.com/containers/pricing/) [doc] : inclus dans Paid — 25 GiB-h mémoire, 375 vCPU-min, 200 Go-h disque par mois ; au-delà 0,0000025 $/GiB-s, 0,000020 $/vCPU-s, 0,00000007 $/Go-s ; facturation par tranche de 10 ms d'exécution active (CPU sur usage réel, mémoire/disque sur provisionné) ; egress 0,025 $/Go en Amérique du Nord/Europe (1 To inclus), 0,04 $/Go ailleurs (500 Go inclus), **egress vers R2 facturé au même tarif**.
- **Accès aux bindings depuis le conteneur** (https://developers.cloudflare.com/containers/configuration/workers-connections/) [doc] : le conteneur appelle un nom d'hôte virtuel en HTTP ; `interceptOutboundHttp()` le route vers un `WorkerEntrypoint` qui utilise `this.env` (R2 montré en exemple ; D1 listé comme supporté sans exemple) ; fonctionne avec `enableInternet: false`.
- **Cron + conteneur** (https://developers.cloudflare.com/containers/examples/cron/) [doc] : exemple officiel `scheduled()` → DO → `start()` + `monitor()` ; pas de file des exécutions qui se chevauchent, **pas d'exactly-once → tâches idempotentes** ; la tâche doit tenir dans les limites du Cron (15 min wall).
- **Workflows + conteneur** : **aucun exemple officiel** trouvé. [déduit] Un `step.do()` peut appeler le DO conteneur (fetch/RPC) ; l'attente réseau ne consomme pas de CPU et la durée wall d'une étape est illimitée — à valider par un prototype.
- **Local** (https://developers.cloudflare.com/containers/local-dev/) [doc] : `wrangler dev` / `cf dev` construit et lance le conteneur via **Docker** (Docker Desktop, Colima…) ; pas de rechargement à chaud du conteneur (`[r]`), `max_instances` ignoré.
- **ETL Python [déduit]** : pdfplumber, camelot (dépend de Ghostscript/OpenCV), GeoPandas (GDAL/GEOS/PROJ) et DuckDB sont des paquets à dépendances natives → **image Docker dédiée**, type `standard-2` à `standard-4` pour des jointures spatiales nationales. Les Python Workers (Pyodide) ne sont pas une alternative documentée pour ces bibliothèques (https://developers.cloudflare.com/workers/languages/python/ ne les mentionne pas).

### 2.5 Workflows, Queues, Cron Triggers

**Workflows** — limites https://developers.cloudflare.com/workflows/reference/limits/ [doc]

| | Free | Paid |
|---|---|---|
| Étapes max par Workflow | 1 024 | 10 000 (jusqu'à 25 000) |
| CPU par étape | 10 ms | 30 s (jusqu'à 5 min) |
| Durée wall par étape | illimitée | illimitée |
| Retour d'étape / payload | 1 MiB | 1 MiB |
| État persisté par instance | 100 Mo | 1 Go |
| Instances concurrentes | 100 | 50 000 |
| `sleep` / `waitForEvent` max | 5 ans | 5 ans |
| Rétention des instances terminées | 3 j | 7 j (jusqu'à 30) |
| Reprises max par étape | 10 000 | 10 000 |

- API (https://developers.cloudflare.com/workflows/build/workers-api/) [doc] : `step.do(nom, { retries: { limit, delay, backoff }, timeout }, fn, { rollback })` ; `NonRetryableError` ; `step.sleep`, `sleepUntil`, `waitForEvent` (défaut 24 h) — utile pour une **validation humaine** avant publication ; `restart({ from })` réexécute à partir d'une étape en réutilisant les résultats en cache ; `createBatch` (100) ; `concurrency.limit` ; **`schedules` (cron) sur l'export du Workflow** (Wrangler ≥ 4.162.0 refuse `schedules` sur le binding). Annonce : https://developers.cloudflare.com/changelog/post/2026-06-02-cron-workflows/.
- Les retours > 1 Mo doivent passer par R2 (clé d'objet en retour) [déduit, cohérent avec la limite].
- **SDK Python des Workflows : bêta** (https://developers.cloudflare.com/workflows/python/, via recherche) — étapes en DAG par noms de paramètres.
- Tarifs (https://developers.cloudflare.com/workers/platform/pricing/) [doc] : Paid — 500 000 étapes/mois incluses (+0,80 $ / 100 000), stockage 1 Go-mois (+0,20 $/Go-mois) ; facturation des étapes/stockage pas avant la date du changelog de facturation.

**Queues** — https://developers.cloudflare.com/queues/platform/limits/ [doc]
- Message 128 Ko ; lot consommateur 100 messages ; 100 reprises max ; rétention jusqu'à 14 j (24 h en Free) ; 5 000 msg/s par queue ; backlog 25 Go ; 250 consommateurs concurrents ; consommateur 15 min wall / 30 s–5 min CPU ; `delaySeconds` ≤ 24 h.
- DLQ : `dead_letter_queue` dans la config consommateur ; défaut `max_retries` = 3 ; sans DLQ, messages supprimés ; rétention DLQ 4 j sans consommateur (https://developers.cloudflare.com/queues/configuration/dead-letter-queues/) [doc].
- Tarif Paid : 1 M opérations/mois incluses (+0,40 $/M) [doc, page pricing Workers].

**Cron Triggers** — https://developers.cloudflare.com/workers/configuration/cron-triggers/ [doc]
- **UTC** ; propagation jusqu'à 15 min après modification ; test local via **`/cdn-cgi/local/scheduled`** (paramètres `cron`, `time`) ou Local Explorer ; les crons ne tournent pas automatiquement en local ; Placement ne s'applique pas à `scheduled()`.

### 2.6 Autres produits

**KV** — https://developers.cloudflare.com/kv/platform/limits/, https://developers.cloudflare.com/kv/concepts/how-kv-works/ [doc]
- Valeur ≤ 25 MiB, clé ≤ 512 o, **1 écriture/s par clé**, 1 000 opérations par invocation ; propagation globale « up to 60 seconds or more » ; usages recommandés : config, listes, cache ; à éviter : écritures fréquentes, transactions, cohérence forte.
- Tarifs Paid : 10 M lectures/mois (+0,50 $/M), 1 M écritures (+5 $/M), 1 Go (+0,50 $/Go-mois) [doc, page pricing Workers].

**Durable Objects** — https://developers.cloudflare.com/durable-objects/platform/limits/ [doc]
- SQLite : 10 Go par objet (la FAQ mentionne 1 Go en Free — incohérence), 1 000 req/s (limite souple) par objet, 500 classes (Paid). Utiles ici pour : pilotage des conteneurs, verrous d'ETL, limiteur de débit strict.

**Analytics Engine** — https://developers.cloudflare.com/analytics/analytics-engine/limits/ [doc]
- 20 blobs + 20 doubles + 1 index par point ; 250 points par invocation ; **rétention 3 mois**. Tarification : non lue. Usage : statistiques d'usage de l'API (indicateurs les plus consultés).

**Vectorize** — https://developers.cloudflare.com/vectorize/platform/limits/ [doc] : 20 M vecteurs/index, 1 536 dimensions, 10 Ko de métadonnées, topK 50/100. **Pas d'émulation locale** (https://developers.cloudflare.com/workers/development-testing/).

**AI Search (ex-AutoRAG)** — https://developers.cloudflare.com/ai-search/, https://developers.cloudflare.com/ai-search/platform/limits-pricing/ [doc]
- Recherche hybride (sémantique + mots-clés, par défaut), binding Worker / REST / MCP. Sources : stockage intégré, R2, sites web, **D1 (bêta depuis le 2026-11-12 : indexe chaque ligne d'une requête en lecture seule)** (https://developers.cloudflare.com/changelog/product/d1/).
- Facturation depuis le **2026-12-01** : inclus 1 000 requêtes sémantiques + 1 000 plein texte/mois ; puis 0,75 $ / 1 000 requêtes sémantiques, 0,10 $ / 1 000 plein texte, stockage 2 $/Go-mois. 1 M fichiers/instance (500 k en hybride).
- Multilinguisme (lingala, swahili) : **non documenté**.

**Workers AI** — https://developers.cloudflare.com/workers-ai/models/, https://developers.cloudflare.com/workers-ai/platform/pricing/ [doc]
- Traduction : `@cf/meta/m2m100-1.2b` (0,342 $/M tokens entrée et sortie) ; **les langues couvertes ne sont pas listées sur la page** → support du lingala non confirmé. Embeddings multilingues : `@cf/baai/bge-m3` (0,012 $/M tokens), `embeddinggemma-2`, `qwen3-embedding-0.6b`. 10 000 neurones/jour gratuits ; 0,011 $ / 1 000 neurones au-delà. **Pas d'émulation locale.**

**Images** — https://developers.cloudflare.com/images/pricing/ [doc] : 5 000 transformations uniques/mois gratuites (images stockées ailleurs, ex. R2), puis 0,50 $ / 1 000. Usage : cartes et photos historiques (vignettes).

**Access / Zero Trust** — https://developers.cloudflare.com/cloudflare-one/applications/configure-apps/self-hosted-public-app/, https://developers.cloudflare.com/cloudflare-one/access-controls/applications/http-apps/authorization-cookie/validating-json/ [doc]
- Application auto-hébergée sur un nom d'hôte ou un chemin (`admin.rdcdata.org`), refus par défaut, IdP au choix. Côté Worker : valider l'en-tête **`Cf-Access-Jwt-Assertion`** (JWKS `https://<équipe>.cloudflareaccess.com/cdn-cgi/access/certs`, contrôle `aud` et `iss`, exemple avec `jose`) ou utiliser `ctx.access`.
- Plan Free : **50 utilisateurs**, carte bancaire requise (https://www.cloudflare.com/plans/, https://developers.cloudflare.com/cloudflare-one/account-limits/ — via recherche, pages non relues intégralement).

**Rate Limiting (binding)** — https://developers.cloudflare.com/workers/runtime-apis/bindings/rate-limit/ [doc]
- `ratelimits` : `limit`, `period` = 10 ou 60 s ; **compteurs par emplacement, approximatifs** ; pour une limite stricte globale → Durable Objects ; invisible dans le dashboard. Statut / prix : non précisés.

**WAF** — https://developers.cloudflare.com/waf/ [doc] : plan Free = règles personnalisées, **1 règle de rate limiting**, Free Managed Ruleset.

**Turnstile** — https://developers.cloudflare.com/turnstile/plans/ [doc] : Free = 20 widgets, 10 noms d'hôte par widget, défis illimités. Usage : formulaires (contact, demande de données, signalement d'erreur).

### 2.7 Outillage

**Wrangler v4 vs CLI `cf`**
- Chronologie (https://developers.cloudflare.com/changelog/product/cf/) [doc] : bêta 2026-09-28 → RC 2026-11-17 → **1.0 GA le 2026-12-08**.
- Annonce GA (https://developers.cloudflare.com/changelog/post/2026-12-08-general-availability/) [doc] : « `cf` is the recommended default CLI for all Cloudflare projects, both new and existing. » Exige Node LTS, `@cloudflare/vite-plugin` ≥ 2.0, **Wrangler ≥ 4.163.0** (les Workers non-Vite sont toujours construits par le bundler de Wrangler/esbuild). `cf init` génère un projet Vite+.
- **Nuance importante** : la même page de changelog dit aussi, pour un projet existant, d'« utiliser la CLI que le projet utilise déjà » ; la page « cf for Wrangler users » dit « You do not need to migrate a project to start using `cf` » et ne déprécie pas Wrangler (https://developers.cloudflare.com/cf/wrangler/). La page migrations D1 recommande `cf` pour les nouveaux projets (https://developers.cloudflare.com/d1/reference/migrations/).
- `cf` utilise **`cloudflare.config.ts`** (config TypeScript typée, `defineConfig`, `bindings.d1()`…, types générés dans `.cloudflare/types/index.d.ts`) et **ignore `wrangler.jsonc`** pour `dev`/`build`/`deploy` (https://developers.cloudflare.com/cf/projects/cloudflare-config/).
- `cf migrate` (https://developers.cloudflare.com/cf/wrangler/migrate/) [doc] : ne convertit **ni les Workflows ni les Containers** (à refaire à la main avec `exports.workflow()` / `defineContainer()`), ni l'historique des migrations DO ; chaque environnement devient un `case` de `switch (ctx.mode)` renvoyant une **config complète** ; `--mode` remplace `--env` ; `CLOUDFLARE_ENV` ignoré.
- `cf` : `cf d1 migrations list/apply` ciblent le **distant par défaut** (`--local` nécessaire) et exigent l'UUID de la base (https://developers.cloudflare.com/d1/reference/migrations/) → **risque d'exécution accidentelle en production**.

**`wrangler types`** : génère `worker-configuration.d.ts` ; `--check` utilisé par SvelteKit (https://developers.cloudflare.com/workers/framework-guides/web-apps/sveltekit/) [doc]. [constaté] script `npm run types` déjà présent.

**Tests Vitest** — https://developers.cloudflare.com/workers/testing/vitest-integration/ et https://developers.cloudflare.com/workers/testing/vitest-integration/migration-guides/migrate-to-vitest-plugin/ [doc]
- **`@cloudflare/vitest-plugin` (^1.0.0) remplace `@cloudflare/vitest-pool-workers` (^0.16)** ; plugin `cloudflareTest({ wrangler: { configPath: "./wrangler.jsonc" } })` ; stockage isolé par fichier de test ; helpers `cloudflare:test` (migrations D1 via `readD1Migrations` importé depuis la racine du paquet, alarmes DO, inspection des Workflows) ; guide de migration Vitest 3 → 4 présent.
- Remote-only en test : Vectorize, Workers AI (par défaut), mTLS ; Images limité ; **Containers non mentionné** ; `cloudflare.config.ts` non mentionné.

**Environnements (dev/staging/prod)** — https://developers.cloudflare.com/workers/wrangler/environments/ [doc]
- Bloc `env.<nom>` ; Worker déployé sous `<nom>-<env>` ; **bindings et variables non hérités : à redéclarer par environnement** ; sélection `--env` ou `CLOUDFLARE_ENV` (Vite : `CLOUDFLARE_ENV` uniquement) ; secrets par environnement (`wrangler secret put`, `.dev.vars.<env>` qui **remplace** `.dev.vars`) ; les noms d'environnement apparaissent dans des certificats publics.

**CI GitHub Actions** — https://developers.cloudflare.com/workers/ci-cd/external-cicd/github-actions/ [doc]
- Déploiement via `cloudflare/wrangler-action@v4` + secrets `CLOUDFLARE_API_TOKEN` / `CLOUDFLARE_ACCOUNT_ID`, jeton « Edit Cloudflare Workers » restreint. La page ne décrit pas de CI sans déploiement → [déduit] job de vérification sans aucun secret Cloudflare : `npm ci`, `tsc --noEmit`, `wrangler types --check`, `vitest` (Miniflare local), `wrangler d1 migrations apply --local`, `wrangler deploy --dry-run` (option non relue dans la doc pendant cette mission).

### 2.8 Matrice « local vs distant »

Sources : https://developers.cloudflare.com/workers/development-testing/, pages locales D1 et Containers citées plus haut [doc], sauf mention.

| Produit | `wrangler dev` / Miniflare | Remarque |
|---|---|---|
| Workers + Static Assets | Oui | |
| D1 | **Oui** (SQLite local, `--persist-to`) | Sessions API : métadonnées de région `undefined` |
| R2 | Oui [constaté dans le prototype] | page générale silencieuse sur le local |
| KV | Oui (simulation) | |
| Durable Objects | Oui (toujours local) | |
| Queues | Oui (queue locale, même avec `remote: true`) | Notifications R2 → Queue : non documenté en local |
| Workflows | Oui (uniquement local) | |
| Cron | Déclenchement manuel `/cdn-cgi/local/scheduled` | |
| Containers | Oui, **Docker requis** | pas de binding distant |
| Rate Limiting | Simulation locale | |
| Images | Partiel | |
| Workers AI | **Non** (distant uniquement) | |
| Vectorize | **Non** (`remote: true` obligatoire) | |
| AI Search, Analytics Engine, Basin | **Non documenté** | Basin : remplacer par DuckDB + Parquet locaux [déduit] |
| Access / Zero Trust | **Non** [déduit] | simuler le JWT en test |

---

## 3. Recommandations pour rdcdata.org

**R1 — Architecture cible (vue d'ensemble).** Fondée sur les constats §2 ; les choix de répartition sont [déduit] des limites citées.

```
                         ┌──────────────────────────── SOURCES ────────────────────────────┐
                         │ INS RDC (PDF) · HDX (COD-AB/PS) · Banque mondiale · OMS · FAO … │
                         └───────────────┬─────────────────────────────────────────────────┘
                                         │ (1) INGESTION
  Cron (UTC) ──► Workflow « collecte-<source> » (schedules sur l'export du Workflow)
                   step.do « découvrir »    : Worker, fetch métadonnées, détecte nouvelles versions
                   step.do « télécharger »  : Worker → R2 brut/ (immuable, clé = source/date/sha256)
                                         │
                                         │ (2) EXTRACTION / HARMONISATION (Python)
                   step.do « extraire »     : DO ─► Container ETL (image Python : pdfplumber, camelot,
                                              GeoPandas, DuckDB, H3) ; lit R2 brut/ via intercept
                                              HTTP, écrit R2 intermediaire/ (Parquet) + rapport qualité
                   step.waitForEvent « validation » (option : validation humaine via back-office)
                                         │
                                         │ (3) CHARGEMENT
                   step.do « charger D1 »   : Worker, batch() par lots (≤ 100 paramètres liés),
                                              ou fichier SQL importé (≤ 5 GiB) ; table de chargement
                                              puis bascule atomique de version (batch)
                   step.do « publier »      : écrit R2 publie/ (CSV/Parquet/GeoJSON/PMTiles
                                              versionnés), profils précalculés JSON, maj catalogue,
                                              purge cache par tag, invalide KV
                                         │
  ┌──────────────────────────────────────┴───────────────────────────────────────────────┐
  │ (4) STOCKAGE                                                                          │
  │  D1 rdcdata-catalogue : agrégats, variables, unités, classifications, territoires     │
  │                         (P-codes COD-AB + table de correspondance historique),        │
  │                         périodes, sources, licences, versions, traductions (4 langues)│
  │  D1 rdcdata-<thème>    : observations(agregat, variable, pcode, periode, valeur, …)   │
  │                         population · sante · economie · education · agriculture ·     │
  │                         infrastructures · environnement · … (1 base par thème)        │
  │  D1 rdcdata-histoire   : « référence historique » (séparée des indicateurs actuels)   │
  │  D1 rdcdata-recherche  : index FTS5 multilingue, ENTIÈREMENT reconstructible          │
  │  D1 rdcdata-admin      : journal ETL, comptes de validation, file éditoriale           │
  │  R2 rdcdata-brut       : téléchargements d'origine (privé)                            │
  │  R2 rdcdata-donnees    : publications versionnées, géométries, PMTiles, microdonnées, │
  │                         grilles H3 (Parquet) ; domaine perso donnees.rdcdata.org      │
  │  R2 + Basin Catalog    : (phase 2+) tables Iceberg pour gros volumes analytiques      │
  │  KV rdcdata-config     : version courante de chaque thème, drapeaux, catalogue JSON   │
  └──────────────────────────────────────┬───────────────────────────────────────────────┘
                                         │ (5) API
  Worker rdcdata-api (api.rdcdata.org) : /v1/agregats, /v1/territoires, /v1/series …
      → lit KV (version) → Cache API/CDN (clé incluant la version) → D1 Sessions API
      → Rate Limiting binding + 1 règle WAF ; Analytics Engine pour l'usage
                                         │ (6) FRONT
  Worker rdcdata-web (rdcdata.org) : Workers Static Assets + framework SSR/SSG (Astro,
      SvelteKit… — autre mission), i18n fr/ln/sw/en ; cartes : PMTiles lues depuis R2 (Range)
  Worker rdcdata-admin (admin.rdcdata.org) : protégé par Access (JWT vérifié), Turnstile
      sur formulaires publics
```

**R2 — Que mettre où.**

| Donnée | Stockage | Justification |
|---|---|---|
| Métadonnées (catalogue, territoires, unités, traductions) | D1 `rdcdata-catalogue` | relationnel, petit, requêtes fréquentes |
| Observations agrégées (province / territoire × période) | D1 thématique | requêtes indexées `(variable, pcode, periode)`, ≤ 10 Go/base (§2.1) |
| Données historiques | D1 `rdcdata-histoire` | exigence éditoriale de séparation |
| Index de recherche | D1 `rdcdata-recherche` (FTS5) | FTS5 disponible ; export/restauration des bases à tables virtuelles problématique (§2.1) → isoler et reconstruire |
| Fichiers bruts, PDF sources | R2 privé | 5 TiB/objet, egress gratuit (§2.2) |
| Téléchargements publics, géométries, PMTiles | R2 public via domaine perso | cache CDN + WAF ; assets statiques sans support `Range` (§2.3) |
| Microdonnées, grilles H3 fines, séries > Go | R2 Parquet → Basin Catalog (phase 2+) | SQL analytique à 2,50 $/To ; pas d'API interactive |
| Version courante par thème, drapeaux, JSON de catalogue | KV | lecture massive, peu d'écritures, propagation ≤ ~60 s (§2.6) |
| Profils précalculés (ex. fiche province multi-thèmes) | R2 (JSON) + cache | évite d'ouvrir > 6 connexions D1 par requête (§2.1) |
| Journaux ETL / audit | D1 `rdcdata-admin` + Workers Logs (7 j) | |

**R3 — Stratégie D1 et seuils de bascule.**
- Une base `catalogue` + une base par thème + `histoire` + `recherche` + `admin`, déclinées par environnement : `rdcdata-<thème>-<env>` (bindings redéclarés dans chaque `env`, §2.7).
- Les clés de jointure entre bases sont des **identifiants stables** (P-code COD-AB 2026 `COD.xxx`, code d'agrégat, code de variable) ; le libellé est résolu dans le Worker depuis le catalogue mis en cache. [déduit] Copier dans chaque base thématique une petite table `territoires` (P-codes + parent) uniquement si les filtres hiérarchiques l'exigent, synchronisée par l'ETL avec un numéro de version.
- Seuils [déduit des limites doc] :

| Indicateur | Seuil d'alerte | Action |
|---|---|---|
| Taille d'une base thématique | **5 Go** (50 % de 10 Go) | scinder en sous-thèmes (ex. `sante-paludisme`) ou archiver les périodes anciennes en Parquet R2 |
| Taille d'une base | 8 Go | scission obligatoire planifiée (10 Go non extensible) |
| Résultat de requête | > 10 Mo | pagination ; > 50 Mo = échec garanti → export précalculé R2 |
| Latence D1 p95 / erreurs « overloaded » | > 100 ms ou toute erreur | index (`EXPLAIN QUERY PLAN`), cache, réplication en lecture |
| Bases interrogées par requête API | > 6 | précalcul (profils R2) |
| Lignes lues | > 5 milliards/mois | revoir index et cache (25 milliards inclus) |
| Données de type microdonnées / maille fine | > ~1 Go par table ou besoin de SQL ad hoc | R2 Parquet + Basin Catalog / Basin SQL |
| Nombre de bases | > 100 000 | improbable ; 0,10 $/base ensuite |

- Primaire **`weur`** pour toutes les bases (pas d'option Afrique, §2.1) [déduit : région la plus proche de Kinshasa parmi les options] ; activer la réplication en lecture en production avec la Sessions API, en la considérant comme bêta.
- Les publications étant périodiques, **le cache edge est le principal levier de performance** pour l'Afrique centrale : réponses API `Cache-Control` long + clé de cache contenant la version du thème lue dans KV ; purge par tag à la publication.

**R4 — Chargement D1 sûr.** Inserts par `batch()` (transaction unique), lots dimensionnés selon 100 paramètres liés (ex. 7 colonnes → 14 lignes/instruction) et 100 Ko par instruction ; pour les gros volumes, fichier `.sql` via `d1 execute --file` (≤ 5 GiB). Pas de `BEGIN/COMMIT`. Chargement dans une table de staging puis bascule de version atomique. `PRAGMA optimize` après création d'index. (§2.1)

**R5 — Sauvegardes.** Time Travel (30 j) pour l'erreur humaine ; Workflow mensuel d'export vers R2 (recommandé par la doc pour la rétention longue) **hors heures de pointe** (l'export bloque la base). R2 `brut/` immuable = source de vérité permettant de tout reconstruire. Exclure les tables FTS5 des bases sauvegardées (base `recherche` reconstructible). (§2.1)

**R6 — ETL Python en Containers.** Une image unique `etl-python` (pdfplumber, camelot, GeoPandas, DuckDB, h3, pyarrow) en `standard-2` par défaut, `standard-4` pour le spatial ; pilotée par Durable Object, démarrée par une étape de Workflow ; accès R2 par intercept HTTP avec `enableInternet: false` lorsque possible ; tâches **idempotentes** (pas d'exactly-once) ; disque éphémère → tout résultat persiste dans R2. Le même code Python reste exécutable en local hors Cloudflare (`uv run`) — c'est le prototype actuel. Prototype requis pour valider l'appel conteneur depuis `step.do` (non documenté). (§2.4, §2.5)

**R7 — Orchestration.** Un Workflow par source (`collecte-hdx`, `collecte-banque-mondiale`, `collecte-ins`…) avec `schedules` cron, `retries` avec backoff exponentiel, `NonRetryableError` pour les erreurs de format, `waitForEvent` pour la validation humaine des extractions PDF, rétention 30 j des instances. Queues + DLQ seulement pour les traitements unitaires massifs (ex. une page PDF = un message). (§2.5)

**R8 — Front.** Workers + Static Assets, pas Pages (recommandation officielle). Node.js ≥ 22.12 si Astro 6/7. Cartes : PMTiles et gros fichiers servis depuis R2 (domaine perso), pas depuis les assets statiques (pas de 206). (§2.3)

**R9 — Recherche.** MVP : FTS5 dans `rdcdata-recherche` (titres, descriptions, mots-clés en 4 langues ; tokeniseur à tester sur le lingala et le swahili). Phase 2 : AI Search avec source D1 (bêta) ou Vectorize + `bge-m3`, après évaluation sur un jeu de requêtes réelles en ln/sw ; budget à suivre (facturation depuis le 2026-12-01). (§2.6)

**R10 — Traduction.** Workers AI (`m2m100`) seulement comme **aide au traducteur** dans le back-office, jamais publication automatique : la couverture du lingala n'est pas documentée. (§2.6)

**R11 — Sécurité et administration.** `admin.rdcdata.org` derrière Access (plan Free ≤ 50 utilisateurs), vérification du JWT dans le Worker ; Rate Limiting binding sur l'API (compteurs par emplacement, approximatifs) + la règle WAF de rate limiting gratuite ; Turnstile sur les formulaires publics ; r2.dev désactivé en production. (§2.6, §2.2)

**R12 — Outillage.** Conserver **Wrangler v4 + `wrangler.jsonc`** pour la fondation (Workflows et Containers non convertis par `cf migrate`, plugin Vitest documenté sur config Wrangler, `cf d1 migrations apply` distant par défaut). Utiliser `cf` en lecture seule (`cf docs search`). Rédiger un **ADR « migration vers cf »** à réévaluer au T2 2027. Relever l'épinglage `wrangler` à `^4.163.0` minimum (exigence de `cf` 1.0) — la version installée est déjà 4.177.0. (§2.7)

**R13 — Tests et CI.** Adopter directement **`@cloudflare/vitest-plugin`** (pas `vitest-pool-workers`) ; tests d'intégration sur D1 locale avec `readD1Migrations` ; CI GitHub Actions **sans aucun secret Cloudflare** : typecheck, `wrangler types --check`, Vitest, migrations `--local`, tests Python de l'ETL ; le déploiement reste un workflow séparé, manuel et soumis à approbation. (§2.7)

**R14 — Environnements.** `dev` (local uniquement, Miniflare), `staging`, `production` dans `wrangler.jsonc` ; tous les bindings redéclarés par environnement ; secrets via `wrangler secret put --env` et `.dev.vars` locaux non versionnés ; noms d'environnement neutres (certificats publics). (§2.7)

**R15 — Plan.** Souscrire **Workers Paid** avant toute mise en ligne : nécessaire pour Containers, pour > 10 bases D1, pour 10 ms → 30 s de CPU et pour 1 000 crons. Coût de base 5 $/mois ; les volumes du MVP restent très en deçà des quotas inclus [déduit]. (§2.1, §2.3, §2.4)

---

## 4. Risques et points d'attention

1. **Latence depuis la RDC** : aucune base D1 ne tourne en Afrique ; sans cache, chaque requête traverse vers l'Europe. Mitigation : cache edge versionné, précalculs R2.
2. **Plafond dur de 10 Go par base** : une base thématique mal découpée (ex. santé à l'échelle zone de santé × mois × indicateur) peut l'atteindre ; la scission a posteriori est coûteuse → surveiller dès le départ (seuils R3).
3. **Résultats > 50 Mo** échouent depuis le 2026-11-04 : tout endpoint « tout télécharger » doit passer par R2.
4. **Bêtas** : réplication en lecture D1, SDK Python des Workflows, AI Search source D1, politique `durable_object`/snapshots des conteneurs → ne pas en faire des dépendances critiques du MVP.
5. **Renommages en cours** (Basin, `cf`) : documentation et noms de commandes mouvants ; les anciens noms R2 Data Catalog / R2 SQL seront dépréciés sans date.
6. **CLI `cf`** : commandes D1 distantes par défaut → risque d'écriture en production ; GA depuis 20 jours seulement.
7. **FTS5 et sauvegarde** : bases à tables virtuelles non réimportables par export → isoler l'index (R3/R5).
8. **Conteneurs** : durée max d'exécution non documentée, `SIGTERM` possible (maintenance), disque éphémère, pas d'exactly-once ; egress conteneur → R2 facturé.
9. **Cache API par datacenter** : la purge via `cache.delete` n'est pas globale ; prévoir la purge par tag / clé versionnée.
10. **Rate limiting approximatif** (par emplacement) ; une limite stricte demande un DO.
11. **Coûts variables nouveaux** : Workers Logs/Observability et AI Search facturés depuis le 2026-12-01 ; prix R2 Standard en hausse (0,0185 $).
12. **Traduction automatique** non fiable pour le lingala (non documenté) → risque éditorial.
13. **Contradictions documentaires relevées** : export des tables virtuelles (page vs changelog) ; stockage DO en Free (10 Go vs 1 Go) ; taille max multipart R2 (TiB vs GiB dans une note).

## 5. Questions ouvertes

1. Migrer vers `cf` maintenant ou après stabilisation (ADR) ? Vérifier si `@cloudflare/vitest-plugin` supporte `cloudflare.config.ts`.
2. Appel d'un conteneur depuis `step.do` d'un Workflow : à prototyper (non documenté) ; durée max réelle d'un conteneur ?
3. Statut exact (GA ?) de la réplication en lecture D1 et de la Sessions API au 2026-12-28 — non confirmé.
4. Accès à Basin SQL depuis un Worker (binding / API HTTP) — non documenté sur les pages lues.
5. Tokeniseur FTS5 adapté au lingala/swahili (`unicode61` + `remove_diacritics` ?) — à tester.
6. Qualité de `m2m100` / `bge-m3` pour le lingala et le swahili — à évaluer sur un échantillon.
7. Granularité maximale prévue (zones de santé ~519, territoires ~145, H3 résolution ?) pour dimensionner les bases thématiques — à décider avec la mission modèle de données.
8. Le domaine `rdcdata.org` sera-t-il une zone Cloudflare (nécessaire pour les domaines R2 personnalisés et les Workers Custom Domains) ?
9. Région primaire `weur` vs `eeur` : mesurer la latence réelle depuis Kinshasa/Lubumbashi/Goma.
10. Tarification Analytics Engine et Workers Observability : pages non lues.
11. Option `wrangler deploy --dry-run` pour la CI : à confirmer dans la référence des commandes Wrangler.

## 6. Sources

Toutes consultées le 2026-12-28.

| URL | Statut |
|---|---|
| https://developers.cloudflare.com/d1/platform/limits/ | lue |
| https://developers.cloudflare.com/d1/platform/pricing/ | lue |
| https://developers.cloudflare.com/d1/best-practices/read-replication/ | lue |
| https://developers.cloudflare.com/d1/reference/time-travel/ | lue |
| https://developers.cloudflare.com/d1/best-practices/import-export-data/ | lue |
| https://developers.cloudflare.com/d1/sql-api/sql-statements/ | lue |
| https://developers.cloudflare.com/d1/reference/migrations/ | lue |
| https://developers.cloudflare.com/d1/reference/faq/ | lue |
| https://developers.cloudflare.com/d1/best-practices/local-development/ | lue |
| https://developers.cloudflare.com/d1/best-practices/use-indexes/ | lue |
| https://developers.cloudflare.com/d1/sql-api/query-json/ | lue |
| https://developers.cloudflare.com/d1/worker-api/d1-database/ | lue |
| https://developers.cloudflare.com/d1/configuration/data-location/ | lue |
| https://developers.cloudflare.com/changelog/product/d1/ | lue |
| https://developers.cloudflare.com/r2/platform/limits/ | lue |
| https://developers.cloudflare.com/r2/pricing/ | lue |
| https://developers.cloudflare.com/r2/data-catalog/ | lue (redirige vers le contenu Basin Catalog) |
| https://developers.cloudflare.com/r2-sql/ | lue (contenu Basin SQL) |
| https://developers.cloudflare.com/r2/buckets/event-notifications/ | lue |
| https://developers.cloudflare.com/r2/buckets/public-buckets/ | lue |
| https://developers.cloudflare.com/r2/objects/upload-objects/ | lue |
| https://developers.cloudflare.com/changelog/post/2026-10-01-basin-ga/ | lue |
| https://developers.cloudflare.com/basin/ | lue |
| https://developers.cloudflare.com/basin/platform/pricing/ | lue |
| https://developers.cloudflare.com/basin-sql/reference/limitations-best-practices/ | lue |
| https://developers.cloudflare.com/basin-catalog/ | lue |
| https://developers.cloudflare.com/basin-catalog/config-examples/duckdb/ | via résultat de recherche (extrait), non relue intégralement |
| https://developers.cloudflare.com/basin-catalog/config-examples/pyiceberg/ | via résultat de recherche (extrait), non relue intégralement |
| https://developers.cloudflare.com/workers/platform/limits/ | lue |
| https://developers.cloudflare.com/workers/platform/pricing/ | lue |
| https://developers.cloudflare.com/pages/ | lue |
| https://developers.cloudflare.com/workers/static-assets/ | lue |
| https://developers.cloudflare.com/workers/static-assets/billing-and-limitations/ | lue |
| https://developers.cloudflare.com/workers/static-assets/migration-guides/migrate-from-pages/ | lue |
| https://developers.cloudflare.com/workers/framework-guides/ | lue |
| https://developers.cloudflare.com/workers/framework-guides/web-apps/astro/ | lue |
| https://developers.cloudflare.com/workers/framework-guides/web-apps/sveltekit/ | lue |
| https://developers.cloudflare.com/workers/configuration/placement/ | lue |
| https://developers.cloudflare.com/workers/runtime-apis/cache/ | lue |
| https://developers.cloudflare.com/workers/observability/logs/workers-logs/ | lue |
| https://developers.cloudflare.com/workers/development-testing/ | lue |
| https://developers.cloudflare.com/workers/languages/python/ | lue |
| https://developers.cloudflare.com/containers/ | lue |
| https://developers.cloudflare.com/containers/platform-details/limits/ | lue |
| https://developers.cloudflare.com/containers/pricing/ | lue |
| https://developers.cloudflare.com/containers/platform-details/architecture/ | lue |
| https://developers.cloudflare.com/containers/local-dev/ | lue |
| https://developers.cloudflare.com/containers/configuration/workers-connections/ | lue |
| https://developers.cloudflare.com/containers/examples/cron/ | lue |
| https://developers.cloudflare.com/changelog/post/2026-04-13-containers-sandbox-ga/ | via résultat de recherche (extrait), non relue intégralement |
| https://developers.cloudflare.com/workflows/reference/limits/ | lue |
| https://developers.cloudflare.com/workflows/build/workers-api/ | lue |
| https://developers.cloudflare.com/workflows/python/ | via résultat de recherche (extrait) |
| https://developers.cloudflare.com/changelog/post/2026-06-02-cron-workflows/ | lue |
| https://developers.cloudflare.com/queues/platform/limits/ | lue |
| https://developers.cloudflare.com/queues/configuration/dead-letter-queues/ | lue |
| https://developers.cloudflare.com/workers/configuration/cron-triggers/ | lue |
| https://developers.cloudflare.com/kv/platform/limits/ | lue |
| https://developers.cloudflare.com/kv/concepts/how-kv-works/ | lue |
| https://developers.cloudflare.com/durable-objects/platform/limits/ | lue |
| https://developers.cloudflare.com/analytics/analytics-engine/limits/ | lue |
| https://developers.cloudflare.com/vectorize/platform/limits/ | lue |
| https://developers.cloudflare.com/ai-search/ | lue |
| https://developers.cloudflare.com/ai-search/platform/limits-pricing/ | lue |
| https://developers.cloudflare.com/workers-ai/models/ | lue |
| https://developers.cloudflare.com/workers-ai/platform/pricing/ | lue |
| https://developers.cloudflare.com/images/pricing/ | lue |
| https://developers.cloudflare.com/cloudflare-one/applications/configure-apps/self-hosted-public-app/ | lue |
| https://developers.cloudflare.com/cloudflare-one/access-controls/applications/http-apps/authorization-cookie/validating-json/ | lue |
| https://www.cloudflare.com/plans/ et https://developers.cloudflare.com/cloudflare-one/account-limits/ | via résultat de recherche (extrait), non relues |
| https://developers.cloudflare.com/workers/runtime-apis/bindings/rate-limit/ | lue |
| https://developers.cloudflare.com/waf/ | lue |
| https://developers.cloudflare.com/turnstile/ | lue |
| https://developers.cloudflare.com/turnstile/plans/ | lue |
| https://developers.cloudflare.com/cf/ | lue |
| https://developers.cloudflare.com/cf/wrangler/ | lue |
| https://developers.cloudflare.com/cf/wrangler/migrate/ | lue |
| https://developers.cloudflare.com/cf/projects/cloudflare-config/ | lue (80 % de la page) |
| https://developers.cloudflare.com/changelog/product/cf/ | lue |
| https://developers.cloudflare.com/changelog/post/2026-12-08-general-availability/ | lue |
| https://developers.cloudflare.com/workers/wrangler/ | lue (ne précise pas la version majeure) |
| https://developers.cloudflare.com/workers/wrangler/environments/ | lue |
| https://developers.cloudflare.com/workers/testing/vitest-integration/ | lue |
| https://developers.cloudflare.com/workers/testing/vitest-integration/migration-guides/ | lue |
| https://developers.cloudflare.com/workers/testing/vitest-integration/migration-guides/migrate-to-vitest-plugin/ | lue |
| https://developers.cloudflare.com/workers/ci-cd/external-cicd/github-actions/ | lue |

Pages non trouvées / inaccessibles : aucune page n'a renvoyé d'erreur ; plusieurs pages ne couvraient pas les points recherchés (signalé « non documenté » dans le texte).
