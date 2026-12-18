# Veille Sentence Transformers — 18 décembre 2026

## Une amélioration

Ajout du flux officiel `https://github.com/huggingface/sentence-transformers/releases.atom`, libellé « Sentence Transformers (releases, préversions incluses) », anglais, priorité 3. Le catalogue passe de **61 à 62 sources**, sans changer les anciennes entrées ni leur ordre. Collecteur, export OPML et compteur de Transparence réemployés ; aucun moteur ni plafond budgétaire modifié (30 €/mois).

Effet attendu : couvrir directement les évolutions des embeddings, de la recherche sémantique et du reclassement de résultats, utiles aux applications RAG. Cela ne démontre ni nouvelle audience ni performance des modèles.

## Qualification primaire

- Dépôt [huggingface/sentence-transformers](https://github.com/huggingface/sentence-transformers), licence **Apache-2.0**, dernier push observé **2026-12-18T13:02:00Z** ; révision **`5402789099103515bee066ce591dabcd44ed1f14`**.
- README et LICENSE conservés avec contrôle des OID Git. Référence au flux seulement : aucun code upstream copié, installé ou exécuté. Fonctions décrites par le README, pas performances auditées.
- Capture HTTPS stricte à **2026-12-18T14:10:04Z**, HTTP 200 : **864 998 octets**, SHA256 `227786451b48352c7d862b77371f1ad1bf57183b1d2f242c82e8f7ef61b441d4`.
- Parseur de production exercé sur la capture : **10 entrées datées**, aucune future. Dernière entrée v6.3.0 datée du 11 novembre. **Zéro candidate dans la fenêtre existante de 3 jours**, puis zéro au second passage. Ajout prospectif : aucune redatation ni modification de fenêtre pour fabriquer une actualité.
- Dates Atom et API de release conservées séparément : `updated` n'est pas nécessairement la première publication. Préversions explicitement admises, aucun filtre de stabilité ajouté. Priorité 3 ne départage que les dates égales.

## Recette réelle

Base **`473a78d3cc280650d68f18a8b45b95de2df15f0b`**. Bureau inaccessible comme Git depuis le cron ; pull du clone partagé refusé pour conflits, laissés intacts. Worktree indépendant sur la pointe distante, `pull --rebase origin main` réussi ici uniquement. Rapport et manifeste de la vague du 18 relus, **38 pièces vérifiées**, aucun patch de cette vague importé.

- Contrat `tests/test_source_sentence_transformers.py` : **rouge puis vert**, source unique, projection OPML exacte et compteur cohérent ; retrait de la seule nouvelle entrée restitue le catalogue parent.
- **762 tests réussis** dans une copie isolée (341,471 s). L'ancien échec chronométrique n'est pas reproduit par cette exécution ; cela n'en établit pas la cause et ne répare pas rétroactivement les recettes précédentes.
- `engine/run.py --essai --sans-redaction` : succès, **3 116 pages**, 14 candidats globaux, zéro pour la nouvelle source ; zéro rédaction payante, FTP ou Bluesky. Erreurs tierces HN 502, Reddit 404/429 et Usine Digitale 403 conservées.
- **1 409 fichiers déjà suivis** du worktree préservés pendant l'essai ; seuls état, statistiques et journal de la copie ont changé. Préfixe du journal et manifestes intacts ; aucune donnée de recette reprise.
- Premier scan de liens incomplet : la commande privée avait laissé le plafond CLI de 100 000 références. Rapport conservé (`liens.json`), sans assimiler ses cibles dérivées absentes à des liens cassés. Nouveau scan avec les **cinq budgets exacts du pipeline**, sans changement de production : **115 608 références contrôlées, zéro erreur**, rapport complet (`liens-pipeline.json`).

Preuves privées : `crabe-chantiers/croissance/2026-12-18/` (captures `evidence/`, rouge/vert/suite, essai et rapports de liens). Git, transfert ciblé et HTTPS sont vérifiés séparément ci-dessous ; les recettes locales seules ne prouvent pas la publication.

## Publication ciblée confirmée à 14:20 UTC

Commit d'ajout **`39f00c4e25ddee3d1aca43374547168918297f72`**, trois blobs relus sur `main` distant. Rebase sur **`7ad674c`** : livraison voisine du kit UFW préservée, aucun changement des moteurs/données/assets/contenus/workflow du média ; contrat Sentence Transformers rejoué vert. Les 762 tests de la suite globale précèdent ce rebase, ils ne sont pas présentés comme une nouvelle suite complète du kit voisin.

Lecture paginée des cinq statuts actifs de `maj.yml`, totaux contrôlés : aucun run actif aux deux préflights. Aucun producteur local détecté. Ce contrôle n'est pas un verrou transactionnel. Clé hôte épinglée avant secret, préimages sauvegardées et comparées à SFTP/HTTPS ; deux cibles seulement installées par `.part` puis renommage :

- `/veille/sources.opml` : **62 couples nom-URL exacts**, SHA256 `41e0f235dc8e373f5b2740608d401a3d02de4c78296dcadb857fb8238c07b154` ;
- `/transparence/` : **seul compteur passé de 61 à 62**, SHA256 `2ba924162fbbb2675fbfcdde7e988231f4ca5ed174c6a397ee09d0c14fc8e20a`.

Relectures SFTP exactes dès le transfert. La première lecture HTTPS de l'OPML a encore renvoyé la préimage : échec conservé, sans en attribuer la cause au cache et sans réécriture. Recontrôle en lecture seule : **deux passes SFTP/HTTPS exactes**, terminées à **2026-12-18T14:20:56Z**. Témoins `.htaccess` racine, veille et CORS Skool inchangés.

Preuves : `publication-git.json`, `livraison/preflight.json`, `livraison/sftp-result.json`, corps initiaux et `recontrole-20261218T142054Z/result.json`. Export et compteur publics livrés ; cela ne prouve pas une brève nouvelle, une hausse d'audience ou la clôture du prochain pipeline cloud. Le relais cloud est contrôlé séparément dans les pièces privées du run.
