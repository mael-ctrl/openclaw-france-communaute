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

## Livraison vérifiée à 13:33 UTC

Commit d'ajout **`3f99859b0adc7161e50006e0e3308252f6f40aa8`**, trois blobs
relus identiques sur `origin/main`. Dispatch unique **`48309324374`**,
ensuite annulé sans job et remplacé par **`48312266681`** au même SHA.
Aucun nouveau dispatch ni annulation volontaire de cette mission.

Le run précédent **`48305164120`** est terminé **annulé** à 13:32 UTC,
après entrée dans le pipeline ; sauvegarde sautée. Ce n'est pas une simple
annulation en file ni une livraison cloud complète. Les cinq watchers bornés
et la réponse 404 de l'accès aux logs alors en cours restent conservés.

Préflight paginé des cinq statuts actifs après cette fin : seul le nouveau
catalogue actif, aucun pipeline local de production détecté. Ce relevé n'est
pas un verrou. Clé hôte épinglée avant secret, préimages sauvegardées et
exactes : SFTP des **deux seules cibles** par `.part` puis renommage et
relecture exacte :

- `/veille/sources.opml` : **56 couples nom-URL exacts**, **7 128 octets**,
  SHA256 `efb99f11eb3cb99f2e91f377c36c985a5d76a2ad2bea1140ea3e6023fc8db49b` ;
- `/transparence/` : **seul compteur passé de 55 à 56**, **42 898 octets**,
  SHA256 `b2874afa16eb360077193f4eec951a2e5b21090221080e110c734b8274c41987`.

La première comparaison HTTPS a refusé une différence, conservée dans
`livraison/https-0-opml.body` ; sa cause n'est pas établie. **Aucune réécriture**
après ce refus : deux nouvelles paires SFTP/HTTPS à **13:33:33 UTC** sont
exactes pour les deux cibles, statuts 200 et témoins (`.htaccess` racine,
veille, CORS Skool) intacts. Preuves : `livraison/preflight.json`,
`sftp-result.json`, corps initiaux et `recontrole-01/result.json`.
Aucun contenu de recette transféré. Le cloud successeur est encore en cours :
cette publication ciblée ne clôt ni son pipeline ni sa sauvegarde d'état.
