# Veille OpenHands — 14 décembre 2026

## Une amélioration

Ajout du flux officiel `https://github.com/OpenHands/OpenHands/releases.atom`,
libellé « OpenHands (releases, préversions incluses) », anglais, priorité 3.
Le catalogue passe de **59 à 60 sources** ; les anciennes entrées et leur ordre
sont conservés. Réemploi du collecteur existant, de l'OPML et du compteur de
Transparence. Aucun nouveau moteur, quota ou plafond de dépense : DeepSeek
reste plafonné à **30 €/mois**.

Effet attendu : suivre directement les versions d'**Agent Canvas**, le périmètre
actuel de ce dépôt OpenHands. Le README épinglé distingue le SDK/Agent Server,
le client TypeScript et Automation dans d'autres dépôts : ce flux ne couvre
pas toutes leurs versions. Aucun gain d'audience ou article publié n'est déduit
de l'ajout ; priorité 3 départage seulement les dates égales.

## Qualification primaire

- Recherche GitHub : dépôt [OpenHands/OpenHands](https://github.com/OpenHands/OpenHands),
  licence principale **MIT**, dernier push observé `2026-12-14T14:58:42Z`.
  Révision épinglée **`4080350d04f4eb2ba379095d3b7b6337a93a1be9`**.
- README et LICENSE conservés avec contrôle des OID Git et SHA256. Aucun code
  amont copié, installé ou exécuté. Les capacités et la sécurité d'Agent Canvas
  ne sont pas auditées. Qwen-Agent a aussi été examiné, non retenu : dernier
  push observé le 4 mars 2026, moins récent que ce candidat.
- Capture HTTPS stricte à **2026-12-14 15:25:18.940829+00:00** : statut 200,
  **266133 octets**, SHA256 `12230dfb13a2312534d1ad92e57887f49af4cf7c845cceaec433bdc15c3708cb`.
- Parseur HTTP réel : **10 entrées datées**, aucune future, **1 candidate** dans
  la fenêtre existante de **3 jours** (`v1.54.0`). Dates Atom et API
  conservées séparément. Ni redatation ni élargissement de la fenêtre.
- Replay du collecteur sur le XML conservé : **1 candidate au premier passage,
  0 au second**. Préversions possibles, sans filtre de stabilité ajouté.

## Recette locale

Base **`0d8a348504cbf1ff79344d9cc1f9067380334595`**. Bureau inaccessible comme
dépôt Git dans le contexte cron ; clone partagé toujours conflictuel, préservé.
Worktree indépendant sur `origin/main`, `pull --rebase` réussi ici uniquement.
Rapport et manifeste de la vague du jour relus ; aucun lot de préparation importé.

- `tests/test_source_openhands.py` : **rouge puis vert** sur présence unique,
  projection OPML exacte et compteur cohérent.
- **705 tests Python réussis**, suite réelle dans une copie isolée (355,785 s).
- L'enveloppe terminal a expiré après la suite, pendant le premier essai. Ce refus
  est conservé ; absence de processus survivant contrôlée avant reprise.
- Reprise réelle `engine/run.py --essai --sans-redaction` : succès, **3 111 pages**,
  14 candidats globaux, zéro rédaction payante, transfert ou publication Bluesky.
  Clé chargée seulement pour lire le solde, jamais affichée. Les trois erreurs
  de flux tiers (deux Reddit 404, Usine Digitale 403) sont consignées séparément.
- **1 369 fichiers suivis du worktree préservés** ; seuls état de collecte,
  statistiques et journal de la copie ont changé. Préfixe du journal intact,
  manifestes préservés ; aucune donnée de recette reprise en production.
- Garde des liens sur le build réel : **115 420 références contrôlées**, zéro
  erreur, budgets existants conservés.

Preuves privées : `crabe-chantiers/croissance/2026-12-14/` : `evidence/`,
`vert.log`, `suite.log`, `essai.log` (interrompu), `essai-reprise.log`,
`validation-reprise.json`, `liens.json`. La recette locale ne prouve pas une
livraison ; vérifier séparément Git distant, workflow et projections HTTPS.
