# Veille WhisperX — croissance du 1er décembre 2026

## Une amélioration

Ajout du flux primaire `https://github.com/m-bain/whisperX/releases.atom`,
libellé « WhisperX (releases, préversions incluses) », anglais, priorité 3.
Les 48 autres sources restent identiques et dans le même ordre. Le catalogue,
l'export OPML et le compteur de Transparence passent à 49 sources.

Effet attendu : compléter la veille sur l'IA audio, la transcription et
l'alignement temporel, sans promettre de performance ni de hausse d'audience.
Le collecteur existant est réemployé : aucune installation ou exécution de
WhisperX, aucune copie de son code, aucune dépendance nouvelle.
Budget DeepSeek de 30 €/mois, quotas et fenêtre de fraîcheur de trois jours
inchangés. La priorité départage les dates égales, sans réserver de quota.
Les préversions ne sont pas filtrées.

## Qualification en lecture seule

Recherche de dépôts primaires de transcription : `SYSTRAN/faster-whisper`
(MIT, dernier push observé le 25/11/2026) et `m-bain/whisperX` (BSD-2-Clause,
dernier push le 21/11/2026). Un seul flux ajouté : WhisperX. Ces dates de
push ne sont pas des dates de publication de versions.

- Dépôt retenu : [m-bain/whisperX](https://github.com/m-bain/whisperX).
- Révision consultée : `8d8e43bf3698dd1df4b011c0f1a8dd1d468ae365`.
- Licence BSD-2-Clause, API et [LICENSE épinglé](https://github.com/m-bain/whisperX/blob/8d8e43bf3698dd1df4b011c0f1a8dd1d468ae365/LICENSE)
  concordants ; octets vérifiés contre le blob Git
  `21ec9f0a1ef9cdf0f0b4cadf510287102c244559`.
- HTTPS strict à 16:38:32 UTC : HTTP 200, `application/atom+xml`,
  35 920 octets ; SHA256
  `c14bff162d882444432de63cf098937eed72b51190f6cb8e45d3c1dadcbb22c6`.
- Vrai parseur du média sur les octets conservés : dix entrées datées,
  date la plus récente du flux `2026-06-26T11:40:10+00:00` ; **aucun candidat
  dans la fenêtre de trois jours**. Ajout prospectif : aucune ancienne
  version redatée, aucune brève publiée déduite de ce contrôle.

## Validation

Base `9de397640fe7de4dc43715c98965c9171c24472b`. Le Bureau n'est pas lisible
comme dépôt depuis le cron et le clone de secours présente des conflits ;
ils sont laissés intacts. Travail dans un worktree propre sur `origin/main`,
avec pull rebase réussi uniquement dans cet arbre. Rapport et manifeste du
1er décembre relus, sans intégration d'un autre chantier.

Contrat `tests/test_source_whisperx.py` : échec attendu avant l'ajout puis
réussite après. Il contrôle unicité, configuration, projection OPML exacte
et compteur généré. **522 tests Python réussis** dans une copie séparée, puis
vrai `engine/run.py --essai --sans-redaction` terminé : 2 735 pages, zéro
rédaction payante, zéro transfert, zéro post Bluesky. Les 76 fichiers de
preuves/publications contrôlés sont inchangés, le préfixe du journal intact.
Clé chargée seulement pour lire le solde, jamais affichée. Les échecs de flux
Reddit et Usine Digitale sont conservés sans correction hors périmètre.
L'attente de l'outil a expiré avant le validateur ; ses processus et ses
fichiers ont été relus sans dupliquer la suite. Résultat final conservé dans
`validation.json` à 17:20:41 UTC. Ces contrôles locaux ne valent pas preuve
de publication.
Preuves privées sous `crabe-chantiers/croissance/2026-12-01/` ; aucune donnée
de recette, journal ni manifeste historique à reprendre en production.

## Livraison vérifiée à 18:11 UTC

Commit de code `c1b20521b7c737c5d594106f17b21f2aad3bc55c`, après rebase sur
`2988e87c1a6919c5a41ad81f9c07096d20fb9b34` et 31 contrats sources rejoués.
Trois blobs relus identiques sur `main` distant. Le dispatch `46705092603`
a été annulé en attente ; son successeur `46709937116`, sur le descendant
`433fa1c8de447ac96a8a7c806dd86625097b8812`, conserve les trois fichiers.
Pas de relance en boucle ni d'annulation volontaire d'un run actif.

Le premier préflight ciblé a refusé un ancien catalogue encore en cours de
déploiement. Ce run `46701628835` s'est terminé annulé avec annotation
explicite de dépassement des 45 minutes ; sauvegarde sautée. Après sa fin,
inventaire paginé des runs actifs : seul le descendant au catalogue courant
observé. Aucun éditeur local détecté, sans prétendre à un verrou atomique.

Livraison ciblée OPML/compteur à 18:10:25 UTC : clé hôte épinglée avant le
secret, sauvegarde des deux cibles, comparaison exacte à l'ancien OPML,
fichiers temporaires puis renommage et relecture SFTP exacte. Les autres
octets/statistiques de Transparence sont conservés ; règles racine,
`veille/.htaccess` et CORS Skool inchangés.

La première lecture HTTPS a encore montré 48 sources ; cet échec est
conservé. **Sans réécrire**, deux nouvelles paires SFTP/HTTPS à 18:11:09–10 UTC
sont identiques aux candidats :
- `/veille/sources.opml` : 6 196 octets, 49 couples nom-URL exacts, SHA256
  `e51108093da37fc6054cc4ee224726246daa89dc1bfa8a973b48a74be3eebd82` ;
- `/transparence/` : 42 418 octets, compteur 49, SHA256
  `ca39b7a9dcc762712bc43ed258fe624a9911cc62ab5993b3de52bca792986cb4`.

Pièces privées : `livraison/preflight.json`, `livraison/sftp-result.json`,
`recontrole-20261201T181109Z/closure.json` et corps avant/après. La cause de
la première discordance HTTPS n'est pas établie. Les contrats cloud du
descendant sont réussis, mais pipeline et sauvegarde restent en cours ou en
attente à ce relevé : publication ciblée vérifiée, pas clôture cloud annoncée.
