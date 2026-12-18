# Kit OpenClaw — accès SSH de secours avant restriction

## Périmètre du 18 décembre 2026

Une seule intégration : candidat prioritaire du relais du 18, après contrôle de la base `ccd1c1cb889681e081e9b1df6f562927d7d2f998`. Le point 6 de la checklist exige désormais un secours fournisseur indépendant de SSH, une session conservée, une authentification par clé dans une nouvelle connexion sans multiplexage, une configuration vérifiée avant application et un nouvel essai après application. Les méthodes password, keyboard-interactive/PAM et les combinaisons MFA sont distinguées ; aucune commande de redémarrage universelle n'est proposée.

GUIDE et README renvoient à cette procédure. Les assurances « quelques réglages suffisent » et « cinq minutes, vous dormez tranquille » sont remplacées par des limites explicites. Trois documents, leur ZIP et ses sommes, plus un contrat statique sont concernés. Aucun script, configuration active, hôte, service SSH, cron ou paramètre de déploiement n'est modifié.

Les priorités SEO déjà présentes ne sont pas réintégrées : meta robots, News sitemap, couvertures, balises temporelles visibles, auteur/citations JSON-LD, pagination et catalogue conservé, fermeture des listings ciblés. Leurs contrats font partie de la suite globale. Cela ne valide pas les dates de première publication inconnues, l'indexation Google, les URL historiques absentes des sources ni l'alias OVH. P9 reste ouvert ; le candidat d'échéance FTP et le diagnostic curl de la vague ne sont pas ajoutés à ce lot.

## Réemploi et sources

- Dépôt documentaire : [openssh/openssh-portable](https://github.com/openssh/openssh-portable/tree/f4fd1fd49680566003e4411484bd15620e7c9b35), révision `f4fd1fd49680566003e4411484bd15620e7c9b35` ; dernier push observé le 18 décembre à 07:39:15 UTC.
- Licence API `NOASSERTION`, fichier `LICENCE` relu : ensemble BSD et licences plus permissives, pas une absence de licence. `LICENCE` et `ssh_config.5` retéléchargés par le parent, octets et OID vérifiés contre les sources épinglées.
- Explication indépendante en français ; aucun code OpenSSH copié ou exécuté. Les références précises `sshd.8`, `sshd_config.5`, `ssh_config.5` et `sshd.c` figurent dans la checklist.
- Réemploi du générateur ZIP et des contrôles du lot préparatoire. Les deux patches sont appliqués ensemble ; aucun lot de données ou build de sous-agent n'est importé.

## Recette réellement exécutée

- Pull partagé `--ff-only` refusé : six conflits et journal indexé préservés. Worktree propre créé depuis `origin/main`, pull réussi ici seulement. Aucun reset, abort, stash ou fusion du clone partagé.
- **761 tests Python réussis**, `python3 -m unittest discover -s tests`, 311,727 secondes. Nouveaux contrats documentaires rouges sur la base, puis rouge d'identité ZIP après les notices, enfin verts après alignement de l'archive.
- Replay indépendant : **28 tests statiques uniques et 29 contrôles d'intégrité**, inclus/non additionnés à la suite générale selon leur nature. Vingt préimages et trois remplacements altérés refusés. Deux générations identiques au patch binaire ; cinq membres non ciblés conservés jusque dans les flux compressés et métadonnées.
- Deux builds froids isolés, sans réseau, à horloge commune : **6 267 fichiers média identiques**, **878 sources données/contenus préservées**. Appel réel `construction.construire()`. Les fichiers de recette ne rejoignent pas la production.
- Préflight SFTP : **cinq cibles exactes à la base**, **16 témoins présents sauvegardés**, clé hôte épinglée avant lecture du secret. Le script de sauvegarde devient ici un témoin inchangé, pas une cible.
- Premier appel du vérificateur avec option `--state` refusé par argparse ; appel corrigé avec son interface réelle `--phase postimage`, succès. Aucun verdict vert déduit de cet échec de lanceur.

Preuves privées : `crabe-chantiers/hub-hermes/2026-12-18-integration-ssh/` ; capsule et replay : `hub-hermes/2026-12-18-vague-0930-ssh/replay-integration-01/`. Manifeste du relais : 38 pièces relues intactes. Aucune purge d'ancien lot ; copies bornées, environ 1,24 Go libre après les builds.

## Publication — à compléter après relecture distante

Au commit d'intégration, code/documentation/ZIP testés ; livraison ciblée hub, vérification HTTPS et issue cloud encore à constater. `maj.yml` publie le média, **pas** `sites/openclaw-france/` : les deux chaînes doivent être qualifiées séparément. Le run de la veille `50025698930` est bien annulé pendant pipeline, sauvegarde ignorée ; la revue du 17 le mentionne déjà, il n'est pas reclassé en succès.

Une notice cohérente ne prouve ni accès SSH réel, ni secours fournisseur fonctionnel, ni sécurité globale, ni installation multi-distribution. Aucun de ces essais opérationnels n'a été exécuté. Les autres conseils hérités de la checklist ne sont pas déclarés intégralement audités.
