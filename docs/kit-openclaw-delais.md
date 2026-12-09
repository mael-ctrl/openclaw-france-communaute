# Kit OpenClaw — délais des sondes santé, 9 décembre 2026

## Une seule intégration

Priorité n° 1 du relais du 9 décembre : chaque sonde `curl` du script de mise à jour Docker reçoit `--connect-timeout 2 --max-time 5`. Les deux messages évoquent les douze tentatives et les délais **par sonde**, sans promettre une fin globale en 60 secondes. Séquence sauvegarde → pull → stop → up et diagnostics du 8 préservés ; aucune installation ni commande Docker réelle exécutée par cette recette.

Six cibles seulement : script, nouveau contrat de transport, adaptation du double de diagnostics, empreintes fermées du générateur ZIP, archive et sommes. Aucun changement de moteur média, catalogue, preuves historiques, workflow, cron ou VPS. Les images, métadonnées et archives déjà intégrées ne sont pas refaites ; les lots podcast et qualification distante de la vague restent séparés.

## Base et réemploi vérifiés

- Pull partagé `--ff-only` refusé pour six conflits et journal indexé sur `71d6f76`, préservés. Pull réussi seulement dans le worktree isolé sur **`d5441dd0269969fc63a0f6c6790525177aed4717`**.
- Six préimages/absences du lot préparatoire exactes : correction non intégrée à cette base. **321 pièces du manifeste du lot et 62 pièces du relais contrôlées** avant application.
- Recherche GitHub : [curl/curl](https://github.com/curl/curl), licence permissive curl effectivement lue (API `NOASSERTION`), dernier push observé **2026-12-09T08:40:15Z**. Quatre sources épinglées à `3a7c94d26ae1e71e7bef3bc3305065e8010e8373`, retéléchargées et comparées à leurs empreintes : `COPYING`, documentation `connect-timeout`/`max-time`, `src/tool_operate.c`. Réemploi des options du curl système, sans copier ni exécuter le code amont téléchargé, sans nouvelle dépendance.

## Recette réellement exécutée

- Replay du lot sous confinement macOS : **38 tests uniques**, sept canaris OS, cinq rouges de référence puis verts ; le désalignement intermédiaire script/ZIP est également refusé avant alignement. Les six patches sont réellement appliqués et leurs postimages comparées.
- **Vrai Bash → curl → socket loopback** : réponse saine, premier silence puis rétablissement, corps progressant au compte-gouttes, douze expirations avec sortie finale non nulle. Codes curl 28 observés ; le watchdog du banc ne remplace pas le timeout produit.
- Dans le worktree courant, **`python3 -B -m unittest discover -s tests` : 610 tests réussis**, 266,528 s. Aucun changement de données source produit par la recette repris en production.
- Deux appels réels à `construction.construire()` dans une seule copie scratch, horloge commune **9 décembre 10:00 UTC** : **6 195 fichiers identiques**, **287 123 367 octets**, **851 fichiers données/contenus préservés** ; cinq flux/sitemaps XML parsés. Aucun changement de moteur média.
- Générateur déterministe et patch binaire identiques : ZIP **39 842 octets**, SHA256 **`ef4ae5c8de9bb5534586710e8f904fdc40c4574f2ffb830e1abb35fdf7ca9afe`**. Huit membres comparés ; les sept non-cibles conservent contenu, métadonnées et flux compressés. Kit Hermes inchangé. Le générateur reste une recette fermée sur les préimages historiques, pas un outil général de mise à jour.
- Préflight SFTP chiffré : clé hôte épinglée avant lecture du secret, **trois cibles exactes à la base et 18 témoins existants sauvegardés**. Publication autorisée uniquement pour script/ZIP/sommes, sans déployeur intégral.

## Limites et clôture à constater

Docker, OpenClaw et les pauses sont doublés. Ni installation, sauvegarde/restauration, handshake lent, configuration curl utilisateur, disponibilité complète du service ni borne wall-clock globale validés. Les autres commandes et pauses ne sont pas bornées par ces options ; `/healthz` reste distinct de readiness/version installée. Les contrats cloud devront encore éprouver Linux.

Au commit d'intégration, publication SFTP/HTTPS et issue cloud restent à constater. **`maj.yml` publie le média, pas le hub** : son résultat ne remplace pas la relecture du script, du ZIP canonique, du ZIP réellement lié avec sa query et des sommes. Les conflits du clone partagé et la fiabilité des transferts média restent distincts.

## Publication vérifiée et issue cloud

**Commit `34583be0a6b92cf5c80f3a8a019e93d084211b5e` poussé, huit fichiers relus sur GitHub.** À **09:56:55 UTC**, les trois cibles sont publiées par SFTP : script **7 572 octets**, ZIP **39 842 octets**, sommes **164 octets**. `.part`, relecture, renommage puis relecture exacte pour chaque cible ; **18 témoins inchangés**. Une nouvelle session SFTP confirme l'ensemble, sans réécriture.

**Trois recettes HTTPS**, terminées à **09:58, 10:05 et 10:44 UTC**, comportent chacune **14 réponses** : 11 ressources distribuées exactes à Git, accueil et page OpenClaw 200, plus le ZIP exact à l'URL réellement liée **`/dl/kit-openclaw.zip?v=2`**. Les huit membres sont téléchargés individuellement, scripts compris. **38 contrats réussissent sur les octets publics à chaque recette**, avec le vrai transport curl loopback ; pas sur une projection reconstruite depuis Git.

Le dispatch unique [**48275950548**](https://github.com/mael-ctrl/openclaw-france-communaute/actions/runs/48275950548) a réussi les **610 tests sous Linux en 212,485 s**, puis a été **annulé pendant pipeline à la limite officielle de 45 minutes**, fin **10:41:51 UTC**. **3 100 lignes de transfert dans le seul groupe pipeline**, mais aucun déploiement complet ni sauvegarde d'état : étape de consignation **ignorée**. Annotation explicite du dépassement et logs complets conservés ; l'expiration des watchers locaux est distincte de cette conclusion GitHub.

Le successeur automatique **`48283525887`** sur **`5fdded4`** conserve les six cibles fonctionnelles, ascendance et postimages vérifiées ; encore en cours au contrôle de clôture. **Aucun redispatch, annulation volontaire ou modification d'exploitation**. Publication du hub acquise, clôture cloud média non acquise ; P9 demeure à traiter séparément. Le contrôle HTTPS final est postérieur à l'annulation du premier run et confirme toujours les ressources du kit. Les contrats Linux ne valident pas Docker ou une restauration réels.

La livraison voisine `5fdded4` ne touche que la distribution documentaire ; pull `--ff-only` réussi dans le worktree avant clôture. HEAD, statut et les sept fichiers protégés du clone partagé restent identiques aux captures initiales. Aucun import de données de recette, aucun sceau réécrit.

Preuves privées : `crabe-chantiers/hub-hermes/2026-12-09-integration-delais/` ; replay scellé d'intégration : `hub-hermes/2026-12-09-vague-0930-delais/replay-integration-1045/`. Une seule intégration fonctionnelle ; livraison locale uniquement.
