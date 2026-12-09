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

Preuves privées : `crabe-chantiers/hub-hermes/2026-12-09-integration-delais/` ; replay scellé d'intégration : `hub-hermes/2026-12-09-vague-0930-delais/replay-integration-1045/`. Une seule intégration fonctionnelle ; livraison locale uniquement.
