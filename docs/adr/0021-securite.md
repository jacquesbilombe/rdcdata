# ADR 0021 — Sécurité

- Statut : accepté (proposition v2, 2026-12-28, corrigée après la revue indépendante `docs/05-revues/revue-du-plan.md`)
- Décideurs : porteur du projet ; rédigé avec l'appui d'agents de recherche et de revue

## Contexte
Le portail expose une API publique, un back-office de relecture et traite des sujets sensibles (conflits de l'Est, élections) ; des relecteurs nommés peuvent être exposés.

## Décision
1. Back-office derrière **Cloudflare Access** avec vérification du JWT dans le Worker ; rôles dans `admin.person`.
2. Aucun secret dans le dépôt ; secrets Cloudflare par `wrangler secret` ; CI sans secret Cloudflare (ADR 0014).
3. **Limitation de débit** sur l'API et Turnstile sur les formulaires publics (signalement).
4. R2 : `rdcdata-brut` privé, `rdcdata-donnees` servi par domaine, r2.dev désactivé.
5. Journal d'audit en ajout seul (`admin.audit_log`).
6. Identités des relecteurs : jamais publiées sans accord ; seuls des rôles apparaissent publiquement (ADR 0016, point 10).

## Conséquences
À mettre en place avant toute mise en ligne ; revue de sécurité avant la phase 1.

## Sources
Rapport 02 §R11 ; rapport 05 (charte) ; revue du plan I13, risque 2.
