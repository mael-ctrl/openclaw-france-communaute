# Réadmission éditoriale ARTEX — 7 décembre 2026

## Une route historique, une seule intégration

Priorité n° 1 du relais du 7 décembre : `artex-nginx-commission-europeenne-l-ia-deja-aux-deux-bouts-d-b8bbbc`. L'ancienne source était absente du catalogue Git, **mais la route HTTPS servait déjà exactement son ancien corps**. La nouvelle source corrige ses cinq sujets et réadmet cette seule route dans le build/sitemap. Ce n'est pas une première publication. ChatGPT historique, DeepSeek et les autres décisions restent exclus ; les six corrections du 6 ne sont pas réappliquées. Aucun changement de moteur, budget ou dépendance.

## Contrôle documentaire IA

Candidat privé du relais relu, puis revue IA indépendante de tous les intertitres, treize paragraphes, titre, chapeau et synthèse. Sources primaires et attributions : FBI [alerte ARTEX](https://www.ic3.gov/CSA/2026/261113.pdf), [reportage Politico](https://www.politico.eu/newsletter/brussels-playbook/cyberattack-hits-the-commission/), [Wiz](https://www.wiz.io/blog/nginx-http2-rce-vulnerabilities), [avis NGINX](https://nginx.org/en/security_advisories.html), [Nvidia 621.35](https://nvidia.custhelp.com/app/answers/detail/a_id/5940/~/geforce-hotfix-display-driver-version-621.35) et [release OpenClaw](https://github.com/openclaw/openclaw/releases/tag/v2026.11.6).

La relecture distingue tentatives/compromissions, rapprochement journalistique/enquête technique, deux anciennetés et conditions NGINX, témoignage Nvidia/hotfix facultatif, chiffres revendiqués/date API OpenClaw. Quatre précisions supplémentaires intégrées : titre « rapportent », versions OSS avec `+`, témoignage 30 Go/h « non vérifié ici », contrôle explicitement daté dans les notes. Le voisinage CVE trop court de l'ancienne preuve est complété dans la revue privée, sans modifier son manifeste. Nvidia direct 429/401 puis extraction officielle réussie : extrait distinct d'un corps HTTP brut. Ni audit de cyberattaque, installation de logiciel, mesures reproduites, certification ni validation humaine.

Date historique, slug, pivot, tags, `gen`, sources initiales et quatre ancres conservés. Une autre page partage le pivot mais pas la sélection secondaire : coexistence contrôlée, pas déduplication par pivot. Note de réécriture IA visible, ancienne empreinte JSON `9781f865daef9d5991c5adc007132f2706e7d06641e9a5748c92993c9194a38b`. Les dates de contrôle et de génération initiale ne sont pas une date de première publication.

## Recette réelle

Base `78056f67915c94023d53d19691245bd9837b4c55`. Pull partagé refusé pour six conflits et journal indexé ; conservés. Pull réussi seulement dans le worktree isolé. **50 pièces du relais et 55 de la revue indépendante vérifiées**. Recherche de réemploi : python-jsonschema/jsonschema, MIT, révision préparatoire `c17aa66023580f5cdf901a11009984427c62f4d9`, activité API reconsultée le 7 (dernier push `2026-12-07T09:36:02Z`) ; aucun code upstream exécuté/copied ni paquet ajouté. Réemploi du moteur de note existant et des recettes locales.

- **579 tests Python réussis**, suite complète `python3 -B -m unittest discover -s tests`. Six nouveaux contrats : rouges sur absence de la source, puis verts ; identité, note, ancres, attributions, non-rajeunissement News et exclusion ChatGPT.
- **Deux builds isolés à horloge commune : 6 023 fichiers identiques**, 279 424 946 octets ; **839 sources données/contenus préservées**, 621 articles. Vrai `construction.construire()`, vraie couverture JPEG **1280 × 720, 51 946 octets** décodée et flux XML parsés. Date ancienne maintenue : l'article ne revient dans aucun des deux RSS récents ni le News sitemap.
- Scan complet avec les **budgets réellement actifs**, 120 Mo/200 000 références : **146 579 références, zéro erreur**, 108 471 140 octets HTML. Premier scan privé avec ancienne recette 100 Mo refusé et conservé ; pas de hausse du budget produit ni de diagnostic de liens depuis l'inventaire tronqué.
- **Deux parcours Chromium 390/1280 px**, sans JavaScript, réseau IP interdit par l'OS : images décodées, note lisible, sommaire clavier, cinq destinations et quatre ancres historiques vérifiés, pas de débordement horizontal. Captures relues. Premier démarrage refusé faute d'exception pour le socket Unix conservé ; second lancement garde le refus réseau externe et les écritures bornées aux seules sorties QA.
- Ancien JSON et HTML conservés ; aucune source de test, sceau ou ancien journal réécrit. Une copie de recette, aucune purge des anciens lots.

Au commit d'intégration, **publication, cloud et HTTPS final restent à constater**. L'événement prospectif de réadmission/correction sera engagé après contrôle HTTPS, jamais antidaté. P9 et la chaîne historique restent ouverts.

Preuves privées : `crabe-chantiers/site/2026-12-07-integration-artex/` — `base.json`, `identity-check.json`, anciens corps, revue indépendante, rouge/vert, `preuves/` (suite, builds, scan, navigateur), sorties attendues conservées. Les preuves préparatoires demeurent intactes.
