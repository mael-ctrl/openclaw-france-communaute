# Guide Docker détaillé : réglages avant démarrage

## Périmètre du 3 décembre 2026

Une intégration documentaire : section 3 de `sites/openclaw-france/dl/kit-openclaw/GUIDE.md`, ZIP correspondant, somme et trois contrats statiques. Candidat public n° 1 du relais du 3 décembre. La correction des 120 Mo est déjà acquise ; les prototypes privés de persistance P9 ne sont pas activables et ne sont pas importés. Les trois articles récupérés restent hors de cette mission.

Ordre explicite : assistant réussi, réglages `gateway.mode=local`, `gateway.bind=lan`, origines exactes, relecture des valeurs persistées, puis démarrage. Permissions, jeton par référence d'environnement, loopback hôte, différences Linux/rootless/Desktop et arrêt sur erreur sont explicités. Le parcours est limité à une installation neuve : aucun remplacement de configuration existante.

README, Compose, scripts, `.env.example`, autres sections et kit Hermes conservés. Le ZIP contient huit membres ; seul GUIDE change, sept membres voisins gardent leurs octets, métadonnées et flux compressés, hors offsets physiques. ZIP déterministe : `b2a39605612eb8de04e907688ddf6dbc30cb9f22c68606baf8c110b01e4187b4`.

## Sources et réemploi

Réemploi du lot préparatoire, pas de réécriture du moteur : `hub-hermes/2026-12-03-vague-0836-guide-docker/`, sous le workspace privé des chantiers. Les 71 pièces du manifeste du relais sont revérifiées intactes.

