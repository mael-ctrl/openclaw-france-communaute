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

## Limites

C'est un correctif documentaire vérifié, **pas une installation Docker ou multi-OS éprouvée**. L'image `latest` est mobile ; le SHA des sources n'en prouve pas l'identité. Le Compose du kit ne partage pas le namespace PID de la passerelle avec sa CLI comme l'amont actuel ; cette différence est signalée, pas corrigée ni qualifiée en runtime. Aucun test de sauvegarde/restauration, de modèle ou d'isolation n'est revendiqué. La persistance cloud, la coordination des écrivains et la reprise Git P9 restent distinctes et ouvertes. Aucun cron, compte, post ou message externe modifié.
