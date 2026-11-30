# Veille MLX LM — croissance du 29 novembre, reprise le 30

## Une amélioration

Ajout du flux primaire `https://github.com/ml-explore/mlx-lm/releases.atom`,
libellé « MLX LM (releases, préversions incluses) », anglais, priorité 3.
Les 46 sources existantes restent identiques et dans le même ordre ; le
catalogue, son export OPML et son compteur passent à 47 sources.

Effet attendu : enrichir la veille sur les modèles locaux sur Apple Silicon,
en complément d'Ollama et llama.cpp. Aucun gain d'audience mesuré, aucune
actualité publiée déduite de cet ajout. Réemploi du collecteur existant,
sans copie ni exécution du logiciel amont et sans dépendance supplémentaire.
Budget DeepSeek de 30 €/mois, quotas et fenêtre de fraîcheur de trois jours
inchangés. La priorité départage seulement les dates égales ; elle ne réserve
pas de place à cette source. Les préversions ne sont pas filtrées.

## Qualification réellement effectuée le 30 novembre 2026

- Dépôt : [ml-explore/mlx-lm](https://github.com/ml-explore/mlx-lm).
- Révision : `6fe0ce48c90cec11f2c305830ceba461051c33b2` ; dernier push
  observé par API : `2026-11-24T16:41:49Z`.
- Licence MIT, API et lecture du
  [LICENSE épinglé](https://github.com/ml-explore/mlx-lm/blob/6fe0ce48c90cec11f2c305830ceba461051c33b2/LICENSE),
  octets contrôlés contre le blob `98ff47b9ef9d4ac9f1a4bde3db13dd27456c5ea1`.
  Référencer le flux ne constitue pas une adoption de son code.
- HTTPS strict à 10:19:50 UTC : HTTP 200, 148 759 octets ; SHA256
  `a6da51672cb1d4a14674feb660c8a610b7ee9aab08543f48a5cd01fd0ee45b48`.
- Vrai parseur du média sur les octets conservés : dix entrées datées,
  dernière date affichée par le flux le 16 octobre ; **zéro candidat dans
  la fenêtre de trois jours**. Ajout prospectif : aucune redatation,
  aucun élargissement de fenêtre pour créer artificiellement une nouveauté.

## Recette isolée

Base `b0d662ce0c60874d07a216ef2d417b57193b8fd8`. Le Bureau n'est pas lisible
comme dépôt dans le cron ; le clone de secours est en rebase avec conflits,
laissé intact. Worktree propre sur `origin/main`, pull rebase réussi uniquement
dans cet arbre. Rapport et manifeste du 29 relus ; aucun lot préparatoire
Git/cache/déploiement intégré. Haystack, envisagé d'abord, était déjà présent :
il n'a pas été ajouté une seconde fois.

Contrat `tests/test_source_mlx_lm.py` rouge avant ajout, vert après : unicité,
configuration exacte, projection OPML et compteur. **509 tests Python réussis**
dans une copie séparée. Vrai `engine/run.py --essai --sans-redaction` réussi :
2 706 pages, zéro rédaction payante, zéro transfert et zéro post Bluesky.
Clé chargée seulement pour le contrôle du solde, jamais affichée. Les échecs de
flux tiers restent conservés dans le journal privé de recette, pas corrigés
ni masqués par cette mission.

Les 67 fichiers de preuves/publications contrôlés sont inchangés et le préfixe
du journal est intact. Aucune donnée de recette reprise dans Git. Pièces
privées : `crabe-chantiers/croissance/2026-11-29-haystack/` (le nom initial du
chantier est conservé), `qualification-mlx-lm/`, `validation.json`, logs
rouge/vert, suite et pipeline. Les contrôles locaux ne prouvent pas encore
la publication ; sa vérification sera consignée séparément.
