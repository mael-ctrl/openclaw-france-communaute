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

Preuves privées : `crabe-chantiers/croissance/2026-12-18/` (captures `evidence/`, rouge/vert/suite, essai et rapports de liens). Git, transfert ciblé et HTTPS sont à vérifier séparément après admission ; les recettes locales seules ne prouvent pas la publication.
