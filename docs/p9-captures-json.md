# P9 — refus des captures JSON ambiguës du lecteur

## Périmètre du 15 décembre 2026

Une seule intégration : candidat n° 1 du relais du 15, après requalification sur **`938d8105782be115ffb40a11b8d6a40e9cdbfb21`**. Le banc et son contrôle d'identité sont déjà intégrés ; ils ne sont pas réappliqués. Les priorités SEO déjà livrées ne sont pas refaites. Telegram et les notes historiques podcast restent des lots distincts non intégrés ici.

Le CLI `outils/qualification_artifacts/after_run.py` utilise désormais **`portable.strict_json`** au lieu de `json.loads` pour les trois captures : run, artefact et ancre externe. Une clé dupliquée, même imbriquée, est refusée **avant création du dossier de restauration**. Le témoin nominal restaure toujours ses octets exacts. Le collecteur appliquait déjà ce contrôle : cette lacune du lecteur autonome ne démontre ni falsification GitHub ni contournement de l'acquisition authentifiée.

Deux cibles de code : une ligne du lecteur et **14 nouveaux tests** dans `tests/test_p9_acquisition_boundary.py`. Workflow manuel, sources embarquées, permissions, moteur média, `maj.yml`, wrapper local, données et sceaux inchangés. Aucun dispatch du banc P9, envoi, paiement, modification de cron ou notification Discord.

## Préparation et réemploi vérifiés

- Pull partagé `--ff-only` refusé pour fichiers non fusionnés ; six conflits et journal indexé préservés, HEAD `71d6f76`. Pull réussi seulement dans le worktree isolé sur la base ci-dessus.
- **111 références du manifeste parent et 453 références du lot P9 vérifiées** par taille et SHA256 avant intégration ; ce sont des références de preuves, pas des fonctionnalités.
- Préimages requalifiées : lecteur identique, nouveau contrat absent. Patch préparé **`5b0dc12682b1999ac7de4407c9d052deaddecdaa2f31cbb216c5c588bd4ee81d`**, 9 741 octets, réemployé sans adaptation ; deux postimages exactes.
- Chasse GitHub actualisée le 15 ; licences et `action.yml` retéléchargés aux révisions exactes, **quatre OID Git vérifiés**. Aucun amont exécuté ou copié dans le produit, aucun paquet ajouté. Réemploi du parseur strict propre au projet.

