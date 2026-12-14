# P9 — banc de qualification intégré, activation séparée

## Périmètre du chantier quotidien

Mission commencée le 13 décembre 2026, reprise et vérifiée le **14 décembre** ; aucune sonde antidatée. Une seule intégration : **relais n° 1 du rapport du 11 décembre**, le lot unifié de qualification des artefacts. Les images, dates HTML/JSON-LD, fermetures d’autoindex, archives et optimisations déjà livrées ne sont pas réintégrées.

Le clone d’exploitation refuse encore `git pull --ff-only` pour fichiers non fusionnés. Son HEAD `71d6f76b475ad1dbc032ad9cbe2cae5a6254ff1c`, ses conflits et ses données sont préservés. Intégration dans un **worktree propre distinct**, après pull réussi sur `1d5f9a6cc4876602f11995e8af7aa5e4aaad97a7`. Aucun reset, abandon de rebase, fusion de données ou réécriture de sceau.

## Livré

- `.github/workflows/qualification-artifacts.yml` : **déclenchement manuel uniquement**, sans cron, push, checkout ou appel du pipeline média ; pas de permission d’écriture du dépôt. Reconnaissance explicite et SHA exact requis pour un futur essai.
- `outils/qualification_artifacts/` : producteur et consommateur de micro-site synthétique, acquisition après-run, lecture hors réseau, contrôles d’identité/empreinte, refus des redirections API avant transmission d’Authorization à une autre origine.
- Trois modules `tests/test_p9_*.py`, **57 contrats** découvrables par la suite ordinaire.
- **25 additions exactes** au patch unifié `008c584fc6ce59e147b82e82380daae707c10cd020886feae29bd814915ee218`. Les fichiers `candidate/` restent dans le banc : ils ne remplacent ni `engine/run.py` ni les outils opérationnels.

Les 25 chemins étaient absents à la nouvelle base ; aucune intégration partielle concurrente n’a été écrasée. `maj.yml`, le vrai moteur, le wrapper local, les données, contenus et preuves ne changent pas. Deux espaces finaux présents dans un contrat amont déclenchent un avertissement Git ; ils sont conservés pour garder les octets upstream vérifiables.

## Réemploi open source

Métadonnées GitHub relues le **14 décembre à 05:02 UTC** ; HEAD et licences concordent avec les pièces épinglées du lot. Aucun nouveau paquet installé, aucun TypeScript upstream exécuté localement.

