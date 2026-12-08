# Veille ComfyUI — 8 décembre 2026

## Une amélioration

Ajout du flux officiel `https://github.com/Comfy-Org/ComfyUI/releases.atom`,
libellé « ComfyUI (releases, préversions incluses) », anglais, priorité 3.
Le catalogue passe de **54 à 55 sources**, les 54 précédentes restant
identiques et dans le même ordre. Réemploi du collecteur, de l'export OPML
et du compteur de Transparence existants ; aucune dépendance ajoutée.

Effet attendu : élargir la veille aux workflows visuels de génération IA,
à côté de Diffusers, plutôt que dépendre uniquement des reprises de presse.
Aucun gain d'audience mesuré ni release déclarée déjà publiée par le média.
Préversions signalées, pas filtrées. Fenêtre de trois jours, quotas et
plafond DeepSeek de **30 €/mois** inchangés ; la priorité ne départage
que les dates égales et ne constitue pas un quota par source.

## Qualification primaire

- Dépôt [Comfy-Org/ComfyUI](https://github.com/Comfy-Org/ComfyUI),
  révision `5732bd4cd573ea2760cd7d1965acf80909e0945d`, dernier push API
  observé `2026-12-08T13:19:19Z`.
- API : `GPL-3.0`. Lecture du `LICENSE` GPL v3 et du README à cette
  révision, octets vérifiés contre leurs OID Git. Aucun code amont copié,
  installé ou exécuté. Référencer le flux n'est pas adopter son logiciel.
- Flux HTTPS strict à **13:20:37 UTC** : 200,
  `application/atom+xml; charset=utf-8`, **120 269 octets**, SHA256
  `5c81f2c7f10b36960e5be3dbf43578cf0688821b24667f2ef72ebe4766d17a95`.
- Vrai transport/parseur : dix entrées datées, aucune date future ; une
  entrée récente, **v0.47.4**, datée du `2026-12-07T21:26:18Z`.
  Collecteur isolé : un candidat au premier passage, zéro au second.
- Page HTTPS de v0.47.4 : 200, titre exact et `relative-time` identique au
  flux. Réserve conservée : l'API par tag répond 404, sa liste des trois
  dernières releases commence à v0.47.0. Cause non établie ; l'identité/date
  retenues sont corroborées par le flux et la page, pas par cette API.
  La date de release ne prouve aucune première publication du média.

## Recette locale

Base `8b3a1e1002b0a9a68f265f6eb0fd4ff754bf459a`.
Bureau illisible ; clone partagé en conflit, pull refusé, aucune réparation
ni reprise de rebase. Worktree indépendant sur la pointe distante ; dernier
rapport de vague et manifeste relus, aucun autre lot importé.

Contrat `tests/test_source_comfyui.py` rouge puis vert : source unique,
export exact et compteur cohérent. **604 tests Python réussis**.
Vrai `engine/run.py --essai --sans-redaction` terminé à **13:26 UTC** :
**3 033 pages**, zéro rédaction payante, transfert ou publication Bluesky.
**891 fichiers protégés identiques**, préfixe du journal intact ; les données
de recette restent hors production. Clé chargée seulement pour lire le solde,
jamais affichée. Erreurs des flux tiers conservées dans le log, hors périmètre.
Garde de liens rejouée sur ce build : **112 580 références contrôlées,
zéro erreur**, collecte complète dans les budgets existants.

Preuves privées : `crabe-chantiers/croissance/2026-12-08-comfyui/`
(`qualification/`, rouge/vert, suite, essai, `links.json`, `validation.json`).
## Livraison vérifiée à 13:28 UTC

Commit d'ajout **`1a00289e11acec764c707ae33992fa78f2fb32cb`**, trois blobs
relus identiques sur `origin/main`. Dispatch unique **`48070454274`**,
relevé sur ce SHA. Le run précédent `48062235953` est terminé **annulé**
après entrée dans le pipeline : ce n'est pas une simple annulation en file,
ni une sauvegarde réussie. Aucune annulation déclenchée par cette mission.

Préflight paginé des cinq statuts actifs : seul le nouveau catalogue actif,
aucun pipeline local de production détecté. Ce relevé n'est pas un verrou.
Clé hôte épinglée avant secret, préimages sauvegardées et exactes : publication
SFTP des **deux seules cibles** par `.part` puis renommage et relecture :

- `/veille/sources.opml` : **55 couples nom-URL exacts**, **6 980 octets**,
  SHA256 `502be2b708cf88f7637edf66209229953e172a98b9d949e7b044d2d090d4cbe8` ;
- `/transparence/` : **seul compteur passé de 54 à 55**, **42 579 octets**,
  SHA256 `291a33f599b777eb145a2ac7d14cb7e3a5c30537ae45f26f5c2861fa49d6c26a`.

Relectures SFTP exactes puis **deux lectures HTTPS identiques** à
**13:28:38 UTC** ; autres octets de Transparence et trois témoins
(`.htaccess` racine, veille, CORS Skool) préservés. Preuves privées :
`livraison/preflight.json`, `sftp-result.json`, `https-result.json` et corps.
Aucun contenu de recette transféré. Le cloud est encore en cours : cette
livraison ciblée ne clôt ni son pipeline ni sa sauvegarde d'état.
