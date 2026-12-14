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

## Publication ciblée vérifiée à 18:52 UTC

Commit d'ajout **`8d16a3a308238c6329af66030ba47da3aba183e5`**, trois blobs
relus sur `origin/main`. Dispatch unique **`49357228396`**, remplacé en attente
(`completed/cancelled`, aucun job). Son successeur **`49358059639`** part de
**`6295679269575fa45f21aae9dda07b74bd5f481d`** : ascendance du commit d'ajout
et identité des trois fichiers vérifiées. Aucun second dispatch ni annulation
par cette mission.

L'ancien run **`49356002408`**, catalogue à 59 sources, a terminé à
**18:51:39 UTC**, `cancelled` pendant le pipeline, sauvegarde sautée. Ce n'est
pas une simple annulation en attente. Les contrats avaient réussi ; ce statut
n'est pas une clôture de déploiement. Les timeouts des watchers locaux sont
conservés séparément. La mission n'a pas changé timeout ou workflow.

Après la fin de ce producteur ancien : inventaire paginé des cinq statuts
actifs, catalogues vérifiés, aucun producteur local détecté. Ce préflight n'est
pas un verrou transactionnel. Clé hôte épinglée avant secret ; préimages exactes
SFTP/HTTPS sauvegardées ; publication `.part` puis renommage de **deux cibles** :

- `/veille/sources.opml` : **60 couples nom-URL exacts**, SHA256
  `2ec531f4cd98cba0b492d1dbc476c1073d82bfdb81c8dadd13d9207d60439f59` ;
- `/transparence/` : **seul compteur passé de 59 à 60**, SHA256
  `a9761cc48502af886a0d62c1cc7b791d68527788f750aec13f6c4931783c5dfa`.

Première comparaison HTTPS discordante après relecture SFTP exacte : refus et
corps conservés, aucune réécriture pour le masquer, cause non établie.
Recontrôle neuf terminé à **18:52:56 UTC** : **deux passes SFTP/HTTPS canoniques
exactes sur chacune des deux cibles**, statuts 200 ; témoins `.htaccess` racine,
veille et CORS Skool inchangés. Pièces : `livraison/preflight.json`,
`sftp-result.json`, `recontrole-https-01/result.json` et corps associés.

Publication ciblée confirmée. Au dernier relevé, le successeur cloud vérifie
encore les contrats : **pipeline et sauvegarde non clôturés**. Ni nouveau gain
d'audience mesuré ni publication d'une brève OpenHands affirmée.