| Dépôt | Licence | Révision épinglée | Dernier push observé |
|---|---|---|---|
| [actions/upload-artifact](https://github.com/actions/upload-artifact) | MIT | `cf430e030ddbb5b0abf93d22962f4752f3646cd9` | 07/10/2026 10:18:23 UTC |
| [actions/download-artifact](https://github.com/actions/download-artifact) | MIT | `9000827ccba6bdab643e8b6fd33ac0654aef8333` | 07/10/2026 10:19:59 UTC |

## Recettes réellement exécutées

1. Contrat nouveau sur la base courante : **14 tests, quatre échecs attendus**, aucun skip. Les quatre captures à clés dupliquées étaient admises par le CLI, avec restauration effective. Les contrôles existants d'expiration/corruption et le témoin nominal restent positifs.
2. Après correction : **81 tests P9 réussis en 34,207 s**, commande ordinaire sans `-B` ni variables privées.
3. **`python3 -m unittest discover -s tests` : 723 tests en 338,143 s, OK**, sans échec, erreur ni skip. Ce total inclut les contrats nouveaux et les livraisons voisines ; les replays ne sont pas additionnés comme de nouveaux tests.
4. Deux builds isolés `construction.construire()`, horloge commune **15/12/2026 10:23:24.674708 UTC**, réseau refusé : **6 254 fichiers identiques, 293 873 679 octets ; 869 fichiers données/contenus préservés**. Aucun fichier du banc dans la sortie publique ; aucun `data/` de recette importé. Le premier build part d'une archive de la base, le second du worktree d'intégration ; leurs inventaires complets sont conservés.

Preuves privées : `crabe-chantiers/site/2026-12-15-p9-json/` — préflight, empreintes, sources GitHub, rouge/vert, suite générale, comparaison des builds. L'adaptation initiale d'un helper via la réponse enveloppée de l'outil de lecture a échoué avant création du script ; le helper réemployé a ensuite réellement exécuté les deux builds ci-dessus. Aucun manifeste historique réécrit ni ancienne copie supprimée.

## Publication et limites

**Au commit initial : correctif complet et recettes locales acquis ; push, contrats cloud et HTTPS après déploiement restent à vérifier.** Le seul dispatch autorisé ici est celui du workflow média ordinaire `maj.yml`. Le run précédent `49515381787` était encore en pipeline lors du contrôle de 10:23 UTC : contrats réussis, consignation en attente ; ce n'est pas un succès de déploiement.

Le correctif n'ajoute pas de contenu public et les sorties avant/après sont identiques. Une recette HTTPS contrôle les régressions visibles, pas l'exécution de ce lecteur privé. Même avec tests cloud verts, **transfert réel du banc, acquisition indépendante après run, rétention, concurrence et reprise du rebase restent non qualifiés ; activation production fermée**. Un petit refus JSON ne clôt pas les interruptions de transfert du média.

### Résultat de production observé le 15 décembre à 12:25 UTC

- **Correctif publié `2df98e126887d3d435418ca280cab128faee0dac`** ; les quatre blobs distants ont été relus exactement après push et à la fin des deux runs. Les deux cibles de code correspondent aux postimages préparées.
- **Dispatch `49518324250`** : **723 tests Linux réussis en 350,015 s** ; pipeline annulé à **11:39:47 UTC**, consignation ignorée. L'annotation officielle établit `The job has exceeded the maximum execution time of 45m0s`. **2 032 lignes de transfert dans le seul pipeline**, sans bilan de déploiement complet.
- **Successeur déjà présent `49526495896`**, même SHA, non déclenché par cette mission : **723 tests réussis en 352,797 s** ; pipeline annulé à **12:25:05 UTC**, consignation ignorée, même annotation explicite de durée. **2 260 lignes de transfert dans le pipeline**, sans sauvegarde. Aucun second dispatch par cette mission, aucun relèvement du plafond.
- Le run antérieur `49515381787`, encore en cours au relevé initial, est désormais **annulé à 10:54 UTC pour dépassement des 45 minutes**, consignation ignorée. Ses 709 tests portent sur la base antérieure, pas sur le nouveau correctif.
- **HTTPS après les deux arrêts : 12 réponses 200**, XML parsés ; robots et OPML exactement identiques au build, mais **page podcast différente**. Marqueur aux deux bornes identique, encore daté **14/12/2026 14:05:13 UTC**, antérieur aux runs. Même constat lors des sondes de 10:26 et 11:40 UTC. Aucun SHA déployé, cohérence exhaustive ou sauvegarde déduit de ces 200 ; l'écart podcast n'est pas masqué.
- Logs, annotations et corps HTTPS sont conservés dans `ci-dispatch/`, `ci-successor/`, `ci-previous/` et `https-final/`. Le premier résumé privé du run antérieur comptait aussi les transferts de fixtures de tests : un addendum recalcule ce seul indicateur dans les bornes du pipeline, sans écraser sa première capture ; les nombres ci-dessus excluent les fixtures.

**Code intégré et contrats vérifiés ; clôture opérationnelle bloquée par les transferts interrompus et l'absence de consignation cloud.** Priorité suivante : durée et conservation de l'état, dans un chantier séparé, puis acquisition indépendante/rétention. Aucun ancien sceau corrigé, rebase réparé, sauvegarde P9 activée ou relance aveugle. Le complément documentaire ne redéclenche pas de déploiement.
