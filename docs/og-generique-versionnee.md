# Image de partage générique versionnée — 11 décembre 2026

## Choix du chantier

Une seule intégration, **reliquat borné du SEO #7** : l'image Open Graph générique utilisait encore une URL mutable. Les couvertures éditoriales, auteur/dates JSON-LD, catalogue conservé, CSS intégrée, gzip XML/OPML, CSS/JS et favicon versionnés existent déjà ; ils ne sont pas réintégrés. Les archives inconnues, l'alias OVH, les dates historiques non prouvées et P9 restent des chantiers distincts, sans réparation implicite.

Base relue : `26cbbb1a10a084e18d88aced8eb509a1cd041b6e`. Le pull du clone partagé est refusé pour conflits non résolus ; ces fichiers sont préservés. Pull réussi seulement dans le worktree isolé. Rapport et manifeste de la vague du 10 relus : **66 pièces intègres** ; son kit prioritaire est déjà publié. Aucun autre lot préparatoire ni changement d'exploitation importé.

## Contrat livré

- Réemploi de `engine/assets_versionnes.py`, sans nouvelle dépendance : `og-crabe.<SHA256-des-octets>.png`, copie exacte et mtime technique stable.
- Seul le repli générique des métadonnées `og:image` / `twitter:image` change d'URL. Image, description alternative, dimensions **1 200 × 630**, type PNG et contenu visible inchangés. Les couvertures éditoriales gardent leur priorité.
- Original `/assets/og-crabe.png` conservé pour les anciens consommateurs ; aucun ancien fichier immuable remplacé ou supprimé.
- Cache annuel `public, max-age=31536000, immutable` limité au nom exact et aux réponses **200/206/304**. Erreurs, autres PNG et originaux exclus. Réglages CSS/JS/favicon antérieurs préservés ; repli sans `mod_headers` éprouvé.
- Le podcast autonome ne reçoit ni script, ni iframe, ni nouveau balisage de partage. Pas de modification des contenus, dates, flux, GUID, prix ou paiements.

## Réemploi et sources

Recherche GitHub du 11/12 : réemploi du mécanisme local déjà éprouvé, plutôt qu'une nouvelle chaîne d'assets. Aucune copie ni exécution de code amont téléchargé.

- [apache/httpd](https://github.com/apache/httpd), **Apache-2.0**, révision `c73c59433c672125ef216027d593f939f4f75156`, dernier push observé **11/12 à 08:27:44 UTC**. Licence et `modules/metadata/mod_headers.c` conservés ; OID Git vérifiés. La recette utilise l'Apache déjà installé sur la machine, pas un build de cette révision.
- [python-pillow/Pillow](https://github.com/python-pillow/Pillow), **MIT-CMU selon LICENSE** (API `NOASSERTION`), révision `a29b5ab6325df23c316c8d3cbe4facaf8c0a5411`, dernier push observé **11/12 à 09:24:13 UTC**. Licence exacte conservée ; Pillow **12.3.0 déjà installé** utilisé pour les tests, pas de réinstallation. La production copie les octets du PNG existant sans réencodage.

## Recettes exécutées avant publication

- Deux rouges attendus conservés : URL générique non versionnée, puis absence de règle cache PNG. Verts ensuite ; six contrats dédiés, fixtures d'assets minimales complétées et assertions historiques d'URL actualisées sans retrait de contrôles.
- **627 tests Python réussis**, `python3 -m unittest discover -s tests` ; **huit tests Node réussis**.
- Deux builds complets dans une copie scratch, hors réseau, à la même horloge de recette : **6 210 → 6 211 fichiers** ; **6 171 identiques**, **38 HTML ne changeant que l'URL générique**, une règle locale modifiée, un PNG ajouté. **856 sources data/contenus préservées**. Aucun fichier supprimé ; aucune donnée de recette réimportée.
- PNG : **860 771 octets**, SHA-256 `e593eda4a6d077a35a04df783bfb392826dd137eda06f5289df42c6bcd2dc063` ; copie et mtime stables. Aucun gain de poids revendiqué.
- **45 requêtes Apache réel** : avant, après, sans module ; GET/HEAD/Range 206, conditionnels 304, MIME PNG, erreurs et quatre ressources versionnées témoins. Cache long absent pour le PNG avant, présent seulement après ; compatibilité sans module vérifiée.
- Vrai `engine/run.py --essai --sans-redaction` dans la copie scratch : code 0, 14 candidats, aucune rédaction, aucun transfert ni annonce. Collecte partielle : timeout Hacker News/OpenClaw, Reddit LocalLLaMA 404, Usine Digitale 403, Reddit Claude 429. Clé DeepSeek non fournie : contrôle du solde non éprouvé. Seuls état/stats et journal locaux de la recette changent ; préfixe du journal et anciens manifestes conservés.
- Garde de liens exécutée sur le build figé avec les budgets de production : résultat complet, aucune erreur ; ce vérificateur de `href/src` ne contrôle pas les métadonnées OG, contrôlées séparément.
- Préflight SFTP en lecture seule à **10:06:27 UTC** : clé hôte épinglée avant secret, base `.htaccess` exacte, original PNG identique, **14 témoins sauvegardés**. Publication et relecture restent à confirmer après commit.

Preuves privées : `crabe-chantiers/integration-site/2026-12-11-og-versionnee/` — replays, logs, inventaires avant/après, captures SFTP/HTTPS et manifeste. Les résultats d'Apache local et des builds ne constituent pas une publication.

## Publication — état au commit initial

Code et contrats complets ; transfert ciblé, dispatch cloud, lecture distante et recette HTTPS encore à confirmer. Le workflow `maj.yml` est exécuté après push ; ne pas assimiler contrats verts, cache HTTP publié et sauvegarde des données éditoriales.

Cette livraison ne prouve ni le rendu des cartes chez les réseaux sociaux, ni leur délai de cache, ni gain de performance, de trafic ou d'indexation. Aucun changement de cron, de VPS, de durée CI ou de gouvernance commerciale.
