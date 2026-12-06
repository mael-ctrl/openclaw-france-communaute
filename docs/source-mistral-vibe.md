# Veille Mistral Vibe — croissance du 6 décembre 2026

## Une amélioration

Ajout du flux primaire `https://github.com/mistralai/mistral-vibe/releases.atom`,
libellé « Mistral Vibe (releases, préversions incluses) », anglais, priorité 3.
Le catalogue, l'export OPML et le compteur généré de Transparence passent de
52 à **53 sources**. Les 52 entrées précédentes sont identiques et dans le même ordre.

Effet attendu : compléter la couverture des agents de code avec les annonces
primaires de Mistral, à côté de Claude Code, Codex et Gemini CLI. Aucun gain
d'audience mesuré. Le collecteur et l'export existants sont réemployés ; aucun
code amont copié, installé ou exécuté, aucune dépendance nouvelle.
Budget DeepSeek de 30 €/mois, quotas et fenêtre de fraîcheur de trois jours
inchangés. La priorité départage les dates égales, sans réserver de quota.
Les préversions ne sont pas filtrées.

## Qualification en lecture seule

- Recherche GitHub puis dépôt primaire retenu : [mistralai/mistral-vibe](https://github.com/mistralai/mistral-vibe),
  description API « Minimal CLI coding agent by Mistral ».
- Révision consultée : `0634fdb8368ad71b1f52597c2ad82339f5163d87` ; dernier
  push API observé `2026-12-03T15:33:00Z`, distinct de la date des releases.
- Licence Apache-2.0 : API et [LICENSE épinglé](https://github.com/mistralai/mistral-vibe/blob/0634fdb8368ad71b1f52597c2ad82339f5163d87/LICENSE)
  concordants, octets vérifiés contre le blob Git `d7e573ea8f633ddad1f70ba82c65e6c55893c965`.
- HTTPS strict à **13:02:02 UTC** : HTTP 200, `application/atom+xml`,
  142 099 octets ; SHA256 `595c6d8a7c1c8eacd21179b19330867e08631e1d9f0ea573873fb53e5b1b6731`.
- Le vrai parseur du média sur les octets conservés relève dix entrées datées,
  dont **une dans les trois jours** : v3.2.1, date du flux
  `2026-12-03T17:54:07+00:00`. Candidat de collecte, pas publication attestée.
  Aucune date modifiée ni fenêtre élargie.

## Validation locale

Base `b90fcab42279b23e917c6c0d4d06a1e24dae77b3`. Le pull rebase du clone
partagé est réellement refusé à cause des conflits, laissés intacts ; pull
réussi seulement dans le worktree isolé sur `origin/main`. Rapport et
manifeste de la vague du 6 relus, sans réintégrer ses autres chantiers.

Contrat `tests/test_source_mistral_vibe.py` rouge puis vert : configuration
unique, projection OPML exacte et compteur généré. **565 tests Python
réussis** dans une copie séparée, puis vrai
`engine/run.py --essai --sans-redaction` terminé à **13:07:25 UTC** :
2 959 pages, zéro rédaction payante, transfert ou post Bluesky. Les sorties
de transfert de la suite appartiennent à ses doubles de test, pas à ce run.
**697 fichiers protégés** (preuves/publications/contenus) restent identiques,
préfixe du journal intact. Aucune donnée de recette reprise en production.
Clé chargée seulement pour lire le solde, jamais affichée. Les échecs de
flux Reddit et Usine Digitale sont conservés sans correction hors périmètre.

Preuves privées sous `crabe-chantiers/croissance/2026-12-06-mistral-vibe/` :
qualification, rouge/vert, suite, essai et `validation.json`. Une seule copie
de recette séquentielle, aucun ancien lot purgé. Ces contrôles ne sont pas
une preuve de publication ; celle-ci exige encore les blobs distants et
les lectures HTTPS de l'OPML et du compteur.

## Publication vérifiée à 13:46 UTC

Commit de l'amélioration **`8e5e9c9083299030e02199f91bec4f79c873c951`** :
les trois blobs ont été relus identiques sur `main` distant. Dispatch unique
`47653198437`, d'abord en attente ; aucun run relancé ni annulé par la mission.
L'ancien run `47652340226` s'est terminé annulé pendant le pipeline, avec
sauvegarde sautée. La livraison ciblée a attendu sa fin, puis contrôlé les
listes paginées de tous les statuts actifs : seul le nouveau catalogue
était encore actif. Ce contrôle n'est pas un verrou transactionnel.

À **13:45:47 UTC**, transfert SFTP des deux seules cibles, clé hôte épinglée
avant le secret, sauvegardes et préimages exactes, fichiers temporaires puis
renommage, relectures SFTP et deux lectures HTTPS exactes. Recontrôle
indépendant en lecture seule à **13:46:08–09 UTC** :

- `/veille/sources.opml` : **53 couples nom-URL exacts**, 6 697 octets,
  SHA256 `92093ded865ace9d5a7b4e212bc757d3c27a5f4221df9f1c5f3507a667ac493f` ;
- `/transparence/` : **seul compteur passé de 52 à 53**, 44 949 octets,
  SHA256 `329a9220c9439bea5988ce015c8caf649ce646252a1e27ff90c76dc68f4124a0`.

Autres octets/statistiques de Transparence, règles racine, règles de veille
et CORS Skool conservés. Preuves privées : `livraison/preflight.json`,
`livraison/https-result.json` et `recontrole-01/result.json`. Aucun autre
contenu du site ni donnée de recette transféré. Les contrats cloud ont
réussi à **13:47:59 UTC**. Le cloud reste en cours au relevé de 13:48:16 :
cette publication ciblée ne vaut pas clôture du pipeline ou
sauvegarde d'état réussie. Prochain contrôle : issue du run déjà lancé,
sans nouveau dispatch ; aucune brève Mistral ni hausse de trafic déduite.
