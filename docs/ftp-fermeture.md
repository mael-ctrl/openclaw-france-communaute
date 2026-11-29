# FTP — fermer la connexion après refus, 29 novembre 2026

## Priorité et périmètre

Une intégration dans **P9, priorité d'exploitation de la roadmap**. Les principaux lots SEO cités dans la demande (couvertures, dates visibles/JSON-LD, archives conservées, CSS, cache/compression) existent déjà. Le relais du 28 interdit l'activation de son cache expérimental et de la reprise Git sans arbitrage : ils ne sont pas repris. Le parcours relatif livré le 28 est conservé.

Le défaut indépendant est reproduit : `deployer()` laisse son canal FTP ouvert après une erreur de connexion/bannière, authentification, navigation, lecture locale, transfert ou `QUIT`. Le pipeline peut ensuite continuer ses traitements d'erreur. Il ne faut pas dépendre du ramasse-miettes pour libérer le canal, ni envoyer encore une commande `QUIT` sur un échange défaillant.

Le correctif conserve l'objet avant `connect()`, ferme localement en cas d'exception Python, puis propage **la même exception**. Une erreur secondaire de fermeture ne masque pas la première. Le cache reste écrit seulement après succès de `QUIT`. Succès, no-op, navigation, ordre/corps des fichiers, délai de socket 180 s et bloc de transfert restent identiques. Deux anciennes fixtures sont adaptées au `connect()` explicite, sans affaiblir leurs assertions.

**Ce n'est pas une réparation du timeout cloud, de la concurrence ou du rebase.** Pas de retry, changement de délai, cache expérimental, fusion de données ou nouveau mécanisme de sauvegarde. Une interruption Python est couverte ; un arrêt forcé du processus/SIGKILL n'exécute pas ce code. Aucune panne provoquée sur OVH pour tester les erreurs.

## Réemploi vérifié

[CPython `ftplib.py`](https://github.com/python/cpython/blob/31ed3efd552afc14b4f3303155092070a13f97b2/Lib/ftplib.py#L651-L668), révision `31ed3efd552afc14b4f3303155092070a13f97b2`, dernier push API observé **29/11/2026 03:36:28 UTC**. L'API annonce `NOASSERTION`, mais le fichier `LICENSE` indique **PSF License Version 2**, avec licences historiques distinctes. Source et licence conservées, OID Git vérifiés. Utilisation de `ftplib` déjà dans la bibliothèque standard, aucun code amont recopié ni dépendance ajoutée. `close()` libère localement fichier/socket ; `quit()` dialogue d'abord et peut lever avant fermeture. Le contexte `with FTP(...)` ne convient pas ici : sa sortie tente `QUIT`, et la connexion dans le constructeur peut échouer avant son entrée.

## Recettes exécutées

Base **`b1ab0f2bca8c3267ec30970ab15a511f8e9b9491`**. Pull partagé refusé pour conflits ; pull réussi seulement dans un worktree propre du même dépôt. **105 pièces du manifeste du 28 revérifiées** ; ni conflits, journaux ni sceaux de production modifiés.

- Deux cycles rouge/vert ciblés : refus login puis bannière.
- Neuf tests unitaires supplémentaires : refus des étapes, création, lecture locale, secret absent, interruption Python, double erreur, succès et cache inchangé après refus.
- Cinq vrais échanges **TCP loopback**, sans secret : refus bannière/auth/navigation/QUIT et no-op réussi. Références fortes conservées : la preuve de fermeture n'est pas le GC. Le serveur observe EOF, `sock`/`file` sont libérés. Les quatre refus échouent sur l'ancien moteur ; succès sur le nouveau.
- **508 tests Python réussis**, suite intégrale `python3 -m unittest discover -s tests` en copie isolée.
- Deux vrais `construction.construire()` à horloge commune, réseau/sous-processus interdits : **5 387 fichiers / 248 044 047 octets identiques**, **751 fichiers données/contenus préservés**. Aucun contenu public ne doit changer du fait de ce correctif.

Preuves privées : `crabe-chantiers/site-quotidien/2026-11-29/` (rouges/verts, capture amont, liste des empreintes, builds et commandes). Les copies de recette ne sont pas importées en production.

## État de publication

Au commit initial : code et recettes locales terminés ; push, contrats cloud, pipeline, sauvegarde puis HTTPS restent à vérifier. **Un succès de production antérieur existe déjà**, run `46244467086`, contrats/pipeline/sauvegarde tous réussis, état `b1ab0f2` sauvegardé : ne pas attribuer ce rétablissement au présent correctif. Les interruptions du 28 restent des faits historiques, pas une preuve que tous les runs du 29 échouent.
