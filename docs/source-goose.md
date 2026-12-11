# Veille Goose — 11 décembre 2026

## Une amélioration

Ajout du flux officiel `https://github.com/aaif-goose/goose/releases.atom`,
libellé « Goose (releases et composants, préversions incluses) », anglais,
priorité 3. Le catalogue passe de **57 à 58 sources**, sans changer les
57 entrées existantes ni leur ordre. Le flux comprend aussi **oi-kit en alpha** :
ce n'est pas un flux limité aux versions stables de l'application Goose.

Réemploi du collecteur RSS/Atom, de l'export OPML et du compteur de Transparence.
Aucun moteur ni dépendance ajoutés. Effet attendu : couvrir directement les
annonces de cet agent et de ses composants ; ni nouvelle brève promise ni gain
d'audience mesuré. Fenêtre de trois jours, quotas et budget DeepSeek **30 €/mois**
inchangés ; la priorité ne départage que les dates égales.

## Qualification primaire

- La recherche initiale `block/goose` résout vers le dépôt canonique
  [aaif-goose/goose](https://github.com/aaif-goose/goose), non archivé.
  L'URL canonique est celle configurée, sans doublon avec l'ancienne adresse.
- Licence principale **Apache-2.0**, dernier push observé
  `2026-12-11T14:12:02Z`. Révision épinglée
  **`b2e4a92adf929ba98af3a4092ef0c175ee0b7bb8`** ; README et LICENSE conservés
  et vérifiés contre leurs OID Git. Le README distingue bien Goose et oi-kit.
  Aucun code amont copié, installé ou exécuté ; les capacités annoncées et
  licences des dépendances n'ont pas été auditées.
- Flux HTTPS strict à **14:15:43 UTC** : **200**, **45 153 octets**, SHA256
  `7080b4b2ab2bfeb7618e23eef4adce01fa1357180f38f8abe3e127bf67ee6c24`.
- Transport/parseur réels : **dix entrées**, toutes datées, aucune future.
  **Deux candidates** dans la fenêtre de trois jours : `v1.63.0` et
  `oi-kit-v0.1.0-alpha.17`. Replay du collecteur sur cette capture avec état
  privé : deux candidates au premier passage, zéro au second. L'essai global
  a également téléchargé ce flux et relevé deux entrées neuves.
- `v1.63.0` : date Atom `updated=2026-12-10T18:12:38Z` ; API du tag
  `published_at=2026-12-10T16:52:13Z`, `prerelease=false`, `draft=false`.
  Dates distinctes conservées, aucune ne prouve une publication sur le média.
  L'alpha du composant n'est pas présentée comme une version stable de Goose.

## Recette locale

Base **`c08aa111e1b6160e97bfd385122edb04a06412f5`**. Accès au Bureau expiré ;
clone partagé trouvé avec six conflits et journal indexé, laissé intact.
Worktree indépendant créé sur `origin/main`, **pull --rebase réussi seulement
ici**. Dernier rapport de vague et roadmap relus ; aucun autre lot importé.

Contrat `tests/test_source_goose.py` **rouge puis vert** : présence unique,
absence de l'ancienne URL, projection OPML nom-URL exacte et compteur cohérent.
**628 tests Python réussis** dans une copie isolée. Vrai
`engine/run.py --essai --sans-redaction` réussi, terminé avant **14:24:09 UTC** :
**3 091 pages**, zéro rédaction payante, transfert ou publication Bluesky.
Clé chargée seulement pour lire le solde, jamais affichée. Les trois erreurs
sur des flux tiers sont conservées dans `essai.log`, sans correction hors
périmètre.

**715 fichiers protégés identiques**, préfixe du journal intact ; aucune donnée
de recette reprise en production. Garde des liens : **114 688 références
contrôlées, zéro erreur**, dans les budgets existants.

Preuves privées : `crabe-chantiers/croissance/2026-12-11/` — `evidence/`,
`vert.log`, `suite.log`, `essai.log`, `liens.json`, `validation.json`.
La recette locale ne prouve pas la livraison : contrôler séparément les blobs
distants, le workflow et les projections HTTPS. Le run précédent
`48799821370` publie encore l'ancien catalogue au relevé de 14:24 UTC ; aucun
repli ciblé ne doit le devancer.

## Livraison vérifiée à 14:58 UTC

Commit d'ajout **`6416901b2be0dbaff14a3d3e528125c974a3d812`**, trois blobs
relus sur `origin/main`. Le rebase a conservé la livraison voisine du guide/ZIP
OpenClaw `a454158` : aucune modification moteur ou catalogue par ce voisin.
**632 tests Python réussis sur la base combinée**, **1 327 fichiers suivis
identiques avant/après suite**. Le résultat initial de 628 tests reste celui
de la première base, sans remplacement de ses preuves.

Dispatch unique **`48802149242`** sur le commit d'ajout. L'ancien run
**`48799821370`** s'est terminé **annulé à 14:57:36 UTC**, pendant pipeline,
consignation sautée ; ce n'est pas une sauvegarde réussie. Aucun run annulé
volontairement par cette mission, aucune relance supplémentaire.

Après clôture de l'ancien run : inventaire paginé des cinq statuts actifs,
contrôle des catalogues de chaque tête, absence de producteur local détecté.
Ce contrôle ponctuel n'est pas un verrou transactionnel. Préimages SFTP et
HTTPS conformes au catalogue parent ; clé hôte épinglée avant secret,
sauvegardes privées, puis `.part` et renommage des **deux seules cibles** :

- `/veille/sources.opml` : **58 couples nom-URL exacts**, **7 407 octets**,
  SHA256 `620e5f1e97297fe0e0c41b9b61eb90a8db8b51d6749b8e9516da63f263006357` ;
- `/transparence/` : **seul compteur passé de 57 à 58**, **42 581 octets**,
  SHA256 `fe8dd3d080c23546465b21d555d04e45ef7e3df605350fd20a2aeba4a1804304`.

Relectures SFTP exactes puis **deux paires HTTPS canoniques exactes**, statuts
200, achevées à **14:58:32 UTC**. Témoins `.htaccess` racine, veille et CORS
Skool inchangés. Aucun état de recette transféré. Preuves privées :
`livraison/preflight.json`, `sftp-result.json`, `https-result.json` et corps.
Le nouveau workflow est encore en cours à ce relevé : publication ciblée
vérifiée, pas clôture de son pipeline ni de sa sauvegarde d'état.
