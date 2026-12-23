# Veille MarkItDown — 23 décembre 2026

## Une amélioration

Ajout du flux primaire `https://github.com/microsoft/markitdown/releases.atom`,
libellé « MarkItDown (releases, préversions incluses) », anglais, priorité 3.
Les 62 autres sources restent identiques et dans le même ordre ; catalogue,
export OPML et compteur de Transparence passent à 63 sources.

Effet attendu : compléter Docling par la veille des versions du convertisseur
Microsoft de documents en Markdown, utile aux chaînes documentaires des agents.
Aucun gain d'audience mesuré. Aucune installation, copie de code amont ou
nouvelle dépendance : le collecteur et les projections existants sont réemployés.
Budget DeepSeek de 30 €/mois, quotas et fenêtre de fraîcheur de trois jours
inchangés. La priorité départage les dates égales, sans quota réservé ni filtre
des préversions.

## Qualification de la source

- Dépôt : [microsoft/markitdown](https://github.com/microsoft/markitdown).
- Révision consultée : `3ad018d01cdd2227f8e0942c18b199df547503b5`.
  Dernier push observé par l'API : `2026-12-14T08:12:46Z`.
- Licence MIT, API et [LICENSE épinglé](https://github.com/microsoft/markitdown/blob/3ad018d01cdd2227f8e0942c18b199df547503b5/LICENSE)
  concordants ; octets vérifiés contre le blob Git
  `9e841e7a26e4eb057b24511e7b92d42b257a80e5`.
- Flux lu en HTTPS strict le 23 décembre à 13:03 UTC : HTTP 200,
  `application/atom+xml`, 361 971 octets, SHA256
  `803e248722584d8f723e2efe5fde3c3b25da7940899bd092a1a4f6037539fa2c`.
- Vrai parseur du média sur les octets conservés : dix entrées, la plus récente
  datée du 3 décembre ; **zéro candidat dans la fenêtre de trois jours**.
  Ajout prospectif : aucune ancienne release redatée, aucune nouvelle brève
  revendiquée. Le flux contient aussi des préversions.

## Recette locale

Base `46c8a2130b0f363be8ace19c39ae463dc47240d7`. Le clone partagé en conflit
est conservé intact ; worktree neuf hors Bureau sur `origin/main`, puis pull
`--ff-only` réussi dans ce seul arbre. Haystack, premier candidat examiné,
était déjà configuré dans le catalogue distant : aucun doublon ajouté.
Dernier rapport de préparation disponible et son manifeste relus ; aucun
correctif d'un autre chantier intégré.

`tests/test_source_markitdown.py` : échec attendu avant l'ajout, puis réussite
(unicité, configuration, projection OPML exacte et compteur).
**767 tests Python réussis** dans une copie séparée, puis vrai
`engine/run.py --essai --sans-redaction` terminé : **3 116 pages**, zéro
rédaction payante, transfert ou publication Bluesky. La clé n'est chargée que
pour la lecture du solde, jamais affichée. Les erreurs tierces Reddit et
L'Usine Digitale restent consignées, sans correction hors périmètre.

Les 88 fichiers de preuves/publications contrôlés sont inchangés et le préfixe
du journal intact. Aucune donnée de recette reprise dans le dépôt. Ces contrôles
locaux ne prouvent pas à eux seuls une publication ou une collecte cloud.
Pièces privées : `crabe-chantiers/croissance/2026-12-23-haystack/` (nom du
premier candidat, conservé pour la traçabilité).