Source officielle : [openclaw/openclaw](https://github.com/openclaw/openclaw), licence MIT lue, révision `700d97933e74692a374ebf97756fecb7f820733d`. Neuf fichiers épinglés vérifiés par OID/SHA256 ; licence, documentation Docker et script de pré-démarrage retéléchargés indépendamment, octets exacts. Dernier push API observé lors de cette intégration : 03/12 à 09:46:58 UTC, distinct de la révision documentaire citée. Pas d'installateur amont adopté ou exécuté.

- [Parcours manuel](https://github.com/openclaw/openclaw/blob/700d97933e74692a374ebf97756fecb7f820733d/docs/install/docker.md#L239-L253).
- [Réglages et pré-démarrage](https://github.com/openclaw/openclaw/blob/700d97933e74692a374ebf97756fecb7f820733d/scripts/docker/setup.sh#L145-L213).
- [Options de l'assistant](https://github.com/openclaw/openclaw/blob/700d97933e74692a374ebf97756fecb7f820733d/scripts/docker/setup.sh#L867-L878).

## Recette d'intégration réellement exécutée

Pull partagé refusé pour fichiers non fusionnés ; six conflits et journal indexé préservés, aucune reprise/reset/fusion. Pull réussi seulement dans le worktree isolé sur `4eef1657d6b016bca732d98c3098863897dfb5da`.

- Test ajouté seul : trois tests, **deux échecs attendus**, aucun problème de lanceur. Patch et ZIP ensuite appliqués : trois verts.
- `python3 -m unittest discover -s tests` : **538 tests, code 0** (193,127 s).
- Deux vrais builds `construction.construire()` sur une copie scratch, horloge commune **03/12 09:54:36 UTC**, réseau/sous-processus refusés après import : **5 689 fichiers média identiques**.
- **678 données et 116 contenus** inchangés ; trois seules ressources du hub modifiées. Les huit membres ZIP comparés au kit brut ; les sept non ciblés restent inchangés jusque dans leurs flux compressés et métadonnées.
- La seule copie de build créée par cette mission a été supprimée après conservation des inventaires ; aucune ancienne preuve/source/archive purgée.

Dossier privé des preuves : `crabe-chantiers/chantier-site/2026-12-03-guide-docker/`. Les premiers constats et erreurs de recette y sont conservés, séparés des corrections.

## Publication

Au commit d'intégration : recette locale achevée ; transfert ciblé, vérification HTTPS et clôture cloud à confirmer. `maj.yml` publie le média, **pas** `sites/openclaw-france/` : le guide et son ZIP exigent un SFTP ciblé avec base exacte, sauvegardes, clé hôte épinglée, `.part` puis renommage et relecture.

## Clôture documentaire du 4 décembre 2026

**Publication du guide acquise, sans nouvelle livraison.** Le commit [`b76fe5d0535d59fae1e53ff82b0a49160b25cd12`](https://github.com/mael-ctrl/openclaw-france-communaute/commit/b76fe5d0535d59fae1e53ff82b0a49160b25cd12) est celui de la livraison : reçu SFTP ciblé du **3 décembre à 09:57:11 UTC**, trois cibles exactes et 18 témoins conservés. Les deux recettes HTTPS conservées comportent chacune **14 réponses 200, dont 11 réponses fichiers exactes**, huit membres ZIP exacts et 15 contrats documentaires réussis. La seconde est horodatée **10:16:01 UTC**. Le contrôle de gouvernance du **4 à 07:50 UTC** confirme encore l'identité à la base historique `f5f0ab8` du [GUIDE](https://openclaw-france.fr/dl/kit-openclaw/GUIDE.md), du [ZIP](https://openclaw-france.fr/dl/kit-openclaw.zip) et des [sommes](https://openclaw-france.fr/dl/SHA256SUMS.txt). Ces corps et leurs métadonnées sont réemployés, pas retéléchargés ou régénérés pour cette clôture.

**Cloud média : interruption initiale conservée, relais clos.** Le [run initial `47081128208`](https://github.com/mael-ctrl/openclaw-france-communaute/actions/runs/47081128208) est finalement `cancelled` pendant le pipeline, après contrats réussis ; sauvegarde `skipped`. Le [successeur `47091899609`](https://github.com/mael-ctrl/openclaw-france-communaute/actions/runs/47091899609), sur le même commit `b76fe5d`, réussit contrats, pipeline et sauvegarde. Son journal contient **538 tests** et le push `b76fe5d..6220cb4` à **11:41:27 UTC le 3** ; sauvegarde [`6220cb4a7e300f8492703c40b9318b52f3c24955`](https://github.com/mael-ctrl/openclaw-france-communaute/commit/6220cb4a7e300f8492703c40b9318b52f3c24955), trois ressources inchangées. Ce succès média n'est pas la preuve du transfert du hub : `maj.yml` ne le publie pas. Le cron site `509fced2ccf8` reste, dans le relevé conservé, **`failed` le 3 à 11:30 CET pour accès au fournisseur de modèle** ; ce statut ne retire pas la publication et n'est pas renommé en succès. Les timeouts du client de suivi ne sont pas l'issue du workflow.

Preuves privées : `chantier-site/2026-12-03-guide-docker/{sftp-publication/result.json,https-01/,https-02/}` et `gouvernance/2026-12-03/{jobs-47081128208.json,jobs-47091899609.json,log-47091899609.txt,kit-*.body,kit-*.json,crons-projet-final-selection.txt}`, sous `crabe-chantiers/`. Correspondances et replay hors réseau conservés dans `hub-hermes/2026-12-04-vague-0838-cloture-documentaire/`. **Clôture rédigée et vérifiée avec assistance IA** : elle complète l'état historique « à confirmer » ci-dessus, sans refaire GUIDE/README/ZIP, sans installation Docker, ni activation ou résolution générale de P9.

## Requalification indépendante du chantier site — 4 décembre

**Le chantier prioritaire est la clôture inachevée, pas une deuxième modification du kit.** Le relais du 4 classe les deux clôtures documentaires en premier ; seule celle du guide Docker est intégrée ici. Le patch podcast reste indépendant, les corrections éditoriales et la persistance P9 restent non admises. Le code et les tests du guide sont déjà sur `main` depuis `b76fe5d` : aucun nouveau code ni test artificiel n'est ajouté pour refaire cette livraison.

Pull partagé refusé pour six conflits et journal indexé sur `71d6f76`, préservés ; pull réussi seulement dans le worktree propre sur `017d8bb1d664bc2cba3e80b62eb4601203a01d57`. Les **65 pièces du manifeste du relais** sont revérifiées. Replay hors réseau des preuves historiques : **15 contrats réussis**, cinq corruptions refusées en intégrité puis en cohérence. Source officielle OpenClaw toujours MIT ; dernier push API relevé à **09:45:17 UTC** le 4, sans adoption ou exécution d'un nouvel installateur.

**Recette courante réellement rejouée : 542 tests Python, code 0** (172,037 s). Deux vrais appels isolés de `construction.construire()`, horloge commune **09:51:44 UTC**, donnent **5 773 fichiers identiques**. **840 blobs sources exacts à Git** avant build : 685 données, 119 contenus et 36 fichiers du hub, tous préservés après. Aucun accès réseau ni sous-processus admis pendant ces builds ; aucune donnée de recette réimportée.

**Nouvelle lecture HTTPS du 4, achevée à 09:52:31 UTC : 14 réponses 200, dont 11 fichiers exacts**, huit membres ZIP comparés aux fichiers individuels, somme correcte et **15 contrats sur les corps publics réussis**. Le ZIP courant a pour SHA-256 `e3ae9b4f9fadfba8f25c605048094c066c13235511d29861c77c7c7ba4f795dc` : il conserve la section d'appairage livrée entre-temps par `6e87646`. Sa différence avec le ZIP historique n'est pas une anomalie ni une autorisation de restaurer celui du 3. Aucun SFTP ni régénération du kit par cette clôture.

Preuves privées nouvelles : `crabe-chantiers/site/2026-12-04-cloture-docker/` (`preflight.json`, `replay.log`, `full-tests.log`, `build/`, `https-01/`). Cette recette ne valide ni une installation Docker ni la résolution générale des interruptions cloud. Les statuts historiques du run et du cron restent inchangés.

## Nouvelle exécution cloud et contrôle final — 4 décembre

**Clôture documentaire publiée `e2913ae`, deux blobs relus sur `main`.** Dispatch unique [47310890283](https://github.com/mael-ctrl/openclaw-france-communaute/actions/runs/47310890283), head `e2913ae44e30ac61382f261fedcf086662cc7d71` : **succès global**, **542 tests cloud** (220,132 s), pipeline et sauvegarde réussis. Le journal du groupe pipeline, séparé des fixtures des tests, rapporte **2 955 fichiers transférés** ; push `e2913ae..41f3a46` à **10:37:35 UTC**. Commit de sauvegarde `41f3a46b2548ab5d1b3f27e27a5fe46945f37cdf` récupéré, ascendance et identité du code/tests/kit/workflow vérifiées. Les timeouts de suivi de cinq minutes sont conservés sans les confondre avec un échec CI ; aucune relance supplémentaire.

**Recette HTTPS après ce déploiement, terminée à 10:38:10 UTC :** de nouveau 14 réponses 200, 11 fichiers exacts, huit membres ZIP exacts et 15 contrats publics verts ; kit d'appairage voisin intact. Contrôle média à **10:39:08 UTC** : **599 chemins d'articles Git = 599 au sitemap**, aucun absent/supplémentaire, article nouveau servi en 200 et version stable aux deux bornes (**build 10:00:33 UTC**). Cela vérifie le catalogue et cet article témoin, pas chaque HTML historique ni son exactitude factuelle.

Preuves nouvelles : `cloud.log`, `cloud-summary.json`, `run-09.json`, `push-verified.json`, `https-02/`, `media-final/` dans le même dossier privé. La seule copie scratch de recette créée ici a été retirée après conservation des inventaires ; aucune ancienne preuve/source/archive purgée. Aucun second chantier ni SFTP du hub : **guide clos, fiabilité générale P9 toujours ouverte**.

## Limites

C'est un correctif documentaire vérifié, **pas une installation Docker ou multi-OS éprouvée**. L'image `latest` est mobile ; le SHA des sources n'en prouve pas l'identité. Le Compose du kit ne partage pas le namespace PID de la passerelle avec sa CLI comme l'amont actuel ; cette différence est signalée, pas corrigée ni qualifiée en runtime. Aucun test de sauvegarde/restauration, de modèle ou d'isolation n'est revendiqué. La persistance cloud, la coordination des écrivains et la reprise Git P9 restent distinctes et ouvertes. Aucun cron ni compte modifié ; le pipeline demandé a exécuté ses annonces automatiques habituelles, distinctes d'un envoi manuel ou d'une notification Discord.
