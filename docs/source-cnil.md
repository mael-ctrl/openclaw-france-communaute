# Veille CNIL : une source primaire française

## Périmètre du chantier du 3 décembre 2026

Une seule amélioration : ajouter `https://cnil.fr/fr/rss.xml` à
`data/sources.json`, en français, priorité 4, avec `filtre_ia: true`.
Les 49 sources antérieures et leur ordre relatif sont inchangés. Le collecteur
et l'export OPML existants sont réemployés ; le catalogue passe à 50 sources.
Aucun moteur, dépendance, plafond de publication ou budget n'est modifié.

Effet attendu : diversifier la veille vers les recommandations françaises
concernant l'IA et les données personnelles, au-delà des annonces de produits.
Le filtre lexical préexistant est un préfiltre, pas une qualification juridique
ni une garantie de pertinence. Les recommandations de la CNIL ne sont pas
assimilées automatiquement à de nouvelles obligations légales. Une source
configurée ne prouve ni article publié ni hausse d'audience.

## Qualification du 3 décembre, 13:21 UTC

Le flux officiel a répondu 200 en HTTPS strict : 8 426 octets, SHA256
`0832d659652c1afe7331cec75f7e631933f16bde126c2e9629fe47796447f0cf`.
Le parseur existant a lu dix entrées, toutes datées ; quatre correspondent au
filtre IA. La plus récente est du 27 novembre : **aucun candidat dans la fenêtre
de trois jours**. L'ajout est prospectif : ni redatation ni élargissement de fenêtre.
L'OPML exporte le flux général ; il ne transmet pas le filtre local du collecteur.

Recherche GitHub préalable : `kevinho/clawfeed` (API : MIT, dernier push
2026-05-09T09:31:46Z) et `fuxiaoai/tidings-rss` (API : CC0-1.0, dernier push
2026-12-02T09:46:02Z). Ces pistes d'agrégation n'apportent pas de composant
nécessaire : **aucun code ni catalogue amont adopté**, donc pas de nouvelle
bibliothèque. Seul le lien public officiel CNIL est configuré. Les métadonnées
de licence des dépôts ne qualifient pas les droits sur les articles tiers.

## Validation locale, achevée le 4 décembre

Le Bureau est inaccessible au contexte cron et le clone partagé est déjà en
conflit : laissés intacts. Worktree dédié sur
`6220cb4a7e300f8492703c40b9318b52f3c24955`, pull réussi dans ce seul worktree.
Rapport et manifeste de la vague du 3 décembre relus ; aucun lot enfant importé.

- `tests/test_source_cnil.py` : rouge attendu avant ajout, puis vert ; unicité,
  filtre explicite, export exact de tout le catalogue et compteur Transparence.
- **539 tests Python réussis**, dans une copie isolée.
- `engine/run.py --essai --sans-redaction` : code 0, 2 840 pages construites,
  zéro rédaction, transfert et publication Bluesky ; clé chargée sans affichage.
  Cet essai a réellement été exécuté le **4 décembre à partir de 08:23 CET**,
  et n'est pas antidaté au jour prévu du chantier. Le log indique 1 123 secondes.
- CNIL : zéro entrée neuve, attendu. Échecs de sources tierces conservés :
  HN OpenClaw 502, Gemini CLI timeout, LocalLLaMA 404, Usine Digitale 403,
  Reddit Claude 429. Ils ne sont pas masqués par le build réussi.
- 78 fichiers de preuves/publications inchangés, préfixe du journal préservé,
  données du worktree inchangées. Aucun `data/` d'essai repris en production.
- OPML construit reparsé : 50 couples nom/adresse identiques au catalogue ;
  SHA256 `cc0b740e62c3375ba0c161413111cf64beec7c4831457ec00194806272821c1a`.

Preuves privées : `crabe-chantiers/croissance/2026-12-03/evidence/`.
Au 4 décembre 08:42 CET, `origin/main` est à `50c7cae` : aucune évolution
concurrente dans le moteur, les tests ou le catalogue depuis la base de recette.
L'avancée de données sera conservée par rebase du seul correctif.
## Publication vérifiée le 4 décembre à 07:47 UTC

Commit livré : `5d0cdaddb3a7c1099e1ca19876faf753b7826b9f` ; les trois blobs
ont été relus identiques sur `main` via l'API GitHub. Le rebase ne reprend
que le correctif et conserve les données cloud ; le contrat ciblé a été rejoué.

Déploiement ciblé de l'OPML et du seul compteur **49 → 50** de Transparence :
clé hôte SFTP épinglée avant secret, sauvegardes privées, base exacte du parent,
upload `.part` puis renommage et relecture intégrale. Tous les autres octets de
Transparence et les témoins `.htaccess` racine, veille et CORS Skool sont conservés.
L'inventaire paginé des runs actifs ne montrait que le nouveau catalogue ; aucun
pipeline local de publication actif. Ce préflight n'est pas un verrou transactionnel.

Deux lectures HTTPS canoniques exactes à 07:45:16 UTC, puis contrôle séparé
à 07:47:10 UTC : OPML 50 sources / 6 298 octets, même empreinte qu'en recette ;
Transparence affiche 50 flux. Pièces : `livraison/{preflight,sftp-result,https-result}.json`
et `evidence/final-verification.json` dans le dossier privé.

Le run cloud `47291565295` a **réussi ses contrats** et son pipeline reste **en cours**
au dernier relevé. La livraison ciblée est vérifiée ; la fin du pipeline et sa sauvegarde
ne sont pas annoncées comme acquises. Aucun nouvel article CNIL ni gain de trafic
n'est déduit de cet ajout prospectif.
