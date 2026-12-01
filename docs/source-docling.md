# Veille Docling — croissance du 30 novembre, reprise le 1er décembre

## Une amélioration

Ajout du flux primaire `https://github.com/docling-project/docling/releases.atom`,
libellé « Docling (releases, préversions incluses) », anglais, priorité 3.
Les 47 sources existantes restent identiques et dans le même ordre ; catalogue,
export OPML et compteur passent à 48 sources.

Effet attendu : enrichir la veille sur la préparation de documents pour les
applications d'IA, en complément des frameworks RAG déjà suivis. Aucun gain
d'audience mesuré. Réemploi du collecteur existant, sans installation, copie
ni exécution du logiciel Docling, et sans dépendance supplémentaire.
Budget DeepSeek de 30 €/mois, quotas et fenêtre de fraîcheur de trois jours
inchangés. La priorité départage seulement les dates égales ; elle ne réserve
pas de place à cette source. Les préversions ne sont pas filtrées.

## Qualification réellement effectuée le 1er décembre 2026

- Recherche GitHub puis dépôt retenu : [docling-project/docling](https://github.com/docling-project/docling).
- Révision consultée : `4335cd36b13d927a3d3bc71d6b08e351251e6ff4` ; dernier
  push observé par API : `2026-11-30T12:51:54Z`.
- Licence MIT, API et lecture du [LICENSE épinglé](https://github.com/docling-project/docling/blob/4335cd36b13d927a3d3bc71d6b08e351251e6ff4/LICENSE),
  octets contrôlés contre le blob `6684a401bf0f700fd37104ab7c8da340036f7166`.
  Référencer le flux ne constitue pas une adoption de son code.
- HTTPS strict à 08:04:08 UTC : HTTP 200, 95 073 octets ; SHA256
  `f30b7146a2a6a9862c5051e9f088b757903b66f9e9ec941a1b76a7dcc94630a9`.
- Vrai parseur du média sur les octets conservés : dix entrées datées,
  dernière date affichée par le flux `2026-11-30T11:58:16+00:00` ; **un candidat
  dans la fenêtre de trois jours**. Le pipeline réel retrouve une nouveauté
  Docling, sans rédaction pendant la recette : ce n'est pas une brève publiée.

## Recette isolée

Base `6c94a7cdb6a74e9c4a3876c60548c821602cb44f`. Le Bureau n'est pas lisible
comme dépôt dans le cron ; le clone de secours est en rebase avec conflits,
laissé intact. Worktree propre sur `origin/main`, pull rebase réussi uniquement
dans cet arbre. Rapport et manifeste du 30 novembre relus ; aucun des lots
préparatoires Git/FTP/kit intégré par cette mission.

Contrat `tests/test_source_docling.py` rouge avant ajout, vert après : unicité,
configuration exacte, projection OPML et compteur. **514 tests Python réussis**
dans une copie séparée. Vrai `engine/run.py --essai --sans-redaction` réussi :
2 713 pages, zéro rédaction payante, zéro transfert et zéro post Bluesky.
Clé chargée seulement pour le contrôle du solde, jamais affichée. Les échecs
des flux Reddit et Usine Digitale sont conservés dans le journal privé de
recette, pas corrigés ni masqués par cette mission.

Les 68 fichiers de preuves/publications contrôlés sont inchangés et le préfixe
du journal est intact. Aucune donnée de recette reprise dans Git. Pièces
privées : `crabe-chantiers/croissance/2026-11-30-docling/`, qualification,
validation, logs rouge/vert, suite et pipeline. Ces contrôles locaux ne
prouvent pas à eux seuls la publication ; les observations de livraison
suivent séparément.

## Livraison du 1er décembre — publication ciblée vérifiée

Commit de code `574ba6b9e619a466953518efc0cc4c6df14edea9`, après rebase sur
`a49a86e5145f1cb6fcd6a6af7fbc37a34121dbe3` : **30 contrats sources rejoués
avec succès**. Les recettes répétées ne s'additionnent pas. Push non forcé
sur `main` et dispatch du run `46604962057` effectués.

À 08:13:50 UTC, préflight SFTP : clé hôte épinglée avant le secret, sauvegarde
des deux cibles, ancien OPML exact au catalogue parent de 47 sources, égalité
HTTPS/SFTP. Inventaire paginé des runs actifs : seul le run sur notre SHA
reste actif, aucun ancien catalogue en attente observé ; aucun pipeline local
de publication détecté. Ce contrôle n'est pas un verrou transactionnel.

À **08:14:16 UTC**, livraison ciblée par fichiers temporaires et renommage,
relecture SFTP exacte puis **deux relectures HTTPS canoniques identiques** :
- `/veille/sources.opml` : 6 059 octets, les 48 couples nom-URL exacts,
  SHA256 `2f9ef29023dbd7c873e8d053e7b3eda0eefd7657e78872038c3ae7af6237e469`.
- `/transparence/` : 42 745 octets, compteur 48,
  SHA256 `446a24e36ec869bc3096050bf419cb3654834641cf344e45dec0766624b29969`.

Seul le compteur de Transparence a changé : ses autres octets et statistiques
servies sont préservés. Règles racine, `veille/.htaccess` et CORS Skool inchangés.
Pièces privées : `livraison/preflight.json`, `sftp-result.json`, `https-result.json`
et corps avant/après. Le cloud est encore en cours à ce relevé ; sa clôture et
sa sauvegarde d'état ne sont pas déduites de cette publication ciblée.
