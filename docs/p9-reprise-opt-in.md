# P9 — reprise FTP explicite, sans activation opérationnelle

## Périmètre du 16 décembre 2026

Une seule intégration : candidat n° 1 du rapport de préparation du 16 décembre, sur la base `9c2615f217c36c52f7434d25db1875f02d43bee6`. Les images, dates HTML, citations, fermeture des listings et garde des liens déjà livrées ne sont pas réintégrées. Les autres candidats du jour restent distincts.

Cinq cibles de code/tests : `engine/deploiement.py`, nouveau `engine/deploiement_reprise.py`, `tests/test_p9_transfer_resume.py`, `tests/p9_loop_tree.py`, `tests/p9_transfer_worker.py`. Patch préparé SHA256 `e894df74a84d2e7a99511a89c84a286d3edb497c309f5d4034c1df9cbf989f02`, cinq postimages exactes vérifiées. Aucun changement de `engine/run.py`, configuration, workflow, timeout, cadence, wrapper ou données.

Le corps du déployeur historique est conservé exactement. `deployer()` sans options reste le chemin de production. Le mode reprenable exige explicitement `checkpoint`, `max_files` entier strictement positif et `limite_lecture_distante` entière strictement positive ; `max_bytes` est optionnel. Aucun branchement par CLI ou variable d'environnement.

## Comportements éprouvés

- Un fichier n'est évité qu'après correspondance de son empreinte locale avec le checkpoint **et lecture distante intégrale RETR**, EOF et réponse finale positifs, longueur et SHA256 exacts.
- Avant le premier STOR : cache historique invalidé durablement. Avant chaque STOR : confirmation correspondante retirée du checkpoint, écrit/renommé puis fsync du fichier et du parent. Une écriture interrompue ne conserve pas sa confirmation précédente dans le checkpoint courant.
- Confirmation individuelle seulement après STOR acquitté, empreinte des octets transmis et stabilité locale vérifiées.
- Quota fichiers/octets atteint : exception `MigrationIncomplete`, jamais un succès complet. Quota de lecture distant global avec marge EOF ; ce n'est pas une borne temporelle.
- Une ancienne copie du checkpoint, réintroduite après écrasement partiel du distant, est refusée : pas de STOR automatique, pas de confirmation ressuscitée. La reprise testée utilise séparément la copie effectivement invalidée conservée par la recette ; le programme ne retrouve pas une copie fraîche perdue.
- L'erreur primaire survit à une fermeture secondaire défaillante. Les paramètres invalides sont refusés avant connexion/secret.

## Vérification d'intégration

**746 tests Python réussis**, `python3 -m unittest discover -s tests`, sans `-B`, en **325,019 s**. Les 19 nouveaux tests sont compris dans ce total. Rouge d'absence du raccord reproduit avant application de celui-ci ; 19 contrats verts ensuite. Replay autonome confiné rejoué : **41 tests uniques**, dont 22 contrats historiques inchangés, également compris dans les 746 ; mutant sans vérification distante refusé, double application refusée, postimages exactes et sources préservées.

Vrais clients ftplib/sockets/fichiers/fsync et processus sur serveur FTP synthétique loopback : processus tué **−9** pendant STOR, reprise dans un autre interpréteur **0** ; fichier confirmé relu par RETR mais non réémis. Ancienne copie du checkpoint après écrasement partiel : refus **1**, puis reprise **0** avec la copie invalidée. Une mutation distante après contrôle démontre explicitement l'absence de sérialisation.

Deux builds froids `construction.construire()` dans des copies scratch isolées, horloge commune **2026-12-16T09:56:28.350759+00:00**, accès réseau refusé : **6 255 fichiers identiques**, **871 fichiers données/contenus préservés**. Le corps historique du déployeur et les cinq postimages ont été comparés. Aucun `_site`, cache ou fichier `data/` de recette repris dans Git.

Essai réel séparé `engine/run.py --essai --sans-redaction` : **code 0**, **391 s**, 14 éléments nouveaux collectés, zéro rédaction, transfert et annonce Bluesky. **Huit lectures de flux en échec** (timeouts ou HTTP 502/504/404/403/429), conservées dans le log : collecte partielle, pas validation de disponibilité des sources. Clé DeepSeek volontairement non chargée : solde non contrôlé, rédaction sautée ; aucun accès FTP/social. Manifestes identiques et préfixe du journal intact ; les écritures locales normales de l'essai restent uniquement dans sa copie.

Pull partagé `--ff-only` refusé pour conflits : **aucun reset, abort, stash, rebase ni fusion de données**. Pull réussi seulement dans le worktree isolé. Les 70 pièces du manifeste de relais ont été revérifiées avant admission. Les conflits et preuves historiques restent hors périmètre.

