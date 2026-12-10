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
