# Veille Google Research : compléter les annonces de produits

## Périmètre du 4 décembre 2026

Une seule amélioration : ajouter le flux officiel
`https://research.google/blog/rss/` à `data/sources.json` (anglais,
priorité 4, `filtre_ia: true`). Les 50 sources antérieures et leur ordre
relatif sont conservés, notamment le flux Google AI déjà présent. Le
catalogue passe à 51 sources. Collecteur, export OPML et compteur existants
sont réemployés ; aucun moteur, budget ou plafond de publication ne change.

Effet attendu : enrichir la veille avec des travaux de recherche directement
attribuables à leur équipe, au-delà des annonces de produits. Cela ne prouve
ni publication d'une brève ni gain d'audience. Les affirmations du blog
restent celles de leur auteur, pas une validation indépendante des résultats
ou une recommandation clinique.

## Qualification en HTTPS strict

Capture du **4 décembre à 15:03:53 UTC** : statut 200, URL finale identique,
MIME `application/rss+xml`, 78 383 octets, SHA256
`d19fc8159b550340901e4a5d188940dc818b81b6e7d59675eae5762b2c96aeee`.
La page officielle `/blog/` propose bien ce flux dans son lien RSS.

- XML : 100 entrées. Le collecteur existant en lit au plus 25 : 25 datées,
  12 correspondant au filtre lexical IA.
- Collecte isolée avec état neuf : **un candidat dans la fenêtre de trois
  jours**, « Introducing MedGemma 2… », daté du 3 décembre dans le flux et
  sur la page source. Il n'est pas annoncé comme publié par cette recette.
- Le filtre lexical peut écarter des sujets pertinents dont le titre/résumé
  ne contient pas ses termes. Ni élargissement de filtre ni redatation.
- L'OPML exporte le flux général du blog ; il ne transmet pas le filtre local.
  La priorité ne réserve pas de quota : la récence précède son départage.

### Pistes écartées avant l'ajout

Inria : la route RSS retourne un interstitiel anti-robot HTML avec HTTP 200,
pas un XML exploitable par le collecteur. Aucun ajout ni contournement.
CNRS Le journal, rubrique IA : le flux est lisible mais date au 4 décembre
un article « Alan Turing, génie au destin brisé » affiché au **24 mars 2014**
sur sa page. Ce signal de fraîcheur ambigu ne convient pas à l'ajout immédiat.
Les captures sont conservées ; les dates et moteurs existants ne sont pas modifiés.

Recherche GitHub préalable : `alan-turing-institute/ai-rss-feeds`, révision
`99991e20cae3d616d9425ed9bdece68dffdd4289`, dernier push API observé
`2026-12-04T13:45:33Z`. Licence non identifiée par l'API et pas de fichier
LICENSE à la racine observée : **aucun code ni catalogue adopté**. Le flux
retenu vient du lien officiel Google, pas d'un générateur tiers. Aucun composant
supplémentaire n'est nécessaire ; la licence d'un dépôt ne qualifie pas les
articles liés.

## Isolation et contrôles

Le Bureau est illisible depuis ce cron et le clone partagé est déjà en conflit :
aucune résolution ou reprise. Worktree propre fondé sur
`8ea8daf03cc039093a50061a156ccb848b84092f` ; `pull --rebase origin main`
réussi dans ce seul worktree. Rapport de vague du 4 décembre relu, ses 65
pièces vérifiées ; aucun lot enfant importé.

`tests/test_source_google_research.py` : échec attendu avant ajout puis
succès. Le contrat contrôle l'unicité, le filtre explicite, la conservation
du flux Google AI, l'export exact du catalogue et le compteur Transparence.

## Recette locale terminée à 15:09 UTC

- **543 tests Python réussis**, en copie isolée (189 secondes).
- `engine/run.py --essai --sans-redaction` : code 0, 2 881 pages construites,
  un candidat Google Research détecté ; zéro rédaction payante, transfert,
  annonce ou sceau. Clé chargée sans affichage, plafond maintenu à 30 €/mois.
- Échecs tiers conservés dans le log : deux flux HN 502, LocalLLaMA et Reddit
  Claude 404, 01net et Usine Digitale 403. Ils ne concernent pas la nouvelle source.
- 79 pièces de preuves/publications inchangées ; préfixe du journal préservé ;
  toutes les données du worktree inchangées. Aucun `data/` d'essai repris.

Preuves privées : `crabe-chantiers/croissance/2026-12-04/evidence/`.
Les fichiers `google-research/inria.*` et `google-research/inria-qualification.json`
portent un nom hérité du premier candidat ; leur URL et leur contenu identifient
Google Research sans ambiguïté. Ils restent conservés tels que capturés.

## Publication vérifiée le 4 décembre

Une livraison voisine a avancé le hub pendant la recette : rebase du seul
correctif sur `028a523c8dfbdfdcf71c160f6ffe8d12d62413e1`, conservation de
ses cinq chemins, puis **547 tests réussis** sur la combinaison (log
`suite-rebase.log`). Moteur et données de production non remplacés par la recette.

Commit fonctionnel poussé : `9f6d30922002230a3f5e00636334d7fa1e77c5dd`.
Les trois blobs sources/test/document ont été relus exactement sur `main`.

À **15:14:50 UTC**, livraison ciblée vérifiée en SFTP et par deux lectures
HTTPS canoniques : `/veille/sources.opml` contient 51 sources et le seul
compteur de `/transparence/` passe de 50 à 51. OPML : 6 411 octets,
SHA256 `22a313257e828d95495ed2578140977206d559eadf588dfd2490b53a00b2670e`.
Sauvegardes avant écriture, clé hôte épinglée avant secret, staging `.part`,
renommage et relecture intégrale. Tous les autres octets de Transparence
et les témoins racine/veille/CORS Skool sont conservés.

Le relevé paginé des runs actifs ne montrait que le nouveau catalogue ; aucun
pipeline local de publication actif. Ce préflight n'est pas un verrou global.
Le run antérieur `47353949950`, annulé pendant son pipeline, n'est pas classé
comme simple annulation en file d'attente et n'a pas été relancé.

Le dispatch `47362527068`, au commit fonctionnel, a **validé ses contrats à
15:17:07 UTC**. Son pipeline est alors en cours et la sauvegarde reste en
attente : la livraison ciblée n'est pas une clôture cloud. Preuves dans
`livraison/{preflight,sftp-result,https-result}.json` et `evidence/cloud-state.json`.
Aucun gain d'audience ni nouvelle publication Google Research n'est déduit.