| Dépôt | Licence | Révision | Dernier push observé |
|---|---|---|---|
| [actions/upload-artifact](https://github.com/actions/upload-artifact) | MIT | `cf430e030ddbb5b0abf93d22962f4752f3646cd9` | 07/10/2026 10:18:23 UTC |
| [actions/download-artifact](https://github.com/actions/download-artifact) | MIT | `9000827ccba6bdab643e8b6fd33ac0654aef8333` | 07/10/2026 10:19:59 UTC |

Licences et contrats `action.yml` conservés sous `contracts/`. Sources Python du projet réemployées ; ni nouveau moteur FTP ni dépendance à un ancien workspace privé.

## Vérification réellement exécutée

1. **71 pièces** du dernier manifeste parent relues et vérifiées avant intégration.
2. Replay privé confiné : **57 tests réussis**, rouge de redirection reproduit avec credential fictif, codes de refus **20 / 21 / 30** et admission technique **0**. Équivalence exacte du patch unifié avec la version historique amendée. Réseau externe refusé ; serveurs loopback synthétiques seulement.
3. Dans le nouveau worktree, `python3 -B -m unittest discover -s tests` : **689 tests, 317,600 s, OK**. Aucun skip/échec annoncé par la suite. Cette exécution locale n’est pas une exécution réelle des actions GitHub.
4. Deux builds complets isolés via `construction.construire()`, avant/après, horloge commune **14/12/2026 08:02:16.833098 UTC** : **6 239 fichiers strictement identiques**, **292 552 061 octets** ; **864 fichiers de données/contenus inchangés**. Réseau interdit pendant les builds, aucun FTP/social. Aucun fichier du banc dans la sortie publique.
5. Validateur workflow : scripts Bash, contrats/pins et sources embarquées conformes. Ce contrôle statique ne prouve pas l’acceptation ou l’exécution du service GitHub.

Preuves privées : lot `site/2026-12-13-p9-integration/` et replay `replay-integration-20261214-01/` du lot unifié. Les anciennes preuves ne sont pas réécrites.

## Requalification après avance voisine

Le premier push est **refusé non-fast-forward**, sans écriture distante. Trois commits entrants ajoutent la veille Microsoft Agent Framework, des métriques et le diagnostic de port du kit. Le seul commit de ce chantier est rebasé sur **`27697a9e324333055b1a6fd0459bdad56bde6b81`**, sans conflit ni reprise des données de test.

Suite complète rejouée : **694 tests, 305,964 s, OK**. Deux nouveaux builds avant/après à horloge **14/12 08:11:24.361414 UTC** : **6 239 fichiers identiques**, **292 552 231 octets**, mêmes **864 sources préservées**. Les premiers logs et inventaires restent conservés ; la légère variation du volume entre les deux bases n’est pas attribuée au banc P9.

## Refus serveur conservé et correction de contexte

Le push **`67cecc9`** a bien publié les 27 fichiers relus, mais GitHub a rejeté le workflow avant création des jobs : **`49242109190`, événement `push`, conclusion `failure`**. Ce contrôle d’enregistrement n’est **pas** un dispatch de qualification. Annotation exacte : `Unrecognized named-value: 'runner'` aux quatre valeurs `jobs.<job_id>.env`. Les tests Bash/JSON locaux n’exerçaient pas cette règle du service.

La [documentation officielle des contextes](https://docs.github.com/en/actions/reference/workflows-and-actions/contexts#context-availability) autorise `github` mais pas `runner` à cet emplacement. Correction bornée : quatre chemins passent de `runner.temp` à **`github.workspace`**, toujours propres au job, sans checkout ni donnée réelle. Sources embarquées, permissions, actions et paramètres restent inchangés ; empreinte et validateur adaptés, sans réécrire le patch historique.

Nouveau contrat reproduit rouge les deux jobs, puis vert : **58 tests P9**. Suite complète après correction : **695 tests, 323,705 s, OK**. Build réel corrigé exact au même build de base : **6 239 fichiers, 864 sources préservées**. Les premiers échecs et les recettes précédentes sont conservés. Le code final diffère donc explicitement du lot préparatoire sur le workflow, son empreinte, le validateur et la notice, avec un test supplémentaire.

## Refus Linux conservé et portabilité du banc

Le workflow est désormais enregistré sous son vrai nom **« P9 synthetic portable artifact qualification ONLY »** (API relue après `55f1b18`). Il n’a pas été dispatché. En revanche, le contrôle média **`49243695151`** échoue avant pipeline : **695 tests, deux échecs et une erreur**, transfert et sauvegarde ignorés. Deux causes reproduites localement : chemin de CA macOS forcé sur Linux ; garde des sources appliqué aux `.pyc` générés par la découverte ordinaire. Les premiers succès locaux avec `-B` ne couvraient pas ce second cas.

Correction ciblée : racines système sur Linux, surcharge CA explicite respectée et refusée si invalide, repli macOS seulement sur macOS ; aucun désarmement TLS. Le garde de remise **ne change pas** : le test lui présente les sources livrées sans caches d’import, et un test complémentaire vérifie encore le refus d’un `.pyc` contenant un chemin privé. L’environnement de `gh` n’invente plus de surcharge CA.

Après les rouges conservés : **`python3 -m unittest discover -s tests` sans `-B`, 699 tests, 320,004 s, OK**. Build réel à horloge commune toujours exact aux **6 239 fichiers**, **864 sources préservées**. La validation Linux finale doit être relue dans un nouveau run média ; elle ne qualifie pas les actions de transfert du banc.

## Publication et limites

**Au commit initial : intégration testée ; push, enregistrement distant, pipeline média et recette HTTPS encore à confirmer.** Seul `maj.yml` sera dispatché dans cette mission, comme contrôle ordinaire demandé. Le nouveau workflow de qualification **ne sera pas dispatché**.

Même après publication du code : **activation de production fermée, transfert réel de qualification et rétention non qualifiés**. La suite ordinaire cloud peut exercer les tests synthétiques sur Linux, mais pas les actions upload/download du banc. Restent distincts : essai manuel autorisé, acquisition indépendante après sa terminaison, ancre conservée hors service, observation de l’expiration, volume réel, coordination des écrivains et reprise du rebase. Un site HTTP 200 ne valide aucun de ces points. Aucun gain de trafic, sauvegarde durable ou résolution globale de P9 annoncé.
