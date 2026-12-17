# Kit OpenClaw — portée des sauvegardes, sans promesse de restauration

## Intégration du 17 décembre 2026

Une seule intégration : candidat prioritaire du relais du 17 décembre, sur la base `4cbb173ad71935078755a1caebf36d7c4af6de82`. Les couvertures, dates HTML, citations, fermeture des listings et garde des liens déjà livrées ne sont pas réintégrées. P9 ne propose pas de nouveau patch de production dans ce relais : ses calculs de volume restent privés, la reprise opt-in reste fermée. Les addenda podcast sont un autre chantier, non importé ici.

Sept cibles : GUIDE, README, point 12 de `securite.md`, commentaires d'en-tête de `scripts/sauvegarde.sh`, nouveau contrat Python, ZIP OpenClaw et sa somme. Le corps shell depuis `set -euo pipefail`, le point 11 d'audit livré le 16, les notices port/modèle/Telegram et le kit Hermes restent inchangés.

Le conseil distingue désormais :
- le compte, le profil, la configuration et la cible classique/Docker effectivement sauvegardés ;
- une capture locale non chiffrée, une copie distante récupérable et leur confidentialité ;
- vérification d'archive, restauration dans une cible isolée et activation volontaire ;
- fichiers, secrets externes et services PostgreSQL : un dossier neuf ne suffit pas à isoler les bases externes.

Aucun comportement du script, commande utilisateur, cron ou mécanisme de production n'est modifié. Ce correctif documentaire ne prouve ni sauvegarde/restauration effective, ni sécurité d'une installation, ni compatibilité multi-OS. Les autres conseils hérités hors de ce périmètre restent à qualifier.

## Sources et réemploi

Réemploi des deux patches préparés et du générateur ZIP32 existant, sans réécriture du système de sauvegarde. Référence : [openclaw/openclaw](https://github.com/openclaw/openclaw/tree/b7cde01daec27707ee93eec2055cefa3fbb985bd), **MIT**. `docs/cli/backup.md` et `src/commands/backup-restore.ts` relus au SHA épinglé ; licence et ces deux sources retéléchargées indépendamment, octets et OID Git exacts aux preuves. Métadonnées recontrôlées : dernier push observé **2026-12-17T09:45:18Z**, distinct de la révision documentaire. Aucun code amont copié, installé ou exécuté.

Les 69 pièces du manifeste du relais ont été revérifiées avant admission. Les deux patches restent séparables, mais la distribution doit livrer les documents et leur ZIP ensemble :
- `docs-and-contract.patch` : SHA256 `d9794fc82364297e91091c6f57b0acd9d1eef114d7d77602729bd8d207e7b106` ;
- `zip-and-sums.patch` : SHA256 `39a11e9ed77a038eed0e356ec475e00fe43522e8bbb2bcc9133a2fd677acbe40`.

## Recettes réellement exécutées

**753 tests Python réussis**, `python3 -m unittest discover -s tests`, **406,877 s**. Les trois nouveaux tests sont compris dans ce total. Deux rouges documentaires reproduits, puis un rouge de désalignement ZIP avant application du patch binaire ; trois nouveaux contrats verts ensuite. `git diff --check` réussi.

Replay autonome du candidat rejoué : **21 contrats statiques uniques** (déjà compris dans la suite générale) et **27 contrôles d'intégrité distincts**, refus de 18 préimages altérées et de quatre postimages documentaires altérées. Deux générations déterministes identiques au ZIP candidat ; ses huit membres correspondent aux sources. Les quatre membres non ciblés conservent leurs contenus, flux compressés et métadonnées hors offsets nécessaires. ZIP candidat : **106 861 octets**, SHA256 `344610488e49a784f390cc07dd83940884c7aab7eedbcd4bb7c25a5d22015b7e`.

Deux builds froids `construction.construire()` dans des copies scratch isolées, réseau refusé, horloge commune **2026-12-17T09:48:24.674106+00:00** : **6 256 fichiers média identiques**, **874 sources données/contenus préservées**. Aucun `_site`, cache ou donnée de recette repris dans Git. Le moteur du média n'étant pas modifié, aucun pipeline de collecte/rédaction supplémentaire n'est lancé localement.

Le pull partagé `--ff-only` a refusé les fichiers non fusionnés. Aucun reset, abort, stash, rebase ou fusion de données : **pull réussi seulement dans le worktree isolé**. Le clone partagé reste à reprendre sans perte dans P9.

## Livraison et preuves

Préflight SFTP : clé hôte épinglée avant lecture du secret, **six cibles exactes à la base Git** et **15 témoins présents sauvegardés**. `maj.yml` ne déploie pas le hub : sa CI et le transfert ciblé SFTP/HTTPS doivent être suivis séparément.

**Au commit initial : correction complète testée localement ; push, livraison des six fichiers, relectures SFTP/HTTPS et issue cloud encore à vérifier.** Cet état intermédiaire est conservé ; la publication suivante est désormais constatée.

### Publication du hub — 17 décembre à 09:56 UTC

Code poussé **`1c97cdc9ea7eb8cbdf88b44634d8f4f7b759f91c`**, neuf blobs distants relus exactement. **Six cibles publiées par SFTP**, upload temporaire et renommage après contrôle de base ; relecture exacte de chaque cible et **15 témoins préservés**, puis deuxième session SFTP de contrôle.

**Deux recettes HTTPS complètes, à 09:56:49 et 09:56:51 UTC : 13 réponses 200 chacune, 12 fichiers exacts au commit, huit membres ZIP identiques aux sources publiques.** Le lien réel `/dl/kit-openclaw.zip?v=2` et l'URL canonique ont tous deux été téléchargés et comparés ; les trois nouveaux contrats passent contre les corps HTTPS, sans reconstruction locale. La première recette a refusé une hypothèse incorrecte du vérificateur : elle attendait le lien sans query. Son relevé est conservé (`https-01`) ; correction de la recette seulement, aucune réécriture de production pour masquer ce refus.

Dispatch unique **[`50025698930`](https://github.com/mael-ctrl/openclaw-france-communaute/actions/runs/50025698930)**, créé **09:55:37 UTC**, au SHA de la correction. **Encore `pending`, aucun job à 10:14:09 UTC**, derrière le pipeline déjà actif : ni succès ni échec déduit de cette attente, aucun redispatch. **Publication du kit confirmée ; issue cloud média encore ouverte**, les deux périmètres ne se confondent pas.

Dossier privé : `crabe-chantiers/hub-hermes/2026-12-17-integration-sauvegarde/` : `preflight.json`, `red-docs.log`, `red-zip.log`, `green-targeted.log`, `suite-complete.log`, `postimages-checked.json`, `builds-result.json`, empreintes des deux builds, `upstream-refetched.json`, `sftp-preflight/snapshot.json`. Replay indépendant : `2026-12-17-vague-0933-sauvegarde/replay-integration-01/result.json`. Aucun autre chantier intégré, aucun message externe ni Discord.
