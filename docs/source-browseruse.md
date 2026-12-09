# Veille Browser Use — 9 décembre 2026

## Une amélioration

Ajout du flux officiel `https://github.com/browser-use/browser-use/releases.atom`,
libellé « Browser Use (releases, préversions incluses) », anglais, priorité 3.
Le catalogue passe de **55 à 56 sources** ; les 55 précédentes restent
identiques et dans le même ordre. Réemploi du collecteur, de l'OPML et du
compteur de Transparence existants ; aucune dépendance nouvelle.

Effet attendu : couvrir directement les évolutions des agents de navigation
web. Aucun gain d'audience mesuré ni release déclarée déjà publiée par le
média. Préversions signalées, pas filtrées. Fenêtre de trois jours, quotas et
plafond DeepSeek de **30 €/mois** inchangés ; priorité utilisée seulement à
dates égales. Aucune affirmation de performance du dépôt amont reprise.

## Qualification primaire

- Chasse GitHub : Aider-AI/aider, Apache-2.0, dernier push observé
  `2026-05-22T14:02:20Z`, non retenu pour cette veille du jour ;
  [browser-use/browser-use](https://github.com/browser-use/browser-use), MIT,
  dernier push observé `2026-12-09T03:46:51Z`, retenu.
- Révision qualifiée : `8ced75f8f0816c9ffdada6ac51840b038bc2d0b2`.
  Licence MIT et README conservés, octets vérifiés contre leurs OID Git.
  Aucun code amont copié, installé ou exécuté. Référencer un flux ne signifie
  pas adopter le logiciel ni valider ses promesses.
- Flux HTTPS strict à **13:02:51 UTC** : 200,
  `application/atom+xml; charset=utf-8`, **38 004 octets**, SHA256
  `9f6baf9e8a69d3c2b232429438231ee72d0350ecdc6007a3b36cd740bfdd65a7`.
- Transport/parseur réels : dix entrées datées, aucune date future ; une
  entrée récente, **1.0.12**, datée du `2026-12-08T21:30:45Z`.
  API officielle par tag concordante (`prerelease=false`). Collecteur isolé :
  un candidat au premier passage, zéro au second. La date de release n'est
  pas une preuve de première publication du média.

## Recette locale

Base `d92b5faa76268846d1908090eb42ada3e5c76de6`.
Bureau illisible ; pull du clone partagé refusé pour conflits, aucune
réparation, reprise de rebase ou fusion de données. Worktree indépendant
sur la pointe distante, pull ff-only réussi. Rapport de vague du jour et
manifeste de projection relus ; aucun de ses patches importé.

Contrat `tests/test_source_browseruse.py` rouge puis vert : source unique,
export exact et compteur cohérent. **611 tests Python réussis**.
Vrai `engine/run.py --essai --sans-redaction` terminé à **13:09 UTC** :
**3 084 pages**, zéro rédaction payante, transfert ou publication Bluesky.
**896 fichiers protégés identiques**, préfixe du journal intact ; les données
de recette restent hors production. Clé chargée seulement pour lire le solde,
jamais affichée. Erreurs de flux tiers conservées dans le log, hors périmètre.
Garde de liens rejouée : **114 427 références contrôlées, zéro erreur**, dans
les budgets existants.

Preuves privées : `crabe-chantiers/croissance/2026-12-09/`
(`qualification/`, rouge/vert, suite, essai, `links.json`, `validation.json`).
La recette locale ne prouve pas encore la livraison : contrôler séparément
les blobs distants, le workflow puis les deux projections HTTPS.
