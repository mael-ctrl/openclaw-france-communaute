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
