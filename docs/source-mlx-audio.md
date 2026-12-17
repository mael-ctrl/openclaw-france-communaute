# Veille MLX Audio — 17 décembre 2026

## Une amélioration

Ajout du flux officiel `https://github.com/Neywa-Labs/mlx-audio/releases.atom`,
libellé « MLX Audio (releases, préversions incluses) », anglais, priorité 3.
Le catalogue passe de **60 à 61 sources**, sans changer les anciennes entrées
ni leur ordre. Collecteur, export OPML et compteur de Transparence réemployés ;
aucun nouveau moteur ni changement du plafond DeepSeek de **30 €/mois**.

Effet attendu : couvrir directement les évolutions de l'audio local sur Apple
Silicon (synthèse et reconnaissance vocales notamment), distinctes du flux
MLX LM déjà présent. Ni audience supplémentaire, ni qualité des modèles,
ni publication d'une brève ne sont démontrées par l'ajout d'un flux.

## Qualification primaire

- Dépôt canonique [Neywa-Labs/mlx-audio](https://github.com/Neywa-Labs/mlx-audio)
  identifié par l'API depuis l'ancienne adresse `Blaizzy/mlx-audio`.
  Licence **MIT**, dernier push observé **2026-12-17T06:05:38Z**.
  Révision épinglée **`1e3eb780dc1f35913170c174988257a244d13246`**.
- README et LICENSE conservés avec contrôle des OID Git ; référence au flux
  seulement, aucun code amont copié, installé ou exécuté. Les fonctions annoncées
  sont celles du projet, pas un audit de ses performances ou de sa sécurité.
- Qwen-Agent et faster-whisper examinés aussi : activité observée respectivement
  au 4 mars et au 25 novembre 2026 ; non retenus pour cet ajout unique.
- Capture HTTPS stricte à **2026-12-17T14:30:56Z** : HTTP 200,
  **192 073 octets**, SHA256
  `91f1c3fb905473ab20d77b58b69a3adafa807d1136ca3b283d39781591305b8b`.
- Parseur de production exercé sur le XML conservé : **10 entrées datées**,
  aucune future ; **2 candidates** dans la fenêtre existante de **3 jours**
  (`v0.6.12`, `v0.6.11`). Dates Atom et API conservées séparément.
- Replay du collecteur : 2 candidates puis 0 au second passage. Aucun filtre de
  stabilité ajouté ; priorité 3 départage seulement les dates égales.

## Recette et limites

Base **`5c5d5b8f57cb0457472ada9f4136ac46679f538b`**. Bureau inaccessible comme
Git depuis le cron ; clone partagé conflictuel laissé intact. Worktree indépendant
sur la pointe distante, `pull --rebase origin main` réussi ici uniquement.
Rapport de la vague du 17 relu ; aucun de ses patches ni données repris.

- Contrat `tests/test_source_mlx_audio.py` : **rouge puis vert**, présence unique,
  projection OPML exacte et compteur cohérent ; retrait de la seule nouvelle
  entrée redonne exactement le catalogue parent.
- Deux suites complètes : **754 tests exécutés, 753 réussis et 1 échec** à chaque
  passage. Échec de durée minimale dans le test loopback historique
  `test_real_silent_exhaustion_is_nonzero` : un appel curl retourne bien 28 mais
  en environ 2,14 s, hors de la plage attendue 4–8 s. Le même échec est reproduit
  dans une projection Git **sans notre ajout**, avec les six tests de ce module.
  Aucune assertion relâchée ni code du kit modifié pour obtenir un faux vert.
  La cause précise du délai n'est pas établie ; ce n'est pas une suite verte.
- `engine/run.py --essai --sans-redaction` réellement exécuté en copie isolée :
  succès, **3 111 pages**, 14 candidats globaux et 2 détectés pour MLX Audio ;
  zéro rédaction payante, transfert ou publication Bluesky. Les erreurs tierces
  Reddit 404/429 et Usine Digitale 403 restent consignées.
- Les **1 398 fichiers déjà suivis** du worktree sont préservés pendant l'essai.
  Dans la copie, seuls état de collecte, statistiques et journal ont changé ;
  préfixe du journal et manifestes intacts. Aucune donnée de recette reprise.

Preuves privées : `crabe-chantiers/croissance/2026-12-17/` (`evidence/`,
`rouge.log`, `vert.log`, `suite.log`, `suite-reprise.log`, `timeout-replay/`,
`baseline-timeout.log`, `baseline-timeout-artifacts/`, `essai.log`,
`essai-result.json`). La recette locale ne prouve pas une publication : Git,
cloud et corps HTTPS sont à vérifier séparément après admission.
