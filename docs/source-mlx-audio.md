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

## Publication ciblée confirmée à 19:01 UTC

Commit d'ajout **`4b3059ff8018a4228afdc262f4dea4c73fb9d0fc`**, trois blobs
relus sur `main` distant. Rebase sur **`29b3bbe`** : livraison voisine du kit
(mDNS, sans changement du média) préservée ; contrat MLX Audio rejoué vert.
Garde sur le vrai build : **115 426 références contrôlées, zéro erreur**.

Dispatch unique **`50105655861`** annulé en attente, sans job. Le successeur
**`50119200618`**, au même SHA, a passé les contrats, puis son pipeline a été
annulé et la sauvegarde sautée. Au dernier relevé, **`50132862632`**, toujours
au même SHA, a passé les contrats et exécute le pipeline ; sa sauvegarde reste
**non clôturée**. Aucun redispatch ni changement de timeout par cette mission.

Après arrêt des producteurs de l'ancien catalogue : lecture paginée des cinq
statuts actifs et contrôle de leurs catalogues. Premier listing incomplet refusé,
puis erreur réseau conservée ; nouveaux relevés complets avant toute écriture.
Aucun producteur local détecté. Ce préflight n'est pas un verrou transactionnel.

Clé hôte épinglée avant secret, préimages SFTP/HTTPS exactes sauvegardées ;
publication `.part` puis renommage de **deux cibles seulement** :

- `/veille/sources.opml` : **61 couples nom-URL exacts**, SHA256
  `465fdf0a6a71280e812cad10054003efe4316f7a786983dbb314583bda08b9e9` ;
- `/transparence/` : **seul compteur passé de 60 à 61**, SHA256
  `25ad5403d766bd0efc2ce0534d29cdc8bf94fcae1059a3f019efa51e93c3ed69`.

Relectures SFTP exactes puis **deux passes HTTPS canoniques exactes**, HTTP 200,
terminées à **2026-12-17T19:01:18Z**. Témoins `.htaccess` racine, veille et CORS
Skool inchangés. Preuves : `livraison/preflight.json`, `sftp-result.json`,
`https-result.json`, corps sauvegardés et `cloud-final/`.

L'ajout et ses projections publiques sont livrés ; cela ne clôt ni l'échec
chronométrique local hérité ni la sauvegarde cloud. Aucun gain d'audience mesuré.
