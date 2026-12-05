# Veille SGLang — versions du moteur de service de modèles

## Périmètre du 5 décembre 2026

Une seule amélioration : ajouter le flux officiel
`https://github.com/sgl-project/sglang/releases.atom` à `data/sources.json`
(anglais, priorité 3, préversions explicitement incluses). Les 51 sources
antérieures et leur ordre relatif sont conservés ; le catalogue passe à 52.
Collecteur, export OPML et compteur existants sont réemployés. Aucun moteur,
budget, filtre, seuil de fraîcheur ou quota de publication ne change.

Effet attendu : couvrir directement les évolutions de SGLang pour les lecteurs
qui déploient des modèles, en complément des sources vLLM et llama.cpp.
Une note de version est une source de l'éditeur : elle ne démontre pas ses
performances, la compatibilité avec notre infrastructure ou un gain d'audience.
Aucun logiciel amont n'est installé, exécuté ou copié dans le média.

## Recherche et qualification de la source

Recherche GitHub préalable : dépôt `sgl-project/sglang`, révision
`2b71d22d6a0acd96b045d87c8e71de2c1cc9a4a7`, dernier push API observé
`2026-12-05T12:54:01Z`. Licence **Apache-2.0**, confirmée par lecture du
fichier LICENSE épinglé (blob `9c422689c8f5c317c7c65153b1209349ec57007e`,
identité Git vérifiée). Il s'agit d'une référence au flux des versions,
pas d'une adoption du framework ni d'une licence globale des contenus liés.

Capture HTTPS stricte du **5 décembre à 13:02:57 UTC** : statut 200,
URL finale inchangée, MIME `application/atom+xml`, **1 840 130 octets**,
SHA256 `19d65f33d0a17a6f3f6fe48c159683d21dd9db3964dcd1cb42ca862480d6f948`.
Dix entrées XML, dix reconnues et datées par le collecteur réel ; toutes
pointent vers les notes de version du dépôt. Le flux peut aussi contenir
les versions de composants (par exemple `router-v0.1.0`).

Une collecte limitée à cette source, avec état neuf, retient **un candidat**
dans la fenêtre existante de trois jours : `v1.0.0`, daté du
`2026-12-04T23:33:38+00:00` dans le flux. Aucune date future observée et
aucune date réécrite. La recette ne publie pas ce candidat. La priorité
ne réserve pas de quota : la récence précède son départage.

## Isolation et contrôles

Bureau illisible depuis ce cron ; clone partagé déjà en conflit, laissé intact.
Worktree propre sur `860f08b6dbe43b24c16c67f7b24147bddafc101f`, puis
`pull --rebase origin main` réussi dans ce seul worktree. Rapport de vague
du 5 décembre relu, ses **65 pièces** vérifiées. Aucun lot enfant importé.

- Contrat `tests/test_source_sglang.py` : rouge attendu avant ajout puis vert ;
  unicité, préversions explicites, export exact et compteur Transparence.
- **556 tests Python réussis**, en copie isolée (166,894 secondes).
- `engine/run.py --essai --sans-redaction` : code 0, **2 930 pages construites**,
  un candidat SGLang détecté. Zéro rédaction payante, transfert, annonce ou sceau.
  Clé chargée sans affichage ; plafond maintenu à 30 €/mois.
- Échecs de flux tiers conservés : LocalLLaMA/Reddit Claude 404, Usine Digitale
  403. Ils ne concernent pas SGLang et ne sont pas déclarés corrigés.
- **80 pièces de preuves/publications inchangées**, préfixe du journal préservé,
  données du worktree inchangées après recette. Aucun `data/` d'essai repris.

Preuves privées : `crabe-chantiers/croissance/2026-12-05-sglang/evidence/`.

## Publication vérifiée le 5 décembre

Commit fonctionnel **`bb505fe077c78c38d2873075282cd1fae19dc169`** :
source, contrat et document relus à l'identique sur `main` distant. La
première comparaison via sortie d'outil contenait un base64 abrégé ; elle
est conservée comme contrôle inexploitable, pas comme divergence Git.
Les trois blobs ont ensuite été décodés et comparés dans le subprocess,
avant affichage, avec vérification de leur OID et SHA256.

À **13:09:55–13:09:56 UTC**, deux lectures canoniques successives SFTP/HTTPS
confirment **52 couples nom–URL exacts** dans `/veille/sources.opml` et
le compteur 52 dans `/transparence/`. OPML SHA256 :
`65a4d01ef480541fee918e4ae4ad73b51900e3782d8aea2af21ea11be3da6418`.
Sauvegardes avant écriture, clé hôte épinglée avant secret, staging `.part`,
renommage et relecture intégrale. Tous les autres octets de Transparence
et les trois témoins racine/veille/CORS Skool sont préservés.

Le premier GET immédiatement après transfert renvoyait encore l'ancien
OPML à 51 entrées malgré la relecture SFTP exacte ; refus et corps conservés.
Le recontrôle ci-dessus réussit **sans nouvelle écriture**. Cause de cet
écart non établie, aucune purge de cache. Le préflight exhaustif paginé ne
trouvait aucun run actif ni pipeline local de publication ; ce n'est pas
un verrou transactionnel.

Dispatch unique [47523504078](https://github.com/mael-ctrl/openclaw-france-communaute/actions/runs/47523504078),
sur le commit fonctionnel : contrats **completed/success à 13:13:03 UTC**.
Au relevé de **13:13:22 UTC**, pipeline en cours, sauvegarde en attente :
la publication ciblée est acquise, pas la clôture du workflow. Aucun
redéclenchement nécessaire pour cette seule attente. Preuves privées :
`livraison/`, `recontrole-01/result.json`, `evidence/git-readback.json`
et `evidence/cloud-observations.json`. Aucun gain d'audience mesuré.
