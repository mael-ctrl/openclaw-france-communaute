# Kit OpenClaw — diagnostics finaux, 8 décembre 2026

## Périmètre unique

Candidat n° 1 du relais du 8 décembre : propagation de l'échec de `docker compose ps`, échec explicite lorsque les douze tentatives HTTP de santé échouent, message de fin déplacé après les diagnostics. La séquence sauvegarde → pull → stop → up est conservée. Le ZIP et sa ligne SHA256 sont alignés ; GUIDE, README, installateur, Compose, sauvegarde et kit Hermes ne changent pas. Aucun changement de moteur média, de données, de sceaux, de cron ou d'exploitation du VPS.

La roadmap courante classait précisément ces diagnostics non intégrés ; les six préimages/absences du lot préparatoire concordent avec `ce465fd62c8e3e20f1bb8ce0592eaea7493e12cb`. Les chantiers images/archives/métadonnées déjà livrés ne sont pas réappliqués. ARTEX et les six corrections précédentes sont acquis, et ne sont pas rouverts. Les clôtures podcast et décisions historiques préparées dans les deux autres lots ne sont pas intégrées par cette mission.

## Réemploi et provenance

Réemploi des patches du lot `hub-hermes/2026-12-08-vague-0930-diagnostics`, pas réécriture du kit. **67 pièces du manifeste du relais vérifiées intactes**. Recherche amont : [openclaw/openclaw](https://github.com/openclaw/openclaw), MIT ; code de sondes et licence épinglés à `b4f3784701bd1ec670aa8ea085736b90e77cc5c5`, dernier push API reconsulté le 8 : `2026-12-08T09:54:03Z`. Aucun code amont copié/exécuté, aucune dépendance nouvelle. La distinction liveness/readiness est conservée.

Le générateur `outils/aligner_zip_openclaw.py` est **une recette ciblée fermée sur les préimages historiques**, pas un outil général de mise à jour : son CLI refuse l'archive déjà modifiée. Il recopie les sept enregistrements ZIP non ciblés sans recompression. L'alignement déterministe est éprouvé indépendamment du patch binaire ; le script est le seul membre modifié parmi huit. ZIP : **39 764 octets**, SHA256 `e9f9b0a8cfb3ea8af9cfb5684048aac04cd03bf1d9608cf7b222e57481fa3b08`.

## Recette d'intégration réellement exécutée

- Pull partagé `--ff-only` refusé pour six conflits et journal indexé sur `71d6f76` ; laissés intacts. Pull réussi seulement dans le worktree propre sur `ce465fd`.
- Replay du lot sous confinement macOS : **32 tests uniques réussis**, sept canaris, cinq rouges de référence et rouge d'archive reproduits. Dans le worktree courant : cinq échecs de diagnostic observés avant patch, puis verts ; le contrat historique échoue aussi sur script/ZIP désalignés avant leur alignement.
- Suite complète **`python3 -B -m unittest discover -s tests` : 603 tests réussis** ; quatre tests Node du presse-papiers également réussis. Les sorties « fichiers envoyés » de fixtures ne sont pas des transferts de production.
- Vrai `construction.construire()` exécuté deux fois dans une seule copie scratch, horloge commune : **6 094 fichiers identiques**, **283 027 911 octets**, **846 sources données/contenus préservées**, cinq XML parsés. Aucun contenu de recette importé dans le dépôt. Réserve disque momentanément basse après build, puis remontée observée sans purge ; cause de variation non établie.
- Préflight SFTP chiffré : clé hôte épinglée avant accès au secret, **trois cibles identiques à la base**, **18 témoins existants sauvegardés**. Publication limitée au script, au ZIP OpenClaw et aux sommes ; aucun déployeur intégral.

**Limites :** Docker, curl et OpenClaw sont des doubles dans les tests. Aucune installation, sauvegarde/restauration réelle, migration ou mise à jour multi-OS démontrée. `/healthz` ne valide ni readiness ni version installée ; les tentatives sans timeout curl ne prouvent pas une borne wall-clock de 60 s. La branche classique conserve son diagnostic non bloquant. Les défauts d'exploitation et conflits du clone partagé restent distincts.

Au commit d'intégration, publication ciblée, recette HTTPS et issue cloud restaient à constater. **`maj.yml` publie le média, pas `sites/openclaw-france/`** : un workflow vert ne remplace pas la relecture du hub.

## Publication du hub confirmée le 8 décembre

Commit **`8d4ba1c`**, huit fichiers distants relus exactement. À **09:59:08 UTC**, publication SFTP limitée aux trois cibles : script **7 494 octets**, ZIP **39 764 octets**, sommes **164 octets**. Uploads `.part`, relecture, renommages puis relectures finales exactes ; **18 témoins inchangés**, nouvelle session SFTP de contrôle également conforme.

**Deux recettes HTTPS canoniques à 09:59 et 10:05 UTC : 13 réponses chacune**, dont les **11 ressources distribuées exactes à Git** (les huit membres du kit OpenClaw, les deux ZIP et les sommes). Accueil et page OpenClaw répondent 200 avec leur parcours de téléchargement. Les **32 contrats du kit passent sur les corps réellement téléchargés**, pas sur une projection reconstruite. Aucun kit exécuté contre un service réel. Le dispatch unique **`48034897313`** attend encore le run antérieur au relevé de 10:05 ; aucune annulation ou relance volontaire. Timeout du watcher, puis timeout d'une lecture Git locale conservés comme incidents d'observation, pas conclusions CI.

**Clôture du suivi cloud à 13:27 UTC : publication du hub acquise, exploitation média non clôturée.** Le dispatch `48034897313`, puis les deux successeurs `48044254413` et `48062235953` conservant les huit fichiers de l'intégration, ont chacun réussi les **603 tests** puis été **annulés à la limite officielle de 45 minutes**, pendant le pipeline ; les trois sauvegardes d'état ont été ignorées. Fins respectives : **11:13:21, 11:58:39 et 13:26:48 UTC**. Statuts, étapes, logs complets et annotations GitHub conservés ; aucune relance supplémentaire ni modification de timeout/cache/coordination. Le dernier contrôle HTTPS à **13:22 UTC** retrouve les 11 ressources exactes et les 32 contrats verts sur les octets publics. Ces interruptions du workflow média ne remplacent ni n'annulent le transfert ciblé du hub, qu'il ne publie pas. P9 demeure le chantier distinct de fiabilisation ; aucune réussite globale ou sauvegarde cloud annoncée.

Preuves privées : `crabe-chantiers/site/2026-12-08-diagnostics/` (base, rouge/vert, suite complète, build, préflight, relectures SFTP/HTTPS et issues cloud) ; replay confiné : `hub-hermes/2026-12-08-vague-0930-diagnostics/replay-site-1045/`. Une seule intégration fonctionnelle pour ce chantier quotidien ; livraison locale uniquement.
