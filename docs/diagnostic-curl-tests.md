# Diagnostic des sondes curl du banc de tests — 24 décembre 2026

## Périmètre livré

Une intégration, candidat n° 1 du relais privé du 24 décembre :
`tests/test_kit_openclaw_timeouts.py` et
`tests/test_kit_curl_recorder_evidence.py`.
Le patch préparé le 18 puis requalifié le 24 est réemployé sans changement.

Le wrapper du **banc de tests**, pas celui du kit, conserve désormais stderr,
les arguments exacts, les compteurs d'horloge disponibles et l'implémentation
de `time.monotonic`. Il retransmet stderr et le code retour du vrai curl.
Un contrat HTTP 503 vérifie une erreur 22 rapide, sans la confondre avec un timeout.

Les classes d'assertions historiques sont identiques par comparaison AST.
Aucun délai, argument curl, script distribué, ZIP, gabarit, moteur ou donnée
éditoriale n'est modifié. Les travaux SEO déjà intégrés ne sont pas refaits.
**La cause de l'intermittence temporelle reste inconnue** : un passage vert
ne résout pas les échecs historiques. Docker, OpenClaw et sleep restent des
doubles ; les requêtes curl concernent seulement un serveur HTTP loopback.

## Vérification locale exécutée

Base : `7dbde872a21c6b7330d65aff4cae62287e261ec4`.
Le pull du clone partagé a refusé les fichiers non fusionnés ; ses conflits,
son index et ses sept fichiers de données restent protégés. Pull réussi
uniquement dans un worktree propre du même dépôt, sur la pointe distante.

- Rouge réel : le contrat 503 échoue avec « stderr curl perdu par le banc ».
- Vert ciblé puis **772 tests Python réussis**, en **319,526 s** :
  `python3 -m unittest discover -s tests`. Une passe, aucun retry jusqu'au vert.
- **Huit tests Node réussis**, les deux fichiers `.cjs` existants.
- **17 observations de vrai curl**, dont 14 timeouts ; arguments inchangés
  `-fsS --connect-timeout 2 --max-time 5`. Les premières traces sont conservées.
- Build dans une nouvelle copie scratch, sans secrets ni déploiement :
  `import construction; construction.construire()` ; **3 122 pages**, **6 281
  fichiers**, **299 259 505 octets**. **883 fichiers sources data/contenus
  inchangés**. Ce build ne valide pas factuellement les contenus.
- Deux postimages du patch identiques au manifeste de préparation ; les
  **52 pièces** du relais parent ont été revérifiées avant intégration.

Capacité requalifiée pour cette exécution seulement : arbre Git de
75 030 662 octets, pas de nouveau clone ni de copie d'anciens `_site` ; une
recette lourde à la fois, plafond d'incrément de 900 Mo et arrêt si moins de
2 Go libres. Le seuil général proposé par le lot capacité n'a pas été activé.
**3 047 612 416 octets libres** après le build ; aucune purge historique.

Preuves privées : `crabe-chantiers/site/2026-12-24-curl-diagnostic/`
(`red-recorder.log`, `green-recorder.log`, `suite.log`, `suite-curl-artifacts/`,
`suite-curl-observations.json`, `node.log`, `build-summary.json`,
`build-output-manifest.json`, `capacity-admission.json`).

Pour conserver les diagnostics d'une future recette locale, définir
`TIMEOUT_ARTIFACTS` vers **un nouveau dossier de preuves** avant la suite.
Cette intégration n'active pas d'upload automatique de ces traces en CI.

## Sources et licences

Réemploi du patch interne, sans code upstream ajouté au produit. Sources
épinglées du relais, licences retéléchargées indépendamment et OID vérifiés :

- [python/cpython](https://github.com/python/cpython/tree/3d3fe0161a37da0405f2c982ab57939d0a7c4fc6),
  PSF v2 et licences historiques (`LICENSE` ; classification API NOASSERTION).
  Dernier push observé à la requalification : 24/12/2026 09:13:45 UTC.
- [curl/curl](https://github.com/curl/curl/tree/94d770a2381180ae43a2e9a747a513a36face97d),
  licence curl permissive (`COPYING` ; classification API NOASSERTION).
  Dernier push observé : 24/12/2026 07:47:54 UTC.

## Publication et limites

Au commit initial : intégration localement vérifiée ; push, contrats Linux,
issue du pipeline et contrôle HTTPS encore à consigner. Le patch ne change
aucun octet destiné au site ni au kit : un HTTP 200 ne peut pas démontrer
l'exécution de ce nouveau contrat. Celle-ci exige les logs CI au bon SHA.

La récupération Git opérationnelle, la durée de transfert, la consignation
d'état et les prototypes P9 restent des chantiers séparés. Aucun cron,
secret, mécanisme de reprise ou règle de concurrence modifié ; aucune
notification Discord ni envoi externe hors du workflow demandé.
