# Veille Cline — 10 décembre 2026

## Une amélioration

Ajout du flux officiel `https://github.com/cline/cline/releases.atom`, libellé
« Cline (releases, préversions incluses) », anglais, priorité 3. Le catalogue
passe de **56 à 57 sources**, sans changer les 56 entrées existantes ni leur
ordre. Réemploi du collecteur RSS/Atom, de l'export OPML et du compteur de
Transparence ; aucune dépendance nouvelle ni modification du moteur.

Effet attendu : suivre directement les futures annonces de l'agent de code
Cline, en complément des autres outils déjà surveillés. Aucun gain d'audience
mesuré, aucune nouvelle brève Cline promise ou déclarée publiée. Préversions
signalées, pas filtrées. Quotas, fenêtre de trois jours et plafond DeepSeek
**30 €/mois** inchangés ; la priorité ne départage que les dates égales.

## Qualification primaire

- Recherche GitHub dans l'organisation `cline`, puis qualification de
  [cline/cline](https://github.com/cline/cline), non archivé. Licence principale
  **Apache-2.0** lue ; dernier push observé `2026-12-10T02:27:19Z`.
- Révision épinglée : `271201e0432e841a32e04ed4b00ee95d75cf7624`.
  Licence et README conservés, octets vérifiés contre leurs OID Git.
  Aucun code amont copié, installé ou exécuté. Référencer le flux ne valide
  ni les capacités annoncées ni les licences de tous les composants tiers.
- Flux HTTPS strict capturé à **13:02:32 UTC** : 200,
  `application/atom+xml; charset=utf-8`, **13 802 octets**, SHA256
  `559aafd3e22e789ca5de5dd38019ccce3289c2b2366b4ade1dfe6ef7b6632d3b`.
- Transport et parseur réels : dix entrées, toutes datées, aucune date future.
  **Zéro candidat dans la fenêtre de trois jours**, confirmé par deux collectes
  isolées ; cet ajout est prospectif, pas une actualité du jour. Aucun
  élargissement de fenêtre ni redatation.
- Première entrée : `v4.1.28`, date Atom lue `2026-11-26T09:57:51Z`.
  L'API du tag indique `published_at=2026-11-26T09:57:49Z`,
  `prerelease=false`, `draft=false`. Ces instants distincts sont conservés ;
  aucun n'est une preuve de première publication sur notre média.

## Recette locale

Base **`b6fcc72ff8415746c1ca6a15de5767deaebe1f46`**.
Le Bureau est illisible depuis ce cron ; le pull du clone partagé est refusé
pour conflits. Aucune réparation, reprise de rebase ou fusion de données.
Worktree indépendant sur la pointe distante, pull ff-only réussi. Rapport de
vague et inventaire des manifestes du 10 relus, aucun patch de cette vague
importé pour cette amélioration.

Contrat `tests/test_source_cline.py` rouge puis vert : source unique, export
nom-URL exact, compteur cohérent. **617 tests Python réussis** dans une copie
isolée. Vrai `engine/run.py --essai --sans-redaction` terminé à **13:08 UTC** :
**3 091 pages**, zéro rédaction payante, transfert ou publication Bluesky.
Clé chargée seulement pour lire le solde, jamais affichée. Erreurs de flux
tiers conservées dans le log, hors périmètre de cet ajout.

**715 fichiers protégés identiques**, préfixe du journal intact ; aucune donnée
de recette reprise en production. Garde des liens : **114 686 références
contrôlées, zéro erreur**, dans les budgets existants.

Preuves privées : `crabe-chantiers/croissance/2026-12-10/` — `qualification/`,
`rouge.log`, `vert.log`, `suite.log`, `essai.log`, `liens.json`,
`validation.json`. Cette recette ne prouve pas encore la livraison : contrôler
séparément les blobs distants, le workflow et les projections HTTPS.

## Livraison vérifiée à 13:43 UTC

Commit d'ajout **`913e58b9fa06127ff90b339416efa372f24a4d27`**, trois blobs
relus identiques sur `origin/main`. Dispatch unique **`48553249388`** ; aucun
nouveau dispatch ni annulation volontaire de cette mission.

Le run précédent **`48551018676`**, sur l'ancien catalogue, s'est terminé
**annulé** à **13:42:49 UTC**, après entrée dans le pipeline ; consignation
sautée. Sa clôture n'est pas une sauvegarde réussie. Les watchers bornés et
leurs relevés sont conservés. Un appel combinant deux watchers a dépassé
l'enveloppe du terminal : absence de watcher local survivant puis statut
GitHub relus, sans en déduire un échec du workflow.

Après cette clôture, inventaire paginé des cinq statuts actifs : seul le run
sur le nouveau catalogue était actif. Aucun pipeline local de production
détecté ; ce contrôle n'est pas un verrou transactionnel. Préimages SFTP et
HTTPS identiques au préflight, clé hôte épinglée avant le secret, sauvegardes
privées puis `.part` et renommage des **deux seules cibles** :

- `/veille/sources.opml` : **57 couples nom-URL exacts**, **7 258 octets**,
  SHA256 `e20100584752fde3e9cad8cf1a7defc4fdc0b3738ce42482c98f7914c1db2463` ;
- `/transparence/` : **seul compteur passé de 56 à 57**, **42 581 octets**,
  SHA256 `4b6bf1f8fb50d1519b4a4b9eee2752304e19d6a3324bdd7fd1d1a8b4fab6afcb`.

Relectures SFTP exactes puis **deux paires HTTPS canoniques exactes**, statuts
200, achevées à **13:43:43 UTC**. Témoins `.htaccess` racine, veille et CORS
Skool inchangés. Aucun contenu de recette transféré. Preuves privées :
`livraison/preflight.json`, `sftp-result.json`, `https-result.json` et corps.
Le nouveau workflow est encore en cours à ce relevé : publication ciblée
vérifiée, pas clôture de son pipeline ni de sa sauvegarde d'état.