## Réemploi et licences

Réemploi des composants du candidat et de ses recettes scellées, pas réécriture du moteur de récupération. Référence documentaire : [python/cpython](https://github.com/python/cpython/tree/f5806e035b4243517b8573e0212291b1f58f4996), licence PSF v2 et historique (classification API `NOASSERTION`, pas absence de licence). `Lib/ftplib.py` documente RETR/STOR et leur réponse finale ; aucun code de ce HEAD copié ou exécuté. La stdlib des interpréteurs réellement exécutés est distincte de ce HEAD. Métadonnées recontrôlées le 16 : dernier push observé **2026-12-16T09:24:35Z**. Aucun paquet ajouté au média.

## Activation fermée et limites

**Cette intégration n'active pas la reprise en production et ne résout pas les timeouts actuels.** Le premier transfert froid peut encore dépasser 45 minutes ; RETR ajoute du coût. Le gain testé porte sur des réémissions évitées, pas sur une durée globale réduite. Le mode historique par défaut garde ses limites.

Restent à qualifier séparément : exclusivité des écrivains, stabilité des entrées, volume réel/quotas, OVH et transport WAN, durabilité du checkpoint entre runners, acquisition indépendante et rétention. Ni sauvegarde distante, ni cohérence transactionnelle du site, ni finaliseur garanti après destruction d'un runner. Les tests Linux de la CI, lorsqu'ils réussissent, ne qualifieront que la recette synthétique sur cet OS, pas OVH/TLS ou la durabilité.

## Preuves et publication

Dossier privé : `crabe-chantiers/fiabilite-deploiement/2026-12-16-integration-reprise/` ; pièces : `manifest-preflight.json`, `red-unwired.log`, `green-targeted.log`, `suite-complete.log`, `builds-result.json`, `build-*-hashes.json`, `essai-result.json` et `essai-sans-cle.log`. Replay indépendant : `2026-12-16-vague-0934-transfert/replay-integration-01/result.json`.

**Au commit initial : code intégré et testé localement ; push, contrats Linux, issue cloud et contrôle HTTPS encore à vérifier.** Cet état intermédiaire est conservé ; le contrôle suivant établit son issue.

### Contrôle de production du 16 décembre, 11:37 UTC

Code poussé **`db86867ee310cabe4be00fc09ed3193d113092eb`**, sept blobs GitHub décodés et comparés exactement, présence sur `main` vérifiée. Un seul dispatch déclenché par cette mission : **[`49771107695`](https://github.com/mael-ctrl/openclaw-france-communaute/actions/runs/49771107695)**. Il a attendu le run précédent déjà actif ; aucun run annulé par la mission, aucun changement de concurrence.

**746 tests réussis sous Linux en 351,762 s**, fin des contrats **10:57:22 UTC**. Le banc synthétique de reprise est donc aussi exercé sur le runner Linux ; cela ne qualifie ni OVH/TLS ni la durabilité du checkpoint. Job commencé **10:51:21 UTC**, terminé **11:36:37 UTC**, globalement **annulé**, pipeline **annulé**, consignation **ignorée**. Annotation GitHub explicite : « The job has exceeded the maximum execution time of 45m0s ». Les logs du seul groupe pipeline contiennent **1 802 lignes de transfert**, hors fixtures ; aucun succès de déploiement complet ni sauvegarde de ce run. L'avertissement de migration automatique des actions Node 20 vers Node 24 reste consigné sans lui attribuer le timeout.

**HTTPS après interruption, 11:37 UTC : douze réponses 200**, robots, OPML et page podcast exactement identiques au build isolé ; **60 flux OPML, 45 GUID podcast uniques**, ordre des GUID identique au build. Version stable aux deux bornes, toujours **16/12 à 02:17:56 UTC** (2 439 brèves / 632 articles selon le marqueur public) : ce marqueur ne démontre ni l'atomicité du catalogue ni son identité à un commit. Capture antérieure de 10:12 conservée séparément.

**Clôture opérationnelle bloquée.** Le successeur déjà présent **`49782339426`**, même SHA, est en cours au contrôle ; pas de redispatch de secours, ni de succès futur déduit. La reprise reste explicitement **non activée**. Les corps HTTPS vérifient seulement les cibles sondées et ne testent pas ce chemin dormant. Le clone partagé reste à réconcilier sans perte, et durée de transfert, exclusivité d'écriture, conservation/rétention du checkpoint restent des dépendances distinctes.

Pièces complémentaires : `code-verified.json`, `watch-14-summary.json`, `cloud-log.log`, `cloud-annotations.log`, `cloud-result.json`, `runs-final.log`, `https-before/result.json`, `https-after/result.json`. Aucun autre chantier intégré, aucun cron modifié, aucun message externe ou Discord envoyé.
