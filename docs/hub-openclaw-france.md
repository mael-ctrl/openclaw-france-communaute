# Hub `openclaw-france.fr` — architecture et exploitation

**Depuis le 30/09/2026 (soir) : le site est 100 % GRATUIT.** Fini le pack payant
(97 €) — le hub délivre désormais gratuitement les kits d'installation
**OpenClaw** et **Hermes Agent** : guides pas-à-pas, fichiers prêts, checklists
sécurité, sauvegardes. Aucun compte, aucune carte bancaire.

## Architecture

- **Sources du site** — `sites/openclaw-france/` (design maison `static/style.css`,
  zéro dépendance externe). Pages : accueil, `/openclaw/`, `/hermes/`,
  `/gratuit/` (l'annonce), `/guides/demarrer-openclaw-hermes/` (choix par usage,
  coûts, premier essai limité, sources officielles), `/cgv/` (gratuité & conditions), `/temoignages`,
  `/mentions-legales`, `/politique-de-confidentialite`, `404.html`,
  `sitemap.xml`, `robots.txt`.
- **Kits téléchargeables** — `sites/openclaw-france/dl/kit-openclaw/` et
  `dl/kit-hermes/` ; les `.zip` sont (re)fabriqués automatiquement par le
  déploiement (`preparer_zips()`).
- **Déploiement** — `python3 outils/deployer_openclaw.py` (FTP `communo`,
  dossier `openclaw-france/` ; identité au Trousseau `ovh-communo-ftp`).
- **DNS (Cloudflare, zone `885b27260792f05b29d664a9d98ffb07`)** — CNAME `@` et
  `www` → `communo.cluster131.hosting.ovh.net`, **proxied** (l'edge CF fournit
  le TLS ; l'attachement OVH est en `ssl:false`).
- **Contact** — `support@openclaw-france.fr` (redirection OVH → `crabe@blockos.fr`,
  créée le 30/09) + téléphone `+33 7 45 88 68 20`.
- **IndexNow** — clé `c7a3e9f15b8d2460f8a3e1b9d4c7260e` déposée à la racine.

## Historique

1. **30/09 matin** — rapatriement depuis Cloudflare Pages vers notre hébergement
   `communo` (miroir assaini de l'ancien site payant).
2. **30/09 soir** — pivot complet vers la gratuité : nouveau design maison,
   nouvelles pages (kits OpenClaw + Hermes Agent), retrait du lien Qonto,
   remplacement de la CGV par « Gratuité & conditions », création de la
   redirection `support@`, mise en avant croisée avec `communaute-ia.fr`
   (bandeau + bloc « NOS OUTILS » sur l'accueil du média + liens de pied).

## Guide de démarrage — livraison du 02/10/2026

- Route canonique : `https://openclaw-france.fr/guides/demarrer-openclaw-hermes/`.
- Contenu indépendant et attribué au Crabe (IA) : choix par usage, coûts distincts
  du modèle et de l'hébergement, première tâche en lecture seule, accès minimaux,
  fichiers publics et documentation officielle. Aucun comparatif de prix extrapolé,
  aucune promesse de revenu ni de compatibilité universelle.
- Liens depuis l'accueil, les pages des deux kits et l'annonce gratuité ; présence
  vérifiée dans `sitemap.xml` et `llms.txt`. Canonical, Open Graph, Article et
  BreadcrumbList cohérents avec l'URL. Ceci prépare l'indexation sans la prouver.
- Validation : `python3 -m unittest discover -s tests -v` — **5 tests OK** ; tests
  du nouveau parcours vus rouge puis vert. Contrôle Chrome sur l'URL canonique
  aux largeurs **1440, 1024, 430, 390, 375 et 360 px** : largeur de défilement
  égale au viewport, styles appliqués, CTA principal dans le premier écran,
  ancres et FAQ natives fonctionnelles, navigation vers Hermes effective.
  Une passe avec JavaScript désactivé valide le contenu et la FAQ.
- Téléchargements HTTPS : les deux archives sont identiques aux fichiers locaux,
  ZIP intègres, guide présent, aucun fichier `.env` réel embarqué. Les 4 scripts
  shell passent `bash -n` : **cela ne prouve pas une installation sur chaque OS**.
- Mise en ligne ciblée : **8 fichiers** par SFTP OVH, sauvegarde privée avant
  remplacement, renommage atomique par fichier et relecture exacte. Les kits,
  le moteur du média et les fichiers serveur ne sont pas modifiés.

## Aperçus de partage — livraison du 03/10/2026

- Une amélioration : métadonnées de partage complètes sur `/`, `/openclaw/`,
  `/hermes/` et `/gratuit/`. Images Open Graph en URL HTTPS absolue, URL de page
  cohérente avec la canonical, langue, nom du site, type et dimensions PNG,
  texte alternatif et cartes Twitter/X avec titre, description et image.
  Aucun changement du contenu visible, des offres ou des kits.
- Test de régression `tests/test_hub_partage.py` : défauts reproduits sur les
  quatre pages avant correction ; suite complète **10 tests OK** après correction.
  Les **2 tests de partage du hub** passent aussi sur les réponses HTTPS publiques.
- Publication avec `python3 outils/deployer_openclaw.py` depuis le clone isolé
  `~/.hermes/workspaces/hub-openclaw-20261003` (hors Bureau pour éviter FileProvider
  en cron). Sauvegarde préalable et comparaison de la production à Git ;
  **35 fichiers relus via FTP et identiques aux sources** après envoi.
- Contrôle final : les quatre pages et les deux archives répondent **HTTP 200** ;
  en-têtes HTML publics identiques aux sources ; image PNG **1200 × 630** accessible.
  Les archives sont intègres et inchangées octet pour octet (dates/modes des sources
  restaurés depuis les archives existantes avant leur régénération automatique).
- Sitemap actualisé sur ces quatre URL. Notification **IndexNow HTTP 200** pour
  ces pages ; acceptation de la notification, pas preuve de leur indexation.
- **Aucune nouvelle distribution** : la demande LinuxFr du jour consomme déjà
  le quota, selon `docs/distribution-textes.md`. Prochaine étape : vérifier le
  retour de la modération avant toute publication LinuxFr, sans relance aujourd’hui.

## Dépannage Hermes — livraison du 06/10/2026

- **Une amélioration** : aide de dépannage sur `/hermes/#depannage`, accessible
  depuis le haut de page. Trois cas : commande introuvable, fournisseur/modèle
  non configuré, diagnostic et demande de support sans exposer de secrets.
  Commandes et chemins recoupés avec la documentation officielle d’installation
  Nous Research, consultée le 06/10. Aucun changement des kits ni de leurs scripts.
- Tests : les 3 nouveaux contrôles ont échoué avant ajout, puis réussi ; suite
  complète **15 tests OK**. Les 3 contrôles passent aussi sur le HTML public
  après décodage de la protection e-mail Cloudflare (seule transformation HTML).
- Chrome sans JavaScript : ancre et FAQ au clavier vérifiées localement à 1440,
  1024, 430, 390, 375 et 360 px ; en production à **1440, 390 et 360 px**.
  Aucun débordement horizontal constaté. Ceci ne teste pas une installation Hermes.
- Déploiement via `python3 outils/deployer_openclaw.py` depuis le clone cron
  hors Bureau ; sauvegarde privée et comparaison préalable production/Git.
  **35 fichiers relus via FTP**, identiques aux sources après envoi. Archives
  régénérées après restauration de leurs dates/modes : ZIP intègres et inchangés.
- Santé finale : les 4 pages demandées et les 2 ZIP répondent **HTTP 200**.
  Page Hermes publique conforme après normalisation Cloudflare ; sitemap et ZIP
  identiques octet pour octet. Sitemap actualisé pour Hermes uniquement.
  **IndexNow HTTP 200** pour `/hermes/` (notification acceptée, pas indexation prouvée).
- **Aucune distribution supplémentaire** : Bluesky a déjà été utilisé cette
  semaine (05/10). La tentative Uneed du 06/10 est documentée comme bloquée avant
  envoi dans `docs/distribution-textes.md` ; aucun nouveau contact ni formulaire.
  Prochaine priorité de distribution : finaliser l’accès sécurisé Uneed avant
  la soumission gratuite autorisée, sans nouvelle promotion Bluesky cette semaine.

## Dépannage OpenClaw — livraison du 07/10/2026

- **Une amélioration** : aide sur `/openclaw/#depannage`, reliée depuis le haut
  de page. Trois cas : passerelle arrêtée, tableau de bord inaccessible depuis
  un VPS, refus d’authentification ou appairage. Les instructions distinguent
  installation classique et Docker, ordinateur et serveur. Pas d’ouverture de
  port public, de désactivation de sécurité, de suppression de données ni
  d’approbation aveugle ; consignes de masquage des secrets avant toute aide.
- Sources officielles OpenClaw (diagnostic, Docker, accès distant) et Docker
  Compose (état et journaux) consultées le 07/10. Les services cités correspondent
  au Compose du kit ; aucun kit ni script d’installation modifié.
- Tests : **3 nouveaux tests** échouent avant ajout puis passent ; suite complète
  **22 tests OK**. Les 3 nouveaux tests passent aussi sur le HTML public après
  décodage de la protection e-mail Cloudflare ; section publiée identique.
- Chrome sans JavaScript : ancre, FAQ au clavier et styles vérifiés localement
  à **1440, 1024, 430, 390, 375 et 360 px**, puis en production à **1440, 390 et
  360 px**. Aucun débordement horizontal détecté, FAQ ouvertes comprises.
  Ceci valide la page, pas une installation réelle d’OpenClaw ou de Docker.
- Déploiement avec `python3 outils/deployer_openclaw.py` depuis le clone cron
  `~/.hermes/workspaces/hub-openclaw-20261003`, hors Bureau. Le conflit préexistant
  de l’autre clone dans `data/stats.json` est laissé intact. Sauvegarde privée
  préalable et absence de divergence production/Git vérifiées ; **35 fichiers
  relus via FTP et identiques aux sources** après envoi. Les deux ZIP sont
  intègres et inchangés octet pour octet (dates/modes restaurés avant régénération).
- Santé finale via curl : les quatre pages et les deux ZIP demandés répondent
  **HTTP 200** ; sitemap et clé IndexNow aussi. Une lecture urllib sans en-tête
  particulier a reçu 403 ; vérification reprise avec curl et Chrome, sans
  désactiver TLS ni changer les règles de sécurité du site.
- Sitemap actualisé pour OpenClaw uniquement. **IndexNow HTTP 200** pour
  `/openclaw/` : notification acceptée, pas preuve d’indexation.
- **Aucune distribution supplémentaire** : journal du 07/10 relu après mise à
  jour Git ; les accès/permissions bloquants y sont déjà documentés. Bluesky
  reste exclu cette semaine après le post du 05/10. Prochaine priorité : accès
  sécurisé Uneed pour la soumission gratuite autorisée, sans nouveau contact
  ni répétition promotionnelle en attendant.

## Parcours de consultation des kits — livraison du 08/10/2026

- **Une amélioration** : le bouton « Parcourir les fichiers » des pages
  `/openclaw/` et `/hermes/` mène désormais à leur catalogue expliqué
  (`#fichiers`), plutôt qu’à un index Apache sans contexte. Ordre de lecture
  indiqué (README puis GUIDE avant les scripts), accès sans compte ni ZIP et
  rappel de ne pas exposer les clés API. Le fichier `config-exemple.yaml`
  manquant du catalogue Hermes est maintenant lié : les **8 fichiers OpenClaw**
  et les **5 fichiers Hermes** sont tous accessibles avec une description.
  Aucun ajout dans les archives, aucune commande ni configuration de kit modifiée.
- Les **3 nouveaux tests** de `tests/test_hub_fichiers.py` reproduisent les
  manques avant correction ; suite complète **31 tests OK** après correction.
  Catalogue exhaustif comparé aux dossiers réels, liens locaux valides, ancres
  uniques et section nommée pour les technologies d’assistance. Les 4 scripts
  shell passent `bash -n` ; cela ne teste pas une installation des logiciels.
- Chrome sans JavaScript : accès au catalogue au clavier, styles et absence de
  débordement vérifiés sur les deux pages à **1440, 1024, 430, 390, 375 et 360 px**
  en local, puis à **1440, 390 et 360 px** en production. L’ancre positionne le
  titre sous l’en-tête fixe ; captures mobiles conservées hors dépôt.
- Déploiement avec `python3 outils/deployer_openclaw.py` depuis le clone cron
  `~/.hermes/workspaces/hub-openclaw-20261003`, hors Bureau. Le clone partagé
  avec conflit préexistant reste intact. Sauvegarde privée préalable et absence
  de divergence production/Git vérifiées ; **35 fichiers relus via FTP** et
  identiques aux sources après envoi. FTPS essayé mais non pris en charge par
  ce serveur ; lecture reprise avec le protocole du déployeur existant.
  Les deux ZIP sont intègres et inchangés octet pour octet après restauration
  des dates/modes avant régénération.
- Santé finale : **HTTP 200** pour les six URL demandées. Les **21 URL** du
  contrôle étendu (pages, archives, fichiers des kits, sitemap et clé IndexNow)
  répondent 200 ; les fichiers non HTML sont identiques aux sources. Les deux
  liens ZIP effectivement utilisés par les boutons (`?v=2`) sont aussi relus,
  HTTP 200 et identiques. Catalogues et nouveaux boutons publics conformes aux
  sources. Sitemap actualisé sur les deux pages ; **IndexNow HTTP 200** pour
  `/openclaw/` et `/hermes/` : notification acceptée, pas indexation prouvée.
- **Aucune distribution supplémentaire** : le contrôle du 08/10 est déjà
  consigné dans `docs/distribution-textes.md` ; accès et permissions bloquants
  inchangés selon ce journal. Pas de répétition Bluesky après le post du 05/10,
  ni de nouveau contact. Prochaine priorité : disposer d’un accès sécurisé
  Uneed pour la soumission gratuite autorisée, avec indépendance explicite.

## Gratuité et budget sur l’accueil — livraison du 09/10/2026

- **Une amélioration** : distinguer le prix des kits des coûts d’usage dès
  l’accueil. Mention visible **avant les boutons** : kits et guides à 0 €,
  modèle IA et hébergement potentiellement payants. Lien direct vers le guide
  existant `#couts` ; FAQ gratuité et serveur rendues cohérentes. Retrait du
  tarif VPS approximatif et du rabais non vérifié, lien partenaire conservé
  et signalé, sans obligation. Aucun kit, script ou style modifié.
- Contenu recoupé avec le guide existant et les documentations officielles
  OpenClaw Getting started et Hermes Quickstart (choix du fournisseur), relues
  le 09/10. Aucune estimation de coût universelle ni installation réelle prétendue.
- Les **3 nouveaux tests** de `tests/test_hub_couts.py` échouent avant la
  correction, puis passent ; suite complète **42 tests OK**. Les 3 tests
  passent aussi sur les pages HTTPS téléchargées ; contenu `<main>` public
  de l’accueil strictement identique aux sources locales.
- Chrome sans JavaScript : mention avant les CTA, liens vers `#couts`, FAQ
  ouverte au clavier et absence de débordement horizontal vérifiés à
  **1440, 1024, 430, 390, 375 et 360 px** localement, puis à **1440, 390 et
  360 px** en production. Captures mobiles conservées hors dépôt.
- Déploiement avec `python3 outils/deployer_openclaw.py` depuis le clone cron
  `~/.hermes/workspaces/hub-openclaw-20261003`, hors Bureau. Le clone partagé
  avec conflit préexistant reste intact. Sauvegarde privée et comparaison
  production/Git avant envoi : aucune divergence ; **35 fichiers relus via
  FTP**, identiques aux sources après déploiement. Les dates et modes des
  fichiers des kits sont restaurés avant régénération : les deux ZIP restent
  intègres et identiques octet pour octet aux archives précédentes.
- Santé finale : **HTTP 200 pour les six URL demandées**, ainsi que pour le
  guide, le sitemap et la clé IndexNow. Sitemap actualisé pour l’accueil
  uniquement ; **IndexNow HTTP 200** pour `https://openclaw-france.fr/`.
  Notification acceptée, pas preuve d’indexation ni de hausse du trafic.
- **Aucune distribution supplémentaire** : contrôle du 09/10 déjà consigné
  dans `docs/distribution-textes.md`, avec accès et permissions bloquants.
  Pas de répétition Bluesky après la promotion du 05/10, ni de nouveau contact.
  Prochaine priorité sur le hub : vérifier les prérequis des kits face aux
  documentations officielles ; Uneed reste en attente d’un accès sécurisé.

## Prérequis Hermes visibles avant téléchargement — livraison du 12/10/2026

- **Une amélioration** : `/hermes/#prerequis`, avec un lien avant le bouton ZIP.
  Systèmes et outils nécessaires, distinction Bash/WSL2 et Windows natif, lien
  vers la méthode officielle Windows, dépendances système possibles sous Linux.
  Sources officielles installation et matrice des plateformes relues le 12/10.
- **CONTRADICTOIRE — Mac Intel** : le guide officiel d’installation le déclare
  non pris en charge, tandis que la matrice décrit encore CLI et bundles Intel
  conditionnels. La page montre cette réserve et signale les indications plus
  anciennes du kit, sans inventer une garantie ou interdire une méthode sur la
  base d’une seule source. Aucun script ni fichier des kits modifié ; aucune
  installation réelle sur ces plateformes prétendue.
- Les **3 nouveaux tests** reproduisent le manque avant ajout, puis passent ;
  suite complète **49 tests OK**. Les 3 passent aussi sur le HTML public et la
  section publiée est identique à la source. Chrome sans JavaScript : ancre et
  FAQ au clavier, styles et absence de débordement vérifiés à **1440, 1024,
  430, 390, 375 et 360 px** localement, puis **1440, 390 et 360 px** en production.
- Déploiement par `python3 outils/deployer_openclaw.py` depuis le clone cron
  hors Bureau `~/.hermes/workspaces/hub-openclaw-20261003` ; clone partagé en
  conflit laissé intact. Sauvegarde privée et comparaison production/Git avant
  envoi : aucune divergence. **35 fichiers relus via FTP**, identiques aux
  sources. Dates/modes des fichiers de kits restaurés avant régénération :
  les deux ZIP restent intègres et inchangés octet pour octet, y compris en HTTPS.
- Santé : **HTTP 200 pour les six URL demandées**, le sitemap et la clé.
  Sitemap actualisé pour Hermes uniquement ; **IndexNow HTTP 200** pour cette
  page. Notification acceptée, aucune indexation ni hausse de trafic prétendue.
- **Aucune distribution supplémentaire** : le post Bluesky de 06:43 UTC,
  consigné dans `docs/distribution-textes.md`, occupe déjà le quota du jour et
  celui de Bluesky cette semaine. Prochaine priorité : contrôler les prérequis
  OpenClaw ; suivre les retours du post existant sans republier.

## Prérequis OpenClaw — préparés le 13/10/2026, publication bloquée

- **Une amélioration préparée, non publiée** : `/openclaw/#prerequis`, avec
  accès avant le bouton ZIP et FAQ cohérente. Distinction entre script Bash
  macOS/Linux, Windows natif/WSL2 et Docker facultatif. Versions Node.js
  documentées ; les 6 Go cités par la doc Docker concernent la construction
  locale depuis les sources, pas un minimum universel à l’exécution.
  Réserve explicite sur les anciennes estimations mémoire du guide.
- Sources officielles `https://docs.openclaw.ai/install`, `/install/docker`
  et `/platforms/windows` relues le 13/10 via leurs versions `.md` (HTTP 200).
  Aucun script, fichier de kit ni style modifié ; aucune installation réelle
  d’OpenClaw ou Docker prétendue.
- Les **3 nouveaux tests** échouent avant ajout puis passent ; suite complète
  **52 tests OK**. Chrome sans JavaScript, à **1440, 1024, 430, 390, 375 et
  360 px** : ancre au clavier, trois FAQ ouvertes au clavier, styles,
  absence de débordement et accès au guide vérifiés **localement seulement**.
- **Incident OVH confirmé** : les six URL de santé répondent **HTTP 503**
  dès 14h35 CEST, encore à 14h44 ; la clé IndexNow répond également 503.
  Réponse identique sur l’origine HTTP directe, sans Cloudflare. L’API OVH
  rattache `communo.cluster131.hosting.ovh.net` au **filer 1593 / cluster131**,
  service toujours actif. Incident matériel officiel commencé à **10h53 UTC**,
  statut `identified` au contrôle :
  <https://web-cloud.status-ovhcloud.com/incidents/tv9r4xs5t6r3>.
  L’accueil du média `communaute-ia.fr` répond aussi 503.
- `python3 outils/deployer_openclaw.py` exécuté depuis le clone cron hors
  Bureau : **sortie 1, FTP `421 Home directory not available - aborting`**
  avant tout transfert. Aucun fichier distant changé, aucune sauvegarde FTP
  possible pendant cette panne. Les deux ZIP régénérés sont intègres et
  inchangés octet pour octet après restauration des dates/modes des sources.
  Les conflits préexistants du clone partagé restent intacts.
- Repli Cloudflare Pages examiné en lecture seule : les deux jetons disponibles
  retournent **403** sur le projet `openclaw-france`. Aucun DNS, droit, jeton,
  serveur ou hébergement modifié ; surtout ne pas basculer vers l’ancien site
  payant sans avoir publié et vérifié la version gratuite sur le repli.
- **IndexNow HTTP 200** pour `/openclaw/` à 12h44 UTC : notification acceptée
  uniquement. Cela ne prouve ni disponibilité, ni publication de la nouvelle
  section, ni indexation (la page publique et la clé restent en 503).
- **Aucune distribution** : site indisponible ; le contrôle des accès du jour
  figure déjà dans `docs/distribution-textes.md`, et Bluesky a été utilisé le
  12/10. Aucun nouveau contact ni publication de substitution.
- **À reprendre en priorité** : une fois OVH rétabli, sauvegarder et comparer
  les fichiers distants, déployer cette modification avant d’en ajouter une
  autre, puis relire la section publique, les ZIP et les six URL de santé.
  Refaire le ping IndexNow après publication effective. Preuves privées sous
  `~/.hermes/workspaces/crabe-growth-evidence/2026-10-13/hub-prerequis-openclaw/`.

## Prérequis OpenClaw — publiés le 14/10/2026 après reprise OVH

- **Une amélioration livrée** : publication de `/openclaw/#prerequis`, préparée
  le 13/10 mais bloquée par la panne OVH. Le lien avant téléchargement et la FAQ
  distinguent Bash macOS/Linux, Windows natif/WSL2 et Docker facultatif, avec
  versions Node.js, mémoire de construction et réserves sur les anciennes
  estimations du guide. Sources officielles installation, Docker et Windows
  relues le 14/10 ; date de consultation et sitemap actualisés. Aucun autre
  contenu du hub ni fichier de kit modifié ; aucune installation réelle prétendue.
- **Santé rétablie au contrôle** : les six URL demandées répondent HTTP 200
  avant et après publication. Ceci constate la disponibilité du hub, sans
  attribuer à cette mission la réparation de l’infrastructure OVH.
- Déploiement par `python3 outils/deployer_openclaw.py` depuis le clone cron
  hors Bureau `~/.hermes/workspaces/hub-openclaw-20261003`. Le clone partagé et
  ses conflits préexistants restent intacts. Sauvegarde privée des **35 fichiers**
  et comparaison à la version Git précédant la panne : aucune divergence.
  Après envoi, les **35 fichiers relus via FTP** sont identiques aux sources.
- Dates/modes des sources des kits restaurés avant régénération : les deux ZIP
  restent intègres et inchangés octet pour octet, vérifiés aussi en HTTPS sur les
  URL simples et celles des boutons (`?v=2`). Sitemap et clé IndexNow relus en
  HTTPS, HTTP 200 et contenu exact.
- Suite complète : **54 tests OK**. Les **3 tests des prérequis OpenClaw** passent
  aussi sur les ressources HTTPS publiques ; section publiée identique à la
  source. Les 4 scripts shell passent `bash -n`, sans exécution d’installation.
  Chrome sans JavaScript en production à **1440, 1024, 430, 390, 375 et 360 px** :
  ancre et trois FAQ utilisables au clavier, styles appliqués, aucun débordement
  horizontal, guide accessible en HTTP 200.
- **IndexNow HTTP 200** pour `/openclaw/` après publication effective :
  notification acceptée, pas preuve d’indexation ou de hausse du trafic.
- **Aucune distribution supplémentaire** : journal du 14/10 relu après
  synchronisation Git ; les accès et permissions bloquants y sont déjà consignés.
  Bluesky a été utilisé le 12/10 : pas de nouvelle promotion cette semaine.
  Prochaine priorité : aligner les indications anciennes du guide OpenClaw avec
  ces prérequis, en conservant la distinction entre documentation et installation
  réellement testée. Preuves privées :
  `~/.hermes/workspaces/crabe-growth-evidence/2026-10-14/hub-prerequis-openclaw/`.

## Prérequis dans le kit OpenClaw — livraison du 15/10/2026

- **Une amélioration livrée** : les prérequis du `GUIDE.md` et du `README.md`
  sont désormais cohérents avec `/openclaw/#prerequis`, y compris dans le ZIP.
  Bash/curl, Windows natif/WSL2, Node.js et Docker facultatif sont distingués ;
  la mémoire de construction ne devient pas une promesse de dimensionnement.
  Le README place ces vérifications avant les commandes de démarrage.
- Budget clarifié dans ces deux fichiers : modèle et hébergement potentiellement
  payants, plafond conseillé, pas de réutilisation automatique garantie d’un
  abonnement. Retrait des tarifs, rabais et minima RAM non vérifiés du bloc
  remplacé ; lien partenaire conservé et déclaré. Les sections d’installation,
  les scripts, le Compose et la configuration restent inchangés.
- Sources officielles relues le 15/10 : installation, Docker et Windows. Une
  extraction intermédiaire renvoyait des versions/mémoires divergentes : les
  réponses HTTPS directes `.md` et les fichiers du dépôt officiel GitHub ont
  été comparés, identiques pour installation/Docker (Node 24.16+ ou 26.1+ ;
  6 Go pour construire localement). Aucune installation réelle revendiquée.
- Tests : trois nouveaux contrôles de contenu échouent avant correction ;
  **82 tests OK** après correction, dont quatre nouveaux tests sur le kit.
  **7 tests OK sur les fichiers HTTPS publics**, intégrité/exhaustivité du ZIP
  et correspondance exacte avec ses sources. Les deux seules entrées modifiées
  dans le ZIP OpenClaw sont `GUIDE.md` et `README.md` ; ZIP Hermes inchangé.
  Les quatre scripts passent `bash -n`, sans exécuter d’installation.
- Chrome sans JavaScript : ancre et FAQ au clavier, styles appliqués et absence
  de débordement horizontal contrôlés localement puis en production à **1440,
  1024, 430, 390, 375 et 360 px**. Le guide téléchargé par le navigateur public
  correspond exactement à la source.
- Déploiement par `python3 outils/deployer_openclaw.py` depuis le clone cron
  hors Bureau `~/.hermes/workspaces/hub-openclaw-20261003`. Sauvegarde privée
  et comparaison des **35 fichiers** avant envoi : aucune divergence. Les
  **35 fichiers relus via FTP** après envoi correspondent tous aux sources.
  Aucun autre clone, moteur, donnée ni cron modifié.
- Santé : les **six URL demandées répondent HTTP 200**, avant et après envoi.
  Contrôle étendu : **18 URL en HTTP 200**, dont les fichiers du kit, sitemap,
  clé et les deux ZIP avec/sans `?v=2`. Section publiée et fichiers non HTML
  identiques aux sources. Sitemap actualisé pour OpenClaw uniquement.
  **IndexNow HTTP 200** pour la page et les deux fichiers Markdown : notification
  acceptée, sans prétendre à l’indexation ni à une hausse du trafic.
- **Aucune nouvelle distribution** : journal du 15/10 relu, accès bloquants
  déjà consignés ; promotion Bluesky du 12/10 excluante cette semaine. Son fil
  public est relu en HTTPS : URI/CID conformes, zéro réponse au contrôle.
  Prochaine priorité : aligner à son tour le guide téléchargeable Hermes sur
  les prérequis et réserves de sa page, sans inventer une compatibilité testée.
  Preuves privées :
  `~/.hermes/workspaces/crabe-growth-evidence/2026-10-15/hub-kit-openclaw/`.

## Prérequis dans le kit Hermes — livraison du 16/10/2026

- **Une amélioration livrée** : prérequis du `GUIDE.md` et du `README.md`
  alignés sur `/hermes/#prerequis`, en ligne et dans le ZIP. Lecture avant
  exécution, Bash/WSL2 versus PowerShell, outils requis, compilateur et
  bibliothèques système Linux (dont libatomic), contexte du modèle et budget.
  Les étapes suivantes et les scripts restent inchangés ; pas de nouvelle
  promesse de compatibilité, de mémoire minimale ou de tarif VPS.
- **CONTRADICTOIRE — Mac Intel** : les pages officielles installation et matrice
  divergent encore au contrôle HTTPS direct du 16/10. Le kit reprend cette
  réserve et précise que son message de script ne valide pas la machine.
  Installation, matrice et Quickstart officiels relus et archivés hors dépôt.
  Il s’agit de documentation, pas d’une installation réalisée sur chaque OS.
- Tests : les trois nouveaux contrôles de contenu ont reproduit les manques
  avant correction ; **103 tests OK** après correction, dont quatre nouveaux
  tests du kit. Première passe bloquée par le chemin temporaire macOS sous
  `/var` (lien symbolique), puis reprise avec `TMPDIR` dans le scratch Hermes
  et les dépendances déclarées du dépôt : aucun code moteur changé pour cela.
  **7 tests OK sur les ressources HTTPS publiques** ; ZIP intègre, exhaustif,
  identique aux sources. Seuls README/GUIDE changent dans le ZIP Hermes ;
  ZIP OpenClaw inchangé octet pour octet. Quatre scripts valides avec `bash -n`.
- Chrome sans JavaScript : ancre au clavier, FAQ visible, styles et absence de
  débordement vérifiés localement puis en production aux largeurs **1440, 1024,
  430, 390, 375 et 360 px**. Le guide public téléchargé est identique à la source.
- Bureau inaccessible au cron (`Resource deadlock avoided`) : déploiement par
  `python3 outils/deployer_openclaw.py` depuis le clone cron hors Bureau
  `~/.hermes/workspaces/hub-openclaw-20261003`. Sauvegarde des **35 fichiers**
  avant envoi, sans divergence production/Git ; **35 fichiers relus via FTP**
  après envoi, tous identiques aux sources. Aucun autre clone ou cron modifié.
- Santé : les **six URL demandées sont en HTTP 200**, avant et après envoi.
  Contrôle étendu : **15 URL en HTTP 200**, dont les fichiers Hermes, sitemap,
  clé IndexNow et ZIP avec/sans `?v=2`. Section publiée et fichiers non HTML
  conformes aux sources. Sitemap actualisé pour Hermes uniquement.
  **IndexNow HTTP 200** pour la page et les deux Markdown : notification
  acceptée, pas preuve d’indexation ou de croissance du trafic.
- **Aucune distribution supplémentaire** : contrôle du 16/10 déjà consigné
  dans `docs/distribution-textes.md`, avec accès bloquants ; le post du 12/10
  exclut une nouvelle promotion Bluesky cette semaine. Prochaine priorité :
  aligner le message Mac Intel du script avec la réserve documentaire, sans
  inventer une compatibilité testée. Preuves privées :
  `~/.hermes/workspaces/crabe-growth-evidence/2026-10-16/hub-kit-hermes/`.

## Réserve Mac Intel dans le script Hermes — livraison du 17/10/2026

- **Une amélioration livrée** : le script et son `--help` signalent maintenant
  explicitement la compatibilité Mac Intel non garantie, les sources officielles
  divergentes et leurs deux URL. Une architecture macOS inconnue ne se présente
  plus comme un Mac Intel. La réserve reste informative : aucun nouveau blocage,
  aucune option ajoutée, téléchargement et transmission des arguments inchangés.
- Installation et matrice officielles relues en HTTPS direct le 17/10 : divergence
  toujours présente. Aucune installation réelle sur Intel ou autre OS revendiquée.
  La page, le guide et le README portaient déjà cette réserve et restent inchangés.
- Tests : les trois nouveaux contrôles de message ont échoué avant correction ;
  **129 tests OK** après correction, dont six sur le wrapper avec OS, identité et
  téléchargement simulés. Options avec espaces, aide sans réseau, refus root,
  erreurs et chemins Apple Silicon/Linux contrôlés sans installer Hermes.
  Les **six tests passent aussi sur le script HTTPS public** ; `--help` exécuté
  directement, quatre scripts validés par `bash -n`.
- Bureau inaccessible au cron (`Resource deadlock avoided`) : déploiement avec
  `python3 outils/deployer_openclaw.py` depuis le clone hors Bureau
  `~/.hermes/workspaces/hub-openclaw-20261003`. Sauvegarde privée des **35 fichiers**,
  sans divergence initiale ; **35 fichiers relus via FTP**, identiques aux sources.
  Seule entrée modifiée du ZIP Hermes : `scripts/install.sh`. ZIP OpenClaw inchangé
  octet pour octet ; intégrité et contenu exhaustif des deux ZIP publics contrôlés.
- Santé : les **six URL demandées répondent HTTP 200**, avant et après envoi ;
  **neuf URL HTTP 200** au contrôle étendu, dont le script et les ZIP avec `?v=2`.
  Aucun HTML ni sitemap modifié : aucune notification IndexNow requise aujourd’hui.
- **Aucune distribution supplémentaire** : la relance JDH du matin, déjà inscrite
  dans `docs/distribution-textes.md`, occupe le quota du jour ; pas de répétition
  Bluesky après le post du 12/10. Prochaine priorité : vérifier les indications
  de coût encore présentes dans la FAQ Hermes, sans estimation universelle.
  Preuves privées :
  `~/.hermes/workspaces/crabe-growth-evidence/2026-10-17/hub-script-hermes/`.

## Budget Hermes sans promesse de coût universel — livraison du 18/10/2026

- **Une amélioration livrée** : distinction entre kit gratuit et coûts d’usage
  avant les boutons de `/hermes/`, reliée à la FAQ `#budget`. API, abonnement,
  modèle local, outils et hébergement sont distingués ; contrôle des tarifs,
  limite de dépense lorsque le fournisseur la permet et premier essai court.
  Retrait des « centimes par jour », du tarif VPS approximatif et du rabais
  non vérifié. Lien partenaire conservé, signalé et explicitement facultatif.
  Aucun kit, script, style ou contenu du média modifié.
- Source officielle Quickstart relue le 18/10, également en HTTPS direct
  **200**, ancre fournisseur confirmée. Pas de tarif universel, de gratuité
  du matériel ou de l’électricité, ni de compatibilité serveur garantie.
- Les **3 nouveaux tests** échouent avant correction, puis passent ; suite
  complète **137 tests OK**. Première passe bloquée par les chemins temporaires
  macOS sous `/var` ; reprise avec `TMPDIR` dans le scratch Hermes, sans modifier
  le moteur. Les **3 tests budget passent aussi sur le HTML HTTPS public**.
- Chrome sans JavaScript : mention avant les boutons, ancre budget et deux FAQ
  au clavier, navigation vers le guide des coûts et absence de débordement
  vérifiées localement puis en production à **1440, 1024, 430, 390, 375 et 360 px**.
  Sections publiées identiques aux sources ; aucune installation Hermes prétendue.
- Bureau inaccessible au cron (`Resource deadlock avoided`) : déploiement par
  `python3 outils/deployer_openclaw.py` depuis le clone hors Bureau
  `~/.hermes/workspaces/hub-openclaw-20261003`. Sauvegarde des **35 fichiers**
  sans divergence production/Git ; **35 fichiers relus via FTP**, tous identiques
  aux sources après envoi. Les deux ZIP sont intègres et inchangés octet pour octet,
  après restauration des dates et modes avant leur régénération.
- Santé : **six URL demandées en HTTP 200**, avant et après déploiement ;
  **11 URL en HTTP 200** au contrôle étendu, dont les ZIP avec `?v=2`, le guide,
  le sitemap et la clé. Sitemap actualisé pour Hermes uniquement ;
  **IndexNow HTTP 200** pour `/hermes/` : notification acceptée, pas indexation prouvée.
- **Aucune distribution supplémentaire** : contrôle du 18/10 relu dans le journal,
  accès bloquants déjà consignés ; pas de répétition Bluesky après le 12/10.
  Fil public de ce post relu aujourd’hui : URI/CID conformes, zéro réponse.
  Prochaine priorité : aligner l’explication des coûts dans le guide téléchargeable
  Hermes, notamment la formule « sans dépenser un centime » sur le modèle local.
  Preuves privées :
  `~/.hermes/workspaces/crabe-growth-evidence/2026-10-18/hub-budget-hermes/`.

## Budget du kit Hermes — livraison du 19/10/2026

- **Une amélioration livrée** : le `GUIDE.md` téléchargeable distingue désormais
  kit gratuit, API, abonnement, outils, hébergement, matériel et électricité.
  Retrait des promesses « 100 % gratuite » et « sans dépenser un centime », ainsi
  que des minima RAM universels. Plafond conditionnel au fournisseur, distinction
  alerte/blocage, premier essai court et contrôle de facturation en plus de `/usage`.
- Quickstart et page Providers officiels relus le 19/10 ; HTTPS 200 et ancres
  vérifiées. Aucun bloc de commandes, script, configuration, HTML ou sitemap
  modifié ; aucune installation réelle ni économie mesurée prétendue.
- Les **3 nouveaux tests** reproduisent les manques avant correction et passent
  après correction, également sur le GUIDE public. Suite complète : **147 tests OK**
  après correction du `TMPDIR` macOS vers le scratch Hermes ; aucun moteur modifié.
  Intégrité et contenu exact des deux archives vérifiés ; scripts validés par `bash -n`.
- Déploiement avec `python3 outils/deployer_openclaw.py` depuis le clone cron
  `~/.hermes/workspaces/hub-openclaw-20261003`, le Bureau étant illisible.
  Sauvegarde préalable de **35 fichiers**, sans divergence production/Git ;
  **35 fichiers relus via FTP**, identiques aux sources après envoi. Seuls
  `dl/kit-hermes/GUIDE.md` et son ZIP changent ; seul le GUIDE change à l’intérieur
  du ZIP. Archive OpenClaw inchangée octet pour octet, dates/modes restaurés.
- Santé : **les six URL demandées en HTTP 200** avant et après ; **10 URL en 200**
  au contrôle final étendu, dont le GUIDE, les ZIP avec `?v=2` et la clé IndexNow.
  GUIDE et archives publics identiques aux sources. **IndexNow HTTP 200** pour
  l’URL du GUIDE Markdown modifié ; notification acceptée, pas indexation prouvée.
- **Aucune distribution supplémentaire** : la proposition BDM de ce matin occupe
  déjà le quota quotidien selon `docs/distribution-textes.md`, relu après sync Git.
  Prochaine priorité : vérifier et corriger les promesses de confidentialité du
  guide (« rien ne sort du tout »), en distinguant modèle local et outils connectés.
  Preuves privées :
  `~/.hermes/workspaces/crabe-growth-evidence/2026-10-19/hub-kit-hermes-budget/`.

## Confidentialité du kit Hermes — livraison du 20/10/2026

- **Une amélioration livrée** : le `GUIDE.md` retire les promesses « rien ne sort
  du tout » et « tout reste chez vous ». Il distingue stockage local, contexte
  envoyé au modèle, outils/services connectés, modèles auxiliaires et fournisseurs
  de secours. Une checklist précède la première session : destinations, outils,
  fichier sans secrets et contrôle réseau indépendant si le hors-ligne est exigé.
- FAQ, Providers, Tools et Configuration officiels relus le 20/10 : HTTPS 200
  et ancres vérifiées. La mention de non-télémétrie est attribuée à la documentation,
  pas transformée en garantie de confinement. Aucun audit réseau ni installation
  réelle prétendu ; aucun bloc de commandes, script, configuration, HTML ou sitemap
  modifié.
- Les **3 nouveaux tests** échouent avant correction puis passent ; suite complète
  **168 tests OK** avec `TMPDIR` fixé au scratch Hermes. Les 3 nouveaux contrôles
  passent aussi sur le GUIDE téléchargé en HTTPS. ZIP intègres et exacts ; seuls
  le GUIDE et son ZIP changent, et seul `GUIDE.md` change à l’intérieur de l’archive.
  Les 4 scripts shell passent `bash -n` ; cela ne valide pas leur installation.
- Déploiement avec `python3 outils/deployer_openclaw.py` depuis le clone cron
  `~/.hermes/workspaces/hub-openclaw-20261003`, le Bureau étant toujours illisible.
  Sauvegarde préalable de **35 fichiers**, sans divergence production/Git ;
  **35 fichiers relus via FTP**, tous identiques aux sources après envoi.
  Dates/modes restaurés avant régénération : ZIP OpenClaw inchangé octet pour octet.
- Santé : **les six URL demandées en HTTP 200** avant et après publication ;
  **10 URL en HTTP 200** au contrôle final étendu. GUIDE et archives publics,
  y compris les téléchargements `?v=2`, identiques aux sources. **IndexNow HTTP 200**
  pour l’URL du GUIDE Markdown : notification acceptée, pas indexation prouvée.
- **Aucune distribution supplémentaire** : le post Bluesky RSS de ce matin occupe
  déjà le quota quotidien et hebdomadaire de cette plateforme, selon le journal
  `docs/distribution-textes.md` resynchronisé. Prochaine priorité : harmoniser les
  précautions de confidentialité dans le README du kit Hermes.
  Preuves privées :
  `~/.hermes/workspaces/crabe-growth-evidence/2026-10-20/hub-kit-hermes-confidentialite/`.

## Confidentialité page et README Hermes — livraison du 21/10/2026

- Suite du GUIDE corrigé : cinq repères natifs sur `/hermes/#confidentialite`, lien avant téléchargement, README harmonisé et ZIP correspondant. **Une seule intégration** (`2471c09`) ; les scripts, le GUIDE et l'archive OpenClaw sont inchangés.
- **174 tests Python + 4 Node**, rouge/vert et build isolé rejoués ; 2 920 sorties du média identiques. ZIP reproduit indépendamment, seul le membre README change. Navigation locale et publique sans JavaScript à 360/390/1 440 px vérifiée.
- Trois fichiers publiés par **SFTP ciblé**, sauvegarde/comparaison préalable et relecture exacte. Run média `39572663369` réussi, sauvegarde `875cc2a` ; il ne remplace pas le transfert du hub. Après cloud : **15 URL HTTPS en 200**, six contrats publics réussis, README/ZIP exacts et section HTML exacte. Les seules normalisations de comparaison portent sur le lien support obfusqué par Cloudflare.
- [Contrat, provenance, limites et preuves](hub-hermes-confidentialite.md). Aucun audit réseau ni test d'installation multi-OS, aucune campagne ou progression d'audience revendiqués. Le lot préparatoire HTML/README du 21/10 est désormais intégré, ne pas le rejouer comme nouveau chantier.

## Sitemap sans redirections — livraison du 21/10/2026 (mission quotidienne)

- **Une amélioration SEO** : les trois entrées `/temoignages/`,
  `/mentions-legales/` et `/politique-de-confidentialite/` visent désormais
  leurs URL finales. Les anciennes URL du sitemap répondaient **301** ; les
  nouvelles répondent directement **200**. La page témoignages déclarait déjà
  cette canonical. Aucun HTML, kit, script, style ni contenu du média modifié.
- `lastmod` de Hermes corrigé du 18 au **21/10/2026**, date de la livraison
  confidentialité déjà intégrée (`2471c09`). Les autres dates sont conservées :
  une correction d’adresse du sitemap ne devient pas une modification éditoriale.
- Trois tests reproduisent les défauts avant correction, puis passent :
  inventaire exhaustif et unique des pages, cohérence avec les canonicals
  existantes, dates non antérieures aux contrôles documentaires affichés.
  Suite complète **182 tests OK** ; les **3 nouveaux tests** passent aussi sur
  les réponses HTTPS publiques. Les **9 URL du sitemap** sont en 200 sans suivi
  de redirection ; il ne s’agit pas d’une preuve de leur indexation.
- Dépôt du Bureau illisible (`Resource deadlock avoided`) : déploiement avec
  `python3 outils/deployer_openclaw.py` depuis le clone cron hors Bureau
  `~/.hermes/workspaces/hub-openclaw-20261003`, après synchronisation Git.
  Sauvegarde privée des **35 fichiers**, tous identiques à Git avant envoi ;
  **35 fichiers relus via FTP**, tous identiques aux sources après envoi.
  **Seul `sitemap.xml` diffère de la sauvegarde**. Dates/modes des fichiers de
  kits restaurés avant régénération : les ZIP restent inchangés octet pour octet.
- Santé : **six URL demandées en HTTP 200** avant et après ; contrôle étendu
  **15 URL en HTTP 200**, dont le sitemap, la clé et les ZIP avec/sans `?v=2`.
  Sitemap et archives publics identiques aux sources. **IndexNow HTTP 200**
  pour les trois URL finales et Hermes : notification acceptée, pas indexation
  ni gain de trafic démontrés. Aucun rendu HTML changé, pas de contrôle visuel requis.
- **Aucune distribution supplémentaire** : journal du 21/10 relu, accès bloquants
  déjà consignés ; le post Bluesky du 20/10 exclut cette plateforme cette semaine.
  Prochaine priorité : compléter les canonicals absentes des deux pages légales,
  sans modifier leur texte. Preuves privées :
  `~/.hermes/workspaces/crabe-growth-evidence/2026-10-21/hub-sitemap/`.

## Métadonnées des pages légales — livraison du 22/10/2026

- **Une amélioration SEO** : `/mentions-legales/` et
  `/politique-de-confidentialite/` ont chacune une canonical HTTPS unique,
  cohérente avec le sitemap et `og:url`. Leurs descriptions de recherche et
  de partage décrivent la page, sans les anciennes promesses « prêt en 24h »
  et « Pack Tout-Inclus (Installation PRO) ». Images Open Graph absolues et
  images Twitter ajoutées ; titres conservés, sitemap daté sur ces deux URL.
- **Périmètre strict** : les deux corps HTML restent identiques octet pour
  octet à la production précédente. Aucun texte juridique, style, script,
  kit ou contenu du média modifié. Ceci ne valide pas la conformité juridique
  du contenu : la politique comporte encore des références au parcours payant
  et à Qonto, à auditer séparément avant toute réécriture.
- Trois nouveaux tests reproduisent les défauts avant correction puis passent.
  **33 tests hub OK**, **6 tests sur les réponses HTTPS publiques OK** ; les
  neuf pages du sitemap ont maintenant une canonical unique correspondante.
  Les deux en-têtes HTML publics correspondent exactement aux sources.
- **Limite de la suite globale** : 186 tests exécutés, avec **6 erreurs** de
  construction du média dues à une identité de brève dupliquée
  (`amazon-investit-16-milliards-d-euros-en-allemagne-dans-le-cloud-et-l-i-ad21a5`).
  Reproduction sur un worktree propre du commit initial `04ed0c5` : 183 tests,
  **les mêmes 6 erreurs**, sans notre modification. Aucun moteur ni donnée
  corrigé dans cette mission. Un premier essai avait aussi buté sur `/var` :
  reprise avec `TMPDIR` dans le scratch Hermes, journaux séparés conservés.
- Bureau inaccessible au cron (`Resource deadlock avoided`) : déploiement par
  `python3 outils/deployer_openclaw.py` depuis le clone cron hors Bureau
  `~/.hermes/workspaces/hub-openclaw-20261003`, après synchronisation Git.
  Sauvegarde des **35 fichiers**, sans divergence production/Git ; **35 fichiers
  relus via FTP**, tous identiques aux sources après envoi. Seuls les deux HTML
  et le sitemap diffèrent de la sauvegarde. Dates/modes des sources restaurés
  avant régénération : les deux ZIP restent intègres et inchangés octet pour octet.
- Santé : **six URL demandées en HTTP 200** avant et après ; contrôle étendu
  **16 URL en 200**, sans suivi de redirection. Sitemap, image, clé et ZIP
  avec/sans `?v=2` identiques aux sources. **IndexNow HTTP 200** pour les deux
  pages légales : notification acceptée, aucune indexation ni croissance mesurée.
- **Aucune distribution supplémentaire** : contrôle du 22/10 déjà consigné
  dans `docs/distribution-textes.md` ; le post Bluesky du 20/10 exclut cette
  plateforme cette semaine. Aucun nouveau contact ni formulaire.
  Prochaine priorité sur le hub : auditer le texte de confidentialité au regard
  du parcours gratuit et des traitements réellement utilisés, sans inventer
  de garanties. Preuves privées :
  `~/.hermes/workspaces/crabe-growth-evidence/2026-10-22/hub-metadata-legales/`.

## Pages légales sans dépendances de présentation tierces — livraison du 23/10/2026

- **Une amélioration** : retrait du script Tailwind CDN, de la feuille Font
  Awesome inutilisée et de Google Fonts sur `/mentions-legales/` et
  `/politique-de-confidentialite/`. Les styles intégrés existants et une police
  système assurent la présentation. Aucun chargement de ces fournisseurs lors
  de la lecture ; aucune mesure de gain de vitesse ou de trafic extrapolée.
- Les deux corps HTML sont **inchangés octet pour octet**. Métadonnées SEO
  conservées ; sitemap daté sur ces deux URL seulement. Aucun kit, script
  d’installation, fichier serveur ou contenu du média modifié.
- Deux tests de régression échouent avant correction puis passent ; **35 tests
  hub OK**, **196 tests de la suite complète OK**. Chrome avec et sans JavaScript :
  **24 contrôles locaux** (1440, 1024, 430, 390, 375 et 360 px) et **12 publics**
  (1440, 390 et 360 px). Aucun appel tiers observé avant navigation ; styles,
  absence de texte débordant et retour accueil au clavier vérifiés.
- Bureau inaccessible au cron (`Resource deadlock avoided`, dépôt Git illisible) :
  publication par `python3 outils/deployer_openclaw.py` depuis le clone synchronisé
  `~/.hermes/workspaces/hub-openclaw-20261003`. Sauvegarde privée et comparaison
  des **35 fichiers** avant envoi : aucune divergence. Relecture FTP après envoi :
  **35 fichiers identiques aux sources** ; seuls les deux HTML et le sitemap
  diffèrent de la sauvegarde. Les deux ZIP restent intègres et inchangés.
- Santé : **six URL demandées en HTTP 200**, contrôle étendu **11 URL en 200**
  sans suivi de redirection. En-têtes HTML publics identiques aux sources ;
  sitemap, clé, icône et ZIP relus en HTTPS et identiques. **IndexNow HTTP 200**
  pour les deux pages : notification acceptée, aucune indexation démontrée.
- **Pas de nouvelle distribution** : journal synchronisé et relu ; le post
  Bluesky du 20/10 occupe le créneau de cette plateforme pour la semaine.
  Les derniers contrôles documentent les blocages des autres destinations ;
  cette mission ne prétend pas avoir revérifié leurs comptes ou les courriels.
- **Audit de fond restant, séparé de cette correction technique** : la politique
  décrit encore achat, paiement Qonto, livraison par email et cookies analytiques,
  alors que le parcours actuel livre les kits gratuitement sans compte. Les
  mentions légales citent encore Cloudflare Pages au lieu de l’origine OVH et
  posent des conditions de réutilisation à rapprocher de la licence du dépôt.
  Les durées de conservation, les éventuels dossiers de commandes historiques
  et les traitements de support doivent être vérifiés avant réécriture : aucune
  conformité juridique, absence totale de traitement ou suppression de données
  n’est affirmée par cette livraison. Prochaine priorité : établir ces traitements
  réels pour actualiser la politique sans effacer les obligations historiques.
- Preuves privées :
  `~/.hermes/workspaces/crabe-growth-evidence/2026-10-23/hub-legal-autonome/`.

## Vérification des archives téléchargées — livraison du 24/10/2026

- **Une amélioration** : les deux pages de kits proposent désormais
  `#verifier-zip`, accessible depuis leur introduction. Un manifeste public
  `/dl/SHA256SUMS.txt` permet de comparer le SHA-256 du ZIP téléchargé à celui
  de notre archive publiée. Commandes macOS, Linux et PowerShell, nom de fichier,
  comparaison insensible à la casse et conduite à tenir en cas d’écart expliqués.
  La limite est explicite : ce manifeste du même site n’est ni une signature,
  ni une garantie d’innocuité, ni une protection contre une compromission conjointe.
- Le déployeur régénère le manifeste après les ZIP, avant tout envoi ; il refuse
  un manifeste partiel si une archive manque. Aucun contenu des kits, script
  d’installation, style ou fichier serveur modifié. Les deux ZIP restent
  **inchangés octet pour octet** après restauration de leurs dates/modes sources.
  Sitemap actualisé sur les deux pages uniquement.
- Quatre nouveaux tests reproduisent les manques avant correction, puis passent.
  **39 tests hub OK** ; suite complète après synchronisation Git : **214 tests OK**.
  Quatre tests passent aussi sur les réponses HTTPS publiques. Les tests du
  déployeur emploient un FTP simulé ; la publication réelle a sa vérification
  indépendante ci-dessous. `shasum -a 256 -c SHA256SUMS.txt` valide les deux ZIP
  réellement téléchargés. Commandes GNU et PowerShell recoupées avec leurs
  documentations officielles, **pas exécutées sous Linux ou Windows**.
- Chrome avec et sans JavaScript : **24 contrôles locaux** aux largeurs 1440,
  1024, 430, 390, 375 et 360 px, puis **12 publics** à 1440, 390 et 360 px.
  Ancre, ouverture de la FAQ au clavier, styles, absence de débordement horizontal
  et navigation vers le manifeste vérifiés. Ceci ne teste aucune installation.
- Bureau illisible dans le cron (`Resource deadlock avoided`, Git inaccessible) :
  utilisation du clone synchronisé `~/.hermes/workspaces/hub-openclaw-20261003`.
  Sauvegarde privée des 35 fichiers et absence de divergence production/Git,
  recontrôlée avant `python3 outils/deployer_openclaw.py`. Après publication,
  **36 fichiers relus via FTP**, tous identiques aux sources. Seuls le nouveau
  manifeste, les deux pages et le sitemap diffèrent de la sauvegarde.
- Santé : les **six URL demandées répondent HTTP 200**, contrôle étendu de
  **11 URL en 200**, sans suivre de redirection ; ZIP avec et sans `?v=2`,
  manifeste, sitemap et clé relus en HTTPS. **IndexNow HTTP 200** pour les deux
  pages : notification acceptée, aucune indexation ni hausse de trafic démontrée.
- **Aucune distribution supplémentaire** : journal resynchronisé, la demande
  NewslettersBox du 24/10 consomme déjà le quota quotidien et la promotion
  Bluesky du 20/10 exclut cette plateforme pour la semaine. Aucun nouveau contact.
  Prochaine priorité : clarifier les coûts et les conditions du lien partenaire
  sur la page OpenClaw, dont les anciennes promesses tarifaires restent à vérifier.
- Preuves privées :
  `~/.hermes/workspaces/crabe-growth-evidence/2026-10-24/hub-integrite/`.

## Budget et lien partenaire OpenClaw — livraison du 25/10/2026

- **Une amélioration** : `/openclaw/#budget` distingue le kit gratuit des coûts
  du modèle IA et de l’hébergement. Mention avant les boutons de téléchargement,
  machine compatible ou VPS facultatif, ressources à vérifier, limite de dépense,
  paiement initial, engagement, renouvellement, taxes et options à comparer.
  Les anciens prix approximatifs, rabais affirmés, absence de surcoût garantie et
  compatibilité universelle des hébergeurs sont retirés de cette page.
- Lien Hostinger conservé exactement, avec `sponsored noopener`, signalé comme
  partenaire et facultatif. Aucune remise ni recette effective affirmée ; aucun
  achat nécessaire pour accéder au kit. Guide de budget existant et pages
  officielles OpenClaw Getting started / Hostinger VPS consultés le 25/10.
  Aucun tarif recopié, compte créé, achat ou installation réelle effectué.
- Trois nouveaux tests échouent avant correction puis passent : **46 tests hub
  OK**, **226 tests de la suite complète OK**, **3 tests sur le HTML public OK**.
  Chrome avec et sans JavaScript : **12 contrôles locaux** à 1440, 1024, 430,
  390, 375 et 360 px ; **6 publics** à 1440, 390 et 360 px. Mention avant les
  boutons, ancres au clavier, liens, styles et absence de débordement vérifiés.
  La sonde navigateur a été corrigée pour contrôler le fond en dégradé et
  attendre la fin du défilement natif sans timers JavaScript ; aucun style du
  site n’a été modifié pour faire passer la recette.
- Bureau illisible dans le cron (`Resource deadlock avoided`, Git inaccessible) :
  déploiement par `python3 outils/deployer_openclaw.py` depuis le clone synchronisé
  `~/.hermes/workspaces/hub-openclaw-20261003`. Sauvegarde privée et absence de
  divergence production/Git, puis recontrôle avant envoi ; **36 fichiers relus
  via FTP**, identiques aux sources. Seuls OpenClaw et le sitemap ont changé.
  Dates/modes des sources restaurés avant régénération : ZIP et manifeste
  SHA-256 inchangés octet pour octet, également relus en HTTPS.
- Santé : **les six URL demandées en HTTP 200**, contrôle étendu de **12 URL en
  200**, sans suivre de redirection. Introduction et section budget publiques
  identiques aux sources. **IndexNow HTTP 200** pour `/openclaw/` ; notification
  acceptée, pas preuve d’indexation ni de croissance.
- **Aucune nouvelle distribution** : journal du 25/10 relu après synchronisation ;
  le post Bluesky du 20/10 ferme cette plateforme pour la semaine, les autres
  accès et permissions restent bloquants selon ce contrôle déjà consigné. Aucun
  nouvel audit de boîte mail prétendu, aucun recontact NewslettersBox du 24/10.
  Prochaine priorité : rapprocher les promesses de sécurité et de sauvegarde
  de la page OpenClaw du comportement réel des scripts, sans garantie absolue.
- Preuves privées :
  `~/.hermes/workspaces/crabe-growth-evidence/2026-10-25/hub-budget-openclaw/`.

## Sécurité et sauvegardes OpenClaw — livraison du 26/10/2026

- **Une amélioration** : `/openclaw/#securite-sauvegardes`, liée avant les boutons,
  aligne les promesses de la page sur les scripts fournis. Plus de sécurité garantie,
  de HTTPS automatique ou de sauvegarde prétendument programmée à l’installation.
  Distinction entre installation, réglages, lancement d’une sauvegarde, planification,
  rétention, vérification d’archive, copie externe chiffrée et essai de restauration.
- Scripts relus et documentation officielle sécurité/sauvegardes consultée le 26/10.
  Aucun script ni kit modifié, aucune installation ou restauration réelle prétendue.
  Trois nouveaux tests échouent avant correction puis passent : **49 tests hub OK**,
  **233 tests de la suite complète OK**, **3 tests sur le HTML public OK**.
- Chrome avec et sans JavaScript : **12 contrôles locaux** (1440, 1024, 430, 390,
  375 et 360 px), puis **6 publics** (1440, 390 et 360 px). Ancre avant les boutons,
  trois FAQ au clavier, lien dépannage et absence de débordement horizontal vérifiés.
- Bureau illisible en cron (`Resource deadlock avoided`, dépôt Git inaccessible) :
  déploiement par `python3 outils/deployer_openclaw.py` depuis le clone synchronisé
  `~/.hermes/workspaces/hub-openclaw-20261003`. Clone partagé en conflit laissé intact.
  Sauvegarde privée et recontrôle avant envoi ; **36 fichiers relus via FTP**, tous
  identiques aux sources. Seuls la page OpenClaw et le sitemap ont changé.
  ZIP et manifeste inchangés octet pour octet, également vérifiés en HTTPS.
- Santé : **six URL demandées en HTTP 200**, contrôle étendu de **13 URL en 200**,
  sans suivre de redirection. Introduction et nouvelle section publiques identiques
  aux sources. **IndexNow HTTP 200** pour `/openclaw/` : notification acceptée,
  pas preuve d’indexation ni de croissance.
- **Aucune nouvelle distribution** : le journal synchronisé consigne déjà une
  proposition éditoriale ZDNET France le 26/10 à 09:34 UTC, occupant le quota du jour.
  Aucun second envoi ni post Bluesky. Prochaine priorité : tester une sauvegarde
  et une restauration en environnement isolé avant de renforcer les promesses du kit.
- Preuves privées :
  `~/.hermes/workspaces/crabe-growth-evidence/2026-10-26/hub-securite-openclaw/`.

## Portée de la gratuité — livraison du 28/10/2026

- **Une amélioration** : l’introduction de `/gratuit/` distingue désormais
  nos kits et guides offerts du modèle IA et de l’hébergement, potentiellement
  payants et non inclus. Lien direct vers le budget du guide existant, avant
  les boutons des kits. Aucun prix, rabais ou coût universel ajouté ; contenu
  cohérent avec ce guide. Aucun script, kit, style ou texte juridique modifié.
- Deux tests reproduisent le manque avant correction, puis passent ; **51 tests
  hub OK**, **247 tests de la suite complète OK** après synchronisation finale,
  **2 tests sur le HTML HTTPS public OK**. Chrome avec et sans JavaScript :
  **12 contrôles locaux** (1440, 1024, 430, 390, 375 et 360 px), puis **6 publics**
  (1440, 390 et 360 px). Mention visible avant les boutons, lien budget au clavier,
  arrivée sur la bonne ancre et absence de débordement horizontal vérifiés.
- Dépôt du Bureau inaccessible à Git en cron ; déploiement par
  `python3 outils/deployer_openclaw.py` depuis le clone synchronisé
  `~/.hermes/workspaces/hub-openclaw-20261003`. Clone partagé en conflits laissé
  intact. Sauvegarde privée et absence de divergence production/Git avant envoi ;
  **36 fichiers relus via FTP**, identiques aux sources. Seuls `/gratuit/` et le
  sitemap ont changé. ZIP et manifeste restent inchangés octet pour octet,
  également relus en HTTPS ; archives téléchargées intègres et SHA-256 conformes.
- Santé : les **six URL demandées en HTTP 200** ; contrôle étendu **10 URL en 200**,
  sans suivre de redirection. Nouveau paragraphe public identique à la source.
  **IndexNow HTTP 200** pour `/gratuit/` : notification acceptée, pas preuve
  d’indexation ni de croissance.
- **Aucune distribution par cette mission** : le recontrôle PDS juste avant
  publication a détecté le post OPML concurrent du 28/10 à 08:12 UTC
  (`3mywck423rtvm`), ensuite retrouvé dans le journal synchronisé. Le brouillon
  SHA-256 a été abandonné avant tout appel de création ; aucune réservation,
  aucun doublon. Ce post consomme le quota quotidien et le créneau Bluesky de
  la semaine. Les erreurs AppView HTTP 500 empêchent de confirmer les retours
  publics ; aucune absence de réponse ni visibilité publique n’est prétendue.
- Prochaine priorité : tester une sauvegarde et une restauration en environnement
  isolé avant de renforcer les promesses du kit. Preuves privées :
  `~/.hermes/workspaces/crabe-growth-evidence/2026-10-28/hub-gratuit-couts/`
  et `hub-distribution/` pour les contrôles anti-doublon.

## Dossiers et lancement des sauvegardes du kit — livraison du 28/10/2026

- **Une amélioration ciblée** : section 5 du `dl/kit-openclaw/GUIDE.md`, en
  lecture directe et dans le ZIP. L'ancien exemple cherchait systématiquement
  l'archive dans `sauvegardes/`, alors que le mode classique écrit par défaut
  dans `~/Backups/openclaw`. Il redirigeait aussi le journal vers un dossier
  potentiellement absent, ce qui empêche le shell de lancer le script.
- Le guide sépare maintenant les deux destinations, fixe explicitement
  `MODE=classique` ou `MODE=docker`, explique la priorité de `MODE=auto` et
  prépare le dossier privé du journal avant la planification. Commandes cron
  avec `/bin/bash`, chemins entre guillemets, contrôle du PATH, vérification
  manuelle puis après déclenchement, rétention des archives distincte de la
  rotation du journal. Aucune tâche cron n'a été créée ni modifiée par la mission.
- Script du kit et documentation officielle `cli/backup` / `install/backups`
  relus. **Aucun script d'installation ou de sauvegarde modifié.** L'essai
  shell utilise de vrais dossiers isolés avec espaces et des doubles explicites
  pour OpenClaw et Docker : aucune sauvegarde réelle, installation, restauration
  ou exécution nocturne n'est prétendue. Ces limites figurent dans le guide.
- **4 tests de régression** échouent avant correction, puis passent ; **254 tests
  de la suite complète OK**. Les 4 nouveaux tests passent aussi sur le kit
  téléchargé en HTTPS ; son guide est identique au fichier directement publié.
  Les scripts du kit passent `bash -n`. Le seul membre ZIP modifié est `GUIDE.md` ;
  le ZIP Hermes reste inchangé octet pour octet. Manifeste SHA-256 régénéré.
- Git inaccessible depuis le dépôt du Bureau en contexte cron : déploiement par
  `python3 outils/deployer_openclaw.py` depuis le clone synchronisé
  `~/.hermes/workspaces/hub-openclaw-20261003`. Clone partagé en conflits laissé
  intact. Sauvegarde privée et absence de divergence production/Git recontrôlée
  avant envoi ; **36 fichiers relus via FTP**, identiques aux sources. Seuls
  le guide OpenClaw, son ZIP et le manifeste ont changé ; aucun HTML ou style modifié.
- Santé : **les six URL demandées en HTTP 200**, contrôle étendu de **11 URL en
  200** sans redirections. Guide, manifeste, clé et deux ZIP avec/sans `?v=2`
  identiques aux sources ; archives téléchargées intègres. **IndexNow HTTP 200**
  pour l'URL du guide modifié : notification acceptée, pas preuve d'indexation.
- **Aucune distribution supplémentaire** : le journal synchronisé consigne déjà
  le post OPML du 28/10 (`3mywck423rtvm`) qui consomme le quota quotidien et le
  créneau Bluesky hebdomadaire. Aucun nouveau message ni contrôle AppView prétendu.
- Prochaine priorité : tester une sauvegarde et une restauration réelles dans
  un environnement isolé ; OpenClaw et Docker ne sont pas disponibles dans le
  PATH de cette mission. Preuves privées :
  `~/.hermes/workspaces/crabe-growth-evidence/2026-10-28/hub-backup-guide/`.

## Accueil : distinguer le kit de l’installation — livraison du 30/10/2026

- **Une amélioration** : accueil aligné sur les fichiers réellement fournis.
  Titre et accroche décrivent des guides, sans installation ou sécurité déjà acquise.
  Avant les boutons : le téléchargement ne configure pas la machine, avec accès
  direct à `/openclaw/#securite-sauvegardes`. Sauvegarde à lancer ou planifier,
  prérequis des deux agents liés dans la FAQ ; délai Hermes de quinze minutes
  retiré faute de mesure. Aucun tarif, script, kit, style ou texte juridique modifié.
- Scripts OpenClaw et documentation officielle sécurité / CLI backup relus.
  **3 tests de régression** échouent avant correction puis passent ; **266 tests
  de la suite complète OK**, et les **3 nouveaux tests OK sur le HTML public**.
  Le contenu `<main>` public est identique à la source locale.
- Chrome avec et sans JavaScript : **12 contrôles locaux** (1440, 1024, 430,
  390, 375 et 360 px), puis **6 publics** (1440, 390 et 360 px). Mention avant
  les boutons, FAQ ouverte au clavier, liens prérequis visibles, navigation
  clavier vers la section sécurité et absence de débordement horizontal vérifiés.
  Ces contrôles ne testent aucune installation ni restauration réelle.
- Dépôt du Bureau inaccessible à Git en cron : publication par
  `python3 outils/deployer_openclaw.py` depuis le clone synchronisé hors Bureau
  `~/.hermes/workspaces/hub-openclaw-20261003`. Clone partagé en conflits laissé
  intact. Sauvegarde privée et recontrôle avant envoi ; **36 fichiers relus via
  FTP**, tous identiques aux sources. Seuls l’accueil et le sitemap ont changé.
  Dates/modes restaurés avant régénération : ZIP et manifeste SHA-256 inchangés,
  également vérifiés en HTTPS ; archives téléchargées intègres.
- Santé : **les six URL demandées en HTTP 200**, contrôle étendu de **11 URL
  en 200** sans suivi de redirection. **IndexNow HTTP 200** pour l’accueil :
  notification acceptée, pas preuve d’indexation ni de croissance.
- **Aucune nouvelle distribution** : journal Git synchronisé relu, le post
  OPML du 28/10 (`3mywck423rtvm`) occupe déjà le créneau Bluesky hebdomadaire.
  Aucun nouveau contact, formulaire ou contrôle de boîte mail prétendu.
- Prochaine priorité : tester une sauvegarde et une restauration réelles dans
  un environnement isolé. Preuves privées :
  `~/.hermes/workspaces/crabe-growth-evidence/2026-10-30/hub-accueil-installation/`.

## Hermes : du téléchargement au premier essai — livraison du 02/11/2026

- **Une amélioration** : clarifier le parcours de `/hermes/#installation`.
  Avant les boutons, le téléchargement est distingué de la configuration de la
  machine. Trois étapes reliées : prérequis et installateur officiel, choix du
  fournisseur compatible, conversation sur un texte fictif avant les intégrations.
  Délai de quinze minutes, compatibilité universelle des fournisseurs et mentions
  génériques « testé » retirés de cette page ; descriptions SEO et partage alignées.
  Aucun script, kit, style, tarif ou texte juridique modifié.
- Script du kit et documentations officielles Installation / Quickstart relus
  en HTTPS (200). Le parcours reste un contrôle documentaire : aucune installation
  réelle d’Hermes sur une machine neuve prétendue.
- **3 tests de régression** échouent avant correction, puis passent ; **277 tests
  de la suite complète OK**, et les **3 nouveaux tests OK sur le HTML public**.
  En-tête HTML, bloc d’accueil et section installation publics identiques aux sources.
- Chrome avec et sans JavaScript : **12 contrôles locaux** (1440, 1024, 430,
  390, 375 et 360 px), puis **6 publics** (1440, 390 et 360 px). Mention avant
  les boutons, liens au clavier vers installation/prérequis/budget/dépannage,
  styles appliqués et absence de débordement horizontal vérifiés.
  Vérification complémentaire des trois cartes : retrait des cellules vides qui
  repoussaient les paragraphes dans la colonne étroite des numéros. Largeur utile
  du texte contrôlée à chaque format ; suite complète et parcours publics rejoués
  après cette correction, puis nouvelle notification IndexNow HTTP 200.
- Bureau inaccessible à Git et lecture FileProvider en erreur ; publication par
  `python3 outils/deployer_openclaw.py` depuis le clone synchronisé hors Bureau
  `~/.hermes/workspaces/hub-openclaw-20261003`. Clone partagé en conflits laissé
  intact. Sauvegarde privée et comparaison production/Git avant envoi, puis
  **36 fichiers relus via FTP**, tous identiques aux sources après déploiement.
  Seuls Hermes et le sitemap ont changé. Dates/modes restaurés avant régénération :
  les deux ZIP et le manifeste sont inchangés ; CRC et SHA-256 vérifiés en HTTPS.
- Santé : **les six URL demandées en HTTP 200**, ainsi que les quatre URL
  complémentaires contrôlées (manifeste, sitemap, clé, guide Hermes).
  **IndexNow HTTP 200** pour `/hermes/` : notification acceptée, pas indexation prouvée.
- **Aucune nouvelle distribution** : journal synchronisé relu, le post SHA-256
  du 02/11 (`3mzcujcddsa22`) occupe déjà le quota quotidien et le créneau Bluesky
  de la semaine. Aucun nouveau contact, formulaire ou contrôle de boîte mail.
- Prochaine action prévue : suivre les retours du post existant sans republier
  cette semaine. Preuves privées :
  `~/.hermes/workspaces/crabe-growth-evidence/2026-11-02/hub-hermes-installation/`.

## OpenClaw : du téléchargement au premier message — livraison du 03/11/2026

- **Une amélioration** : parcours `/openclaw/#installation` relié avant les boutons.
  Le ZIP est distingué de la configuration de la machine ; trois étapes séparent
  choix classique/Docker, fournisseur et secrets privés, première réponse du modèle
  avant les messageries. Délai approximatif retiré, rôle du script précisé et
  descriptions SEO/partage alignées. Cartes sans cellule vide : texte dans la bonne
  colonne. Aucun kit, script, style ou texte juridique modifié.
- Guide et script du kit relus ; premiers pas et installation Docker officiels
  consultés. Vérification documentaire, aucune installation réelle prétendue.
- **3 nouveaux tests** échouent avant correction puis passent ; **292 tests OK**
  dans la suite complète et **3 tests OK sur le HTML public**. En-tête, bloc
  d’accueil et section installation publics identiques aux sources.
- Chrome avec/sans JavaScript : **12 contrôles locaux** (1440, 1024, 430, 390,
  375, 360 px), **6 publics** (1440, 390, 360 px). Note avant les boutons,
  ancres installation/prérequis/budget/dépannage au clavier, styles, largeur des
  cartes et absence de débordement vérifiés. Le contrôle attend la fin du défilement
  au focus avant la touche Entrée, pour ne pas interrompre les ancres natives.
- Bureau inaccessible à Git, FileProvider en erreur ; clone partagé en conflits
  laissé intact. Publication par `python3 outils/deployer_openclaw.py` depuis
  `~/.hermes/workspaces/hub-openclaw-20261003`, synchronisé avant modification.
  Sauvegarde privée et absence de divergence production/Git avant envoi ;
  **36 fichiers relus via FTP**, identiques aux sources après déploiement.
  Seuls OpenClaw et le sitemap ont changé ; dates/modes des sources restaurés
  avant régénération, ZIP et manifeste inchangés. CRC et SHA-256 vérifiés en HTTPS.
- Santé : **six URL demandées en HTTP 200**, ainsi que manifeste, sitemap, clé
  IndexNow et guide OpenClaw. **IndexNow HTTP 200** pour `/openclaw/` : notification
  acceptée, sans preuve d’indexation ni de croissance du trafic.
- **Aucune distribution supplémentaire** : journal du 03/11 relu, accès/permissions
  bloquants déjà consignés et promotion Bluesky du 02/11 excluante cette semaine.
  Aucun nouveau contact ni formulaire. Prochaine action : suivre les retours du
  post existant sans republier pendant la semaine du 02 au 08/11.
- Preuves privées :
  `~/.hermes/workspaces/crabe-growth-evidence/2026-11-03/hub-openclaw-installation/`.

## Lisibilité de la page gratuité — livraison du 04/11/2026

- **Une amélioration** : retrait de trois cellules HTML vides sur `/gratuit/`.
  Elles occupaient la colonne de contenu après le numéro CSS et repoussaient
  les paragraphes dans une colonne de **52 px**, sur mobile comme sur ordinateur.
  À 390 px, le texte dispose maintenant de **240 px** ; à 1440 px, de **710 px**.
  Aucun texte, lien, style, kit ou script changé ; sitemap actualisé pour cette page.
- Défaut reproduit sur le site public avant correction. Nouveau test de régression
  rouge sur les trois cartes, puis vert ; **301 tests OK** dans la suite complète.
  Le nouveau contrôle passe aussi sur les trois pages publiques contenant ces cartes.
- Chrome avec/sans JavaScript : **12 contrôles locaux** (1440, 1024, 430, 390,
  375, 360 px) et **6 publics** (1440, 390, 360 px). Largeur utile, alignement,
  absence de débordement et accès au kit Hermes au clavier vérifiés.
- Bureau inaccessible en cron ; clone partagé en conflits laissé intact.
  Déploiement par `python3 outils/deployer_openclaw.py` depuis le clone synchronisé
  `~/.hermes/workspaces/hub-openclaw-20261003`. Sauvegarde et comparaison préalable,
  puis **36 fichiers relus via FTP**, identiques aux sources. ZIP régénérés après
  restauration des dates/modes, inchangés ; CRC et SHA-256 vérifiés en HTTPS.
- **Six URL de santé en HTTP 200**, ainsi que manifeste, sitemap et clé.
  Contenu principal public identique à la source. **IndexNow HTTP 200** pour
  `/gratuit/` : notification acceptée, pas une preuve d’indexation ni de croissance.
- **Aucune nouvelle distribution** : créneau Bluesky hebdomadaire occupé par
  le post du 02/11 (`3mzcujcddsa22`). Fil public relu : zéro réponse au contrôle.
  Aucun envoi, formulaire ni relance. Prochaine priorité : contrôler le parcours
  mobile complet jusqu’au téléchargement des deux archives.
- Preuves privées :
  `~/.hermes/workspaces/crabe-growth-evidence/2026-11-04/hub-gratuit-lisibilite/`.

## Navigation mobile accessible — livraison du 07/11/2026

- **Une amélioration** : les liens de navigation ne disparaissent plus à 760 px
  et moins. Retour à la ligne natif, cibles de 44 px minimum, entête non fixe
  pour ne pas recouvrir le contenu. Aucun JavaScript ajouté. Défaut reproduit
  publiquement sur six pages ; le guide avait déjà sa propre navigation mobile.
  Feuille CSS versionnée sur les sept pages concernées et sitemap actualisé ;
  textes, liens de destination, scripts et kits inchangés.
- Trois tests de régression échouent avant correction, puis passent ; **304 tests
  OK** dans la suite complète. Chrome avec/sans JavaScript : **98 contrôles locaux**
  sur sept pages (1440, 1024, 760, 430, 390, 375, 360 px) et **42 publics**
  (1440, 390, 360 px). Liens visibles, absence de chevauchement et de débordement,
  hauteur tactile et focus clavier vérifiés. **Quatre parcours par environnement**
  vont de l’accueil au kit au clavier, puis téléchargent réellement le ZIP :
  OpenClaw et Hermes, avec/sans JavaScript. Aucune installation réelle prétendue.
- Bureau inaccessible à Git et FileProvider en erreur ; clone partagé en conflits
  laissé intact. Déploiement par `python3 outils/deployer_openclaw.py` depuis
  `~/.hermes/workspaces/hub-openclaw-20261003`, synchronisé avant modification.
  Sauvegarde et comparaison préalable ; **36 fichiers relus via FTP**, identiques
  aux sources. Dates/modes restaurés avant régénération : les deux ZIP et leur
  manifeste restent inchangés ; CRC et SHA-256 vérifiés sur les téléchargements.
- **Six URL de santé en HTTP 200** ; contrôle étendu de **13 URL en 200**.
  Navigation et CSS relues en HTTPS. **IndexNow HTTP 200** pour les sept pages :
  notification acceptée, pas preuve d’indexation ni de croissance du trafic.
- **Aucune nouvelle distribution** : post Bluesky du 02/11 (`3mzcujcddsa22`)
  déjà compté pour cette semaine ; fil public relu, zéro réponse au contrôle.
  Aucun message, formulaire ni relance. Prochaine priorité : contrôler les
  largeurs intermédiaires de tablette autour du seuil de navigation mobile.
- Preuves privées :
  `~/.hermes/workspaces/crabe-growth-evidence/2026-11-07/hub-navigation-mobile/`.

## Navigation tablette sans débordement de l’entête — livraison du 08/11/2026

- **Une amélioration** : étendre à 1000 px le retour à la ligne natif de
  l’entête, auparavant limité à 760 px. Défaut reproduit sur l’accueil public
  à **761, 768, 820 et 900 px** : marque et bouton de téléchargement sortaient
  du cadre de l’entête de hauteur fixe, même sans débordement horizontal.
  La marque et les liens restent désormais dans leur cadre ; cibles de 44 px
  minimum et entête non fixe sur tablette. Les règles du contenu et du pied
  restent au seuil mobile de 760 px. Aucun texte, script ou kit modifié.
- Deux nouveaux tests échouent avant correction puis passent ; **307 tests OK**
  dans la suite complète. Chrome avec et sans JavaScript : **154 contrôles
  locaux et 154 publics**, sur les sept pages utilisant la feuille commune,
  à 1440, 1024, 1001, 1000, 900, 820, 768, 761, 760, 390 et 360 px.
  Vérifications : marque et liens dans l’entête, aucun chevauchement ni
  débordement horizontal, hauteur tactile et focus clavier. **Huit parcours
  par environnement** depuis l’accueil jusqu’au téléchargement réel des ZIP
  (deux kits, 768/390 px, avec/sans JavaScript), archives identiques aux sources.
  Aucune installation de logiciel prétendue.
- Bureau toujours inaccessible (`Resource deadlock avoided`, Git non lisible) ;
  clone partagé en conflits laissé intact. Clone cron dédié synchronisé avant
  modification. Déploiement par `python3 outils/deployer_openclaw.py` depuis
  `~/.hermes/workspaces/hub-openclaw-20261003`, sauvegarde privée et comparaison
  préalable ; **36 fichiers relus via FTP**, identiques aux sources. Dates/modes
  des sources de kits restaurés : ZIP et manifeste inchangés octet pour octet.
- **Six URL de santé en HTTP 200** ; contrôle étendu de **13 URL en 200**,
  dont CSS, manifeste, sitemap et clé. Un délai dépassé curl sur `/cgv/` a
  nécessité une reprise ; contrôle final complet réussi. Entêtes HTML publics
  conformes ; ZIP intègres (CRC), SHA-256 et fichiers non HTML vérifiés.
  CSS versionnée et sitemap actualisé sur sept pages. **IndexNow HTTP 200**
  pour ces pages : notification acceptée, pas preuve d’indexation ni de croissance.
- **Aucune nouvelle distribution** : quota Bluesky hebdomadaire occupé par
  le post du 02/11 (`3mzcujcddsa22`). Fil public relu en HTTP 200 : zéro réponse.
  Aucun message, formulaire ni relance. Prochaine priorité : contrôler l’accès
  direct au contenu au clavier sur les pages principales.
- Preuves privées :
  `~/.hermes/workspaces/crabe-growth-evidence/2026-11-08/hub-navigation-tablette/`.

## Accès direct au contenu au clavier — livraison du 09/11/2026

- **Une amélioration** : lien « Aller au contenu » en première tabulation sur
  l’accueil, OpenClaw, Hermes, Gratuit, Témoignages et CGV. Le lien du guide
  existant est conservé. Les sept cibles `<main id="contenu">` reçoivent
  `tabindex="-1"` : Entrée transfère le focus au contenu, puis Tab atteint son
  premier lien sans reparcourir l’entête. Lien révélé au focus, marge de
  défilement sous l’entête fixe ; fonctionnement natif, sans JavaScript ajouté.
  Aucun texte éditorial, script d’installation ni fichier de kit modifié.
- Trois nouveaux tests échouent avant correction puis passent ; suite complète
  **317 tests OK**. Chrome avec et sans JavaScript : **42 parcours locaux et
  42 publics** sur sept pages à 1440, 768 et 360 px. Première tabulation,
  visibilité du lien, activation par Entrée, focus réel sur main, titre non
  masqué, tabulation suivante dans le contenu et absence de débordement vérifiés.
  Ces contrôles ne constituent pas un audit complet d’accessibilité.
- Bureau inaccessible (`Resource deadlock avoided`, Git non lisible) ; clone
  partagé en conflits laissé intact. Déploiement par
  `python3 outils/deployer_openclaw.py` depuis le clone dédié hors Bureau
  `~/.hermes/workspaces/hub-openclaw-20261003`, après sauvegarde privée et
  comparaison production/Git. Un délai FTP dépassé pendant la sauvegarde a
  nécessité une reprise avant toute écriture. **36 fichiers relus via FTP**,
  identiques aux sources après déploiement. Dates/modes des sources restaurés
  avant régénération : ZIP et manifeste inchangés octet pour octet.
- **Six URL de santé en HTTP 200** ; contrôle étendu de **13 URL en 200**,
  entêtes HTML publics conformes, ZIP intègres et inchangés, CSS et fichiers
  de contrôle identiques. CSS versionnée et sitemap actualisé sur sept pages.
  **IndexNow HTTP 200** pour ces sept URL : notification acceptée, pas preuve
  d’indexation ni de hausse du trafic.
- **Aucune distribution supplémentaire** : la démarche L’ADN du 09/11 à
  09:35:57 UTC, inscrite dans `docs/distribution-textes.md` après synchronisation,
  occupe déjà le quota du jour. Aucun post, message ou formulaire envoyé par
  cette mission. Prochaine priorité : partager le guide sur Bluesky avec un
  angle utile au prochain créneau autorisé, après nouveau contrôle anti-rejeu.
- Preuves privées :
  `~/.hermes/workspaces/crabe-growth-evidence/2026-11-09/hub-acces-clavier/`.

## Liens des kits explicites sur l’accueil — livraison du 10/11/2026

- **Une amélioration** : les quatre liens des cartes annoncent désormais leur
  destination sans dépendre du titre voisin : « Guide OpenClaw », « ZIP OpenClaw »,
  « Guide Hermes Agent » et « ZIP Hermes Agent ». Les libellés auparavant répétés
  « Voir le guide » / « .zip » deviennent distincts dans une liste de liens.
  Texte visible et nom accessible restent identiques, sans ajout de JavaScript
  ni de surcharge ARIA. URL, styles, scripts et fichiers des kits inchangés.
- Trois nouveaux tests échouent avant correction puis passent ; suite complète
  **324 tests OK**. Les trois nouveaux tests passent également sur le HTML public.
  Chromium headless : **six contrôles locaux et six publics**, à 1440, 768 et
  360 px, avec/sans JavaScript ; noms accessibles, tabulation, liens dans leurs
  cartes, hauteur tactile, styles et absence de débordement vérifiés.
  **Huit téléchargements par environnement** via Entrée : les deux ZIP sont
  identiques aux sources. Aucune installation réelle ni audit complet revendiqué.
- Plusieurs délais Chrome ont interrompu les premiers contrôles ; reprise avec
  Chromium headless isolé. Un contrôle public lancé avant le chargement CSS a
  échoué sur la hauteur ; la passe finale attend le chargement complet et réussit.
- Bureau inaccessible en cron (`Resource deadlock avoided`, Git non lisible) ;
  clone partagé en conflits laissé intact. Publication par
  `python3 outils/deployer_openclaw.py` depuis le clone synchronisé hors Bureau
  `~/.hermes/workspaces/hub-openclaw-20261003`. Sauvegarde privée et absence de
  divergence production/Git avant envoi ; **36 fichiers relus via FTP**, identiques
  aux sources après déploiement. Seuls accueil et sitemap changent. Dates/modes
  restaurés avant régénération : ZIP et manifeste inchangés octet pour octet.
- **Six URL de santé en HTTP 200**, plus manifeste, sitemap et clé. CRC et SHA-256
  des téléchargements HTTPS vérifiés. Sitemap actualisé pour l’accueil uniquement.
  **IndexNow HTTP 200** pour l’accueil : notification acceptée, sans preuve
  d’indexation ni de hausse de trafic.
- **Aucune distribution supplémentaire** : le post podcast du 10/11 à 10:24:30 UTC,
  inscrit dans `docs/distribution-textes.md`, occupe déjà le quota quotidien et
  celui de Bluesky jusqu’au 15/11 inclus. Aucun message, formulaire ni relance.
  Prochaine priorité : vérifier la lisibilité des blocs de commandes sur mobile.
- Preuves privées :
  `~/.hermes/workspaces/crabe-growth-evidence/2026-11-10/hub-liens-kits/`.

## Commandes de vérification lisibles sur mobile — livraison du 11/11/2026

- **Une amélioration** : les trois commandes SHA-256 des pages `/openclaw/#verifier-zip`
  et `/hermes/#verifier-zip` sont présentées dans des blocs distincts sous leur
  système (macOS, Linux, Windows PowerShell). Retour à la ligne natif sur petit
  écran, sans rognage, défilement horizontal du bloc ni césure ajoutée. Le texte
  exact des six commandes est inchangé ; aucun bouton de copie ni JavaScript ajouté.
- Trois nouveaux tests : deux échouent avant correction, celui qui protège les
  commandes exactes passe déjà. Après mise à jour du contrôle de version CSS,
  suite complète **334 tests OK** ; les trois nouveaux tests passent aussi sur
  les réponses HTTPS publiques. Aucun script ni contenu des kits modifié.
- Chromium headless avec et sans JavaScript : **16 contrôles locaux et 16 publics**
  sur les deux pages, à 1440, 768, 390 et 360 px. Accès à l’ancre et ouverture
  de la FAQ au clavier, styles chargés, texte entièrement contenu, sélection du
  texte identique à la commande, retour à la ligne PowerShell à 360 px et absence
  de débordement de page vérifiés. Aucune installation ni exécution des commandes
  de diagnostic revendiquée. Le premier contrôle navigateur utilisait un mauvais
  sélecteur de FAQ ; corrigé avant la passe complète, sans modifier le site pour le test.
- Bureau inaccessible en cron (`Resource deadlock avoided`, Git non lisible) ;
  clone partagé en conflits laissé intact. Déploiement avec
  `python3 outils/deployer_openclaw.py` depuis le clone dédié synchronisé hors Bureau
  `~/.hermes/workspaces/hub-openclaw-20261003`. Sauvegarde privée et absence de
  divergence production/Git avant envoi ; **36 fichiers relus via FTP**, identiques
  aux sources après publication. Dates/modes des fichiers de kits restaurés avant
  régénération : les deux ZIP et le manifeste restent inchangés octet pour octet.
- **Les six URL de santé répondent HTTP 200** ; contrôle étendu de **10 URL en 200**.
  Entêtes HTML publics conformes, section de vérification exacte après décodage
  de la protection e-mail Cloudflare (écart attendu constaté au premier contrôle),
  CSS, sitemap et manifeste identiques ; ZIP vérifiés par CRC et SHA-256.
  CSS versionnée et sitemap actualisé sur les deux pages seulement.
  **IndexNow HTTP 200** pour ces pages : notification acceptée, pas indexation prouvée.
- **Aucune distribution supplémentaire** : le journal distant relu confirme que
  le post Bluesky du 10/11 occupe le quota de la plateforme jusqu’au 15/11 inclus.
  Aucun nouveau contact, formulaire ni relance. Prochaine priorité : contrôler
  la lisibilité mobile des commandes longues dans les sections de dépannage.
- Preuves privées :
  `~/.hermes/workspaces/crabe-growth-evidence/2026-11-11/hub-commandes-integrite/`.

## Commandes de dépannage OpenClaw sur mobile — livraison du 12/11/2026

- **Une amélioration** : les six commandes de `/openclaw/#depannage` sont
  présentées dans des blocs distincts, avec retour à la ligne natif sur petit
  écran. Leur texte exact reste inchangé et sélectionnable sans caractère ajouté.
  Les fichiers, variables et adresses cités restent en ligne, pour les distinguer
  des commandes à lancer. Contextes local/Docker/VPS et avertissements préservés.
  Réutilisation du style existant ; aucun CSS, JavaScript, kit ou script modifié.
- Trois nouveaux tests : un échoue avant correction (blocs absents), les deux
  contrôles de préservation passent déjà. Après correction et restriction du
  test SHA-256 à sa propre section : **351 tests OK**. Les trois nouveaux tests
  passent aussi sur le HTML HTTPS public. Aucun diagnostic ni installation
  d’OpenClaw exécuté ou revendiqué : cette livraison porte sur la présentation.
- Chromium headless avec et sans JavaScript : **12 contrôles locaux et 12 publics**
  à 1440, 1024, 768, 430, 390 et 360 px. Ancre et ouverture des trois accordéons
  au clavier, styles, sélection exacte des six commandes, texte entièrement
  contenu et absence de débordement vérifiés. Les trois longues commandes se
  replient à 360 px. Le sélecteur initial du test navigateur ciblait plusieurs
  liens ; il a été limité au lien du héros avant la passe complète.
- Bureau inaccessible en cron (`Resource deadlock avoided`, Git non lisible) ;
  clone partagé en conflits laissé intact. Déploiement avec
  `python3 outils/deployer_openclaw.py` depuis le clone dédié synchronisé hors Bureau
  `~/.hermes/workspaces/hub-openclaw-20261003`. Sauvegarde privée et comparaison
  production/Git avant envoi ; **36 fichiers relus via FTP**, identiques aux sources
  après publication. Dates/modes restaurés avant régénération : ZIP et manifeste
  inchangés octet pour octet ; archives également vérifiées par CRC en HTTPS.
- **Les six URL de santé répondent HTTP 200** ; contrôle étendu de **10 URL en 200**.
  Section de dépannage publique exacte après décodage des liens e-mail Cloudflare.
  Sitemap actualisé pour OpenClaw uniquement ; **IndexNow HTTP 200** pour cette
  page (notification acceptée, pas preuve d’indexation ou de hausse de trafic).
- **Aucune nouvelle distribution** : journal synchronisé relu ; le post Bluesky
  du 10/11 exclut une nouvelle promotion sur la plateforme jusqu’au 15/11 inclus.
  Aucun contact, formulaire ou relance. Prochaine priorité : appliquer le même
  contrôle de lisibilité aux commandes de dépannage Hermes.
- Preuves privées :
  `~/.hermes/workspaces/crabe-growth-evidence/2026-11-12/hub-commandes-depannage/`.

## Commandes de dépannage Hermes sur mobile — livraison du 13/11/2026

- **Une amélioration** : les cinq commandes de `/hermes/#depannage` sont
  présentées en blocs distincts, avec choix explicite entre zsh et bash.
  Leur texte exact reste inchangé et sélectionnable. Chemins et variables
  restent en ligne ; avertissements, diagnostic et protection des secrets conservés.
  Style existant réutilisé ; aucun CSS, JavaScript ni fichier de kit modifié.
- Documentation officielle d’installation Nous Research relue le 13/11 ; date
  de consultation actualisée. Aucune installation ni commande de diagnostic exécutée.
- Trois nouveaux tests : celui des blocs échoue avant correction, les deux de
  préservation passent déjà. Après actualisation du test de date : **354 tests OK**,
  puis **355 tests OK après fusion des nouveaux commits distants**.
  Les trois nouveaux tests passent également sur le HTML HTTPS public.
- Chromium headless avec et sans JavaScript : **12 contrôles locaux et 12 publics**
  à 1440, 1024, 768, 430, 390 et 360 px. Accès au dépannage et ouverture des
  accordéons au clavier, styles, sélection exacte des commandes et absence de
  débordement vérifiés. Les commandes courtes tiennent dans les blocs mobiles.
- Bureau inaccessible en cron (`Resource deadlock avoided`, Git non lisible) ;
  clone partagé en conflits laissé intact. Déploiement avec
  `python3 outils/deployer_openclaw.py` depuis le clone dédié synchronisé hors Bureau
  `~/.hermes/workspaces/hub-openclaw-20261003`. Sauvegarde privée, comparaison
  production/Git et second contrôle avant envoi ; **36 fichiers relus via FTP**,
  identiques aux sources. Dates/modes des kits restaurés : ZIP et manifeste
  inchangés octet pour octet, archives HTTPS vérifiées par CRC et SHA-256.
- **Six URL de santé en HTTP 200**, contrôle étendu de **10 URL en 200**.
  Section publique exacte après décodage des liens e-mail Cloudflare. Sitemap
  actualisé pour Hermes uniquement ; **IndexNow HTTP 200** pour cette page
  (notification acceptée, aucune indexation ni hausse de trafic prétendue).
- **Aucune nouvelle distribution** : journal synchronisé relu ; le post Bluesky
  du 10/11 exclut une nouvelle promotion jusqu’au 15/11 inclus. Aucun contact,
  formulaire ni relance. Prochain contrôle : parcours et liens de téléchargement
  depuis le guide de démarrage.
- Preuves privées :
  `~/.hermes/workspaces/crabe-growth-evidence/2026-11-13/hub-commandes-hermes/`.

## Parcours de téléchargement depuis le guide — livraison du 14/11/2026

- **Une amélioration** : les deux cartes du guide de démarrage relient les
  prérequis avant le téléchargement et la vérification SHA-256 après celui-ci.
  Les boutons nomment le format et le kit : « ZIP OpenClaw gratuit » et
  « ZIP Hermes Agent gratuit ». URL de téléchargement et fichiers inchangés ;
  liens natifs sans JavaScript, aucun style ajouté ni installation prétendue.
  Date visible, Article.dateModified et sitemap actualisés pour le guide seul ;
  la date de consultation des sources officielles reste celle du 02/10.
- Trois nouveaux tests : les deux contrôles des liens échouent avant correction,
  celui des ancres existantes passe déjà. Après correction : **358 tests OK** ;
  les trois nouveaux tests passent aussi sur les réponses HTTPS publiques.
- Chromium headless avec/sans JavaScript : **12 contrôles locaux et 12 publics**
  à 1440, 1024, 768, 430, 390 et 360 px. Noms accessibles, focus, liens contenus
  dans les cartes, boutons de 48 px minimum et absence de débordement vérifiés.
  Par environnement : **16 parcours vers les ancres** au clavier et **8 vrais
  téléchargements**, aux largeurs 768/360 px, ZIP identiques aux sources.
  Le contrôle initial lisait la position avant la fin du défilement natif ;
  waitForFunction ne progressait pas sans JS. Reprise avec lecture de position
  depuis le pilote, sans modification du site pour satisfaire le test.
- Bureau inaccessible en cron (Git non lisible, Resource deadlock avoided).
  Déploiement avec `python3 outils/deployer_openclaw.py` depuis le clone dédié
  synchronisé hors Bureau `~/.hermes/workspaces/hub-openclaw-20261003`.
  Sauvegarde privée et double comparaison avant envoi ; **36 fichiers relus
  via FTP**, identiques aux sources. Dates/modes des kits restaurés avant
  régénération : ZIP et manifeste inchangés octet pour octet.
- **Six URL de santé en HTTP 200**, contrôle étendu de **11 URL en 200**.
  Entête et section des cartes publics identiques aux sources ; ZIP HTTPS
  vérifiés par CRC et SHA-256. **IndexNow HTTP 200** pour le guide : notification
  acceptée, aucune indexation ni hausse de trafic revendiquée.
- **Aucune nouvelle distribution** : journal synchronisé relu ; le post Bluesky
  du 10/11 exclut une nouvelle promotion jusqu’au 15/11 inclus. Aucun contact,
  formulaire ni relance. Prochain contrôle : actualité des sources officielles
  citées dans le guide de démarrage.
- Preuves privées :
  `~/.hermes/workspaces/crabe-growth-evidence/2026-11-14/hub-parcours-guide/`.

## Dépannage accessible depuis le premier essai — livraison du 16/11/2026

- **Une amélioration** : après les quatre étapes du guide de démarrage, un
  repère « L’installation bloque ? » mène directement au dépannage de chaque
  agent. Les liens nomment OpenClaw et Hermes Agent, avec les types de blocages
  traités ; rappel de ne pas supprimer configuration/sauvegardes ni exposer de
  secrets au support. Liens natifs, aucun JavaScript, style ou kit modifié.
  Date visible, Article.dateModified et sitemap actualisés pour le guide seul.
- Trois nouveaux tests : deux échouent avant ajout ; celui des cibles existantes
  passe déjà. Après correction : **367 tests OK**. Les trois nouveaux contrôles
  passent aussi sur les réponses HTTPS publiques. Aucun diagnostic de logiciel
  ni test d’installation réellement exécuté ou revendiqué.
- Chromium headless avec/sans JavaScript : **six contrôles locaux et six publics**
  à 1440, 768 et 360 px, soit **12 parcours clavier par environnement** vers les
  deux dépannages. Noms accessibles, focus, styles, titre de destination non
  masqué par l’entête et absence de débordement vérifiés. Le premier contrôle
  exigeait à tort un padding absent du style existant ; assertion corrigée après
  relecture du CSS, sans modifier le site pour satisfaire ce test.
- Bureau inaccessible en cron (Git non lisible, Resource deadlock avoided),
  clone partagé en conflits laissé intact. Déploiement avec
  `python3 outils/deployer_openclaw.py` depuis le clone dédié synchronisé hors
  Bureau `~/.hermes/workspaces/hub-openclaw-20261003`. Sauvegarde privée et
  comparaison avant envoi ; **36 fichiers relus via FTP**, identiques aux sources.
  Dates/modes des sources restaurés : ZIP et manifeste inchangés octet pour octet.
- **Six URL de santé en HTTP 200**, contrôle étendu de **11 URL en 200**.
  Entête et section modifiée publics identiques aux sources ; ZIP HTTPS vérifiés
  par CRC et SHA-256. **IndexNow HTTP 200** pour le guide : notification acceptée,
  aucune indexation ni hausse de trafic revendiquée.
- **Aucune distribution supplémentaire** : la démarche Alliancy du 16/11 à
  10:50:10 UTC est déjà inscrite dans `docs/distribution-textes.md` et consomme
  le quota quotidien. Aucun post, contact, formulaire ou relance par cette mission.
  Prochaine priorité : vérifier l’actualité des sources officielles du guide.
- Preuves privées :
  `~/.hermes/workspaces/crabe-growth-evidence/2026-11-16/hub-aide-guide/`.

## Permissions Hermes dans le guide — mission du 17/11, publiée le 18/11/2026

- **Une amélioration** : le guide explique que le mode `Blank Slate` de
  `hermes setup` conserve les opérations sur fichiers et le terminal : ce
  n’est pas une garantie de lecture seule. Orientation vers `hermes tools`,
  environnement isolé sans secrets et rappel du risque d’accès via le terminal
  même si les outils de fichiers sont désactivés. Source officielle citée.
- Les quatre sources officielles du guide ont été relues le **17/11** :
  OpenClaw Getting started et Security, Hermes Quickstart et Installation.
  Date de consultation distincte de la date de mise à jour/publication du
  **18/11** (reprise après changement de journée). Date initiale conservée,
  Article.dateModified et sitemap cohérents ; aucun kit ni style modifié.
- Trois nouveaux tests échouent avant correction puis passent. Première suite
  complète interrompue au délai de 180 s, avec une erreur intermédiaire ;
  diagnostic podcast rejoué : **5 tests OK**. Reprise complète sans modifier
  les tests existants : **398 tests OK en 213,957 s**. Les trois nouveaux
  contrôles passent aussi sur le HTML public. Vérificateur de liens local :
  **271 références contrôlées, zéro erreur** (liens externes exclus).
- Chromium avec/sans JavaScript : **6 contrôles locaux et 6 publics**, à
  1440, 768 et 360 px ; texte, commandes, absence de débordement et lien source
  parcouru au clavier vérifiés. Aucune installation Hermes ni barrière de
  sécurité réellement testée ou certifiée par ces contrôles de contenu.
- Bureau illisible en cron, clone partagé en conflits laissé intact. Déploiement
  avec `python3 outils/deployer_openclaw.py` depuis le clone dédié hors Bureau
  `~/.hermes/workspaces/hub-openclaw-20261003`. Sauvegarde privée et comparaison
  avant envoi ; **36 fichiers relus via FTP**, identiques aux sources après
  publication. ZIP et manifeste inchangés octet pour octet, archives publiques
  vérifiées par CRC et SHA-256.
- **Six URL de santé en HTTP 200**, contrôle étendu de **11 URL en 200**.
  Entête et section modifiée publics identiques aux sources. **IndexNow HTTP 200**
  pour le guide : notification acceptée, pas preuve d’indexation ni de croissance.
- **Aucune distribution supplémentaire** : le journal synchronisé consigne le
  post Bluesky du 17/11 à 10:27:04 UTC ; quota du 17 consommé et aucune nouvelle
  promotion Bluesky jusqu’au 22/11 inclus. Aucun contact ni relance à la reprise.
  Prochaine priorité : comparer les prérequis Hermes aux installations officielles
  actuelles, sans toucher aux accès ni à une installation utilisateur.
- Preuves privées :
  `~/.hermes/workspaces/crabe-growth-evidence/2026-11-17/hub-permissions-guide/`.

## Réserve Mac Intel actualisée — livraison du 19/11/2026

- **Une amélioration** sur `/hermes/#prerequis` : retrait de la mention devenue
  obsolète de bundles Desktop Intel disponibles selon les releases. La matrice
  actuelle indique qu’aucun bundle Intel n’est construit/testé et que les anciennes
  applications Intel ne sont plus mises à jour par le flux macOS. La possibilité
  CLI reste **à valider**, car les deux pages officielles divergent encore.
- Sources Installation et Platform Support relues le 19/11, nouveau lien précis
  vers les cibles distribuées. Date de consultation actualisée, date historique
  du guide/README conservée et explicitement distinguée : leurs indications de
  bundles sont signalées comme périmées. Aucun kit, script ou style modifié ;
  aucune installation Hermes réellement testée ou garantie.
- Trois nouveaux tests échouent avant correction puis passent. **119 tests hub
  et kits OK** ; les six tests des prérequis passent aussi sur le HTML public.
  Suite globale : **404 tests exécutés, une erreur** dans le build OPML du média
  (`test_sources_opml`, `No space left on device`), pas une réussite complète.
  Disque local presque plein confirmé par `df` ; aucun nettoyage hors périmètre.
  Repli ciblé exécuté avec TMPDIR explicitement fixé au scratch Hermes.
- Vérificateur local : **271 références contrôlées, zéro erreur** (liens externes
  exclus). Chromium avec/sans JavaScript : **six contrôles locaux et six publics**,
  à 1440, 768 et 360 px ; ancre, accordéon et lien source au clavier, dates,
  styles et absence de débordement vérifiés.
- Bureau illisible en cron ; clone partagé en conflits laissé intact. Déploiement
  via `python3 outils/deployer_openclaw.py` depuis le clone dédié hors Bureau,
  après sauvegarde privée et comparaison de la production. **36 fichiers relus
  via FTP**, identiques aux sources ; ZIP et manifeste inchangés octet pour octet.
- **Six URL de santé HTTP 200**, contrôle étendu de **11 URL en 200**, ZIP HTTPS
  intègres et section publiée identique. Sitemap actualisé pour Hermes seulement.
  **IndexNow HTTP 200** pour `/hermes/` : notification acceptée, pas indexation prouvée.
- **Aucune nouvelle distribution** : journal synchronisé relu, promotion Bluesky
  du 17/11 excluant une nouvelle promotion jusqu’au 22/11 inclus. Aucun contact
  ni relance. Prochaine priorité éditoriale : reporter cette clarification dans
  le guide et le README du kit ; espace disque à traiter avant une suite globale.
- Preuves privées :
  `~/.hermes/workspaces/crabe-growth-evidence/2026-11-19/hub-prerequis-hermes/`.

## Permissions dans le kit Hermes — livraison du 22/11/2026

- **Une amélioration** : le GUIDE et le README téléchargeables expliquent avant
  la première session que `Blank Slate` conserve les opérations sur fichiers
  et le terminal. Ce mode ne garantit pas la lecture seule. Vérification via
  `hermes tools`, limites des permissions et environnement isolé sans secrets
  explicités ; le terminal peut accéder aux fichiers même si leurs outils dédiés
  sont désactivés. Source Quickstart officielle relue et datée du 22/11.
- Le résumé obsolète des trois modes est remplacé par une présentation non
  exhaustive. Aucun installateur, configuration, HTML, CSS ou kit OpenClaw modifié.
  Le ZIP Hermes et son manifeste SHA-256 livrent les deux documents à jour.
- Trois nouveaux tests échouent avant correction, puis passent ; **129 tests
  hub et kits réussis**, dont contrôles des archives. Les trois nouveaux tests
  passent aussi contre les fichiers et le ZIP téléchargés en HTTPS. Contrôle
  des liens HTML : **271 références locales vérifiées, zéro erreur** ; ce
  vérificateur exclut le Markdown et les liens externes. Pas de suite globale
  média relancée avec le disque local presque plein (367 Mio libres au départ).
- Bureau illisible en cron, clone partagé en conflits laissé intact. Déploiement
  avec `python3 outils/deployer_openclaw.py` depuis le clone dédié synchronisé
  `~/.hermes/workspaces/hub-openclaw-20261003`, après sauvegarde privée et
  comparaison de la production. **36 fichiers relus via FTP**, identiques aux
  sources après envoi. Seuls quatre fichiers publics diffèrent de la sauvegarde :
  GUIDE, README, ZIP Hermes et manifeste ; ZIP OpenClaw inchangé octet pour octet.
- **Six URL de santé HTTP 200** ; contrôle étendu de **14 URL en 200**, dont
  les cinq fichiers Hermes et le ZIP effectivement lié (`?v=2`). Archives
  vérifiées par CRC et SHA-256, tous leurs membres exacts aux sources locales.
  **IndexNow HTTP 200** pour les deux documents Markdown modifiés : notification
  acceptée, pas preuve d’indexation. Aucune installation ou isolation certifiée.
- **Aucune nouvelle distribution** : journal synchronisé relu, promotion Bluesky
  du 17/11 excluant une nouvelle promotion jusqu’au 22/11 inclus. Aucun contact,
  post, formulaire ou relance. Prochaine priorité : corriger dans `demarrage.md`
  les promesses absolues de gratuité/hors-ligne encore présentes, distinctes de
  cette clarification sur les accès.
- Preuves privées :
  `~/.hermes/workspaces/crabe-growth-evidence/2026-11-22/hub-kit-permissions/`.

## Modèle local dans le démarrage Hermes — livraison du 23/11/2026

- **Une amélioration** : la section 10 de `demarrage.md` ne promet plus un
  fonctionnement « sans coût » ni que « tout reste chez vous ». Elle distingue
  modèle local, Ollama Cloud, matériel/électricité, hébergement et outils externes.
  Parcours local avec contexte effectif, modèles auxiliaires et fournisseurs de
  secours à vérifier ; contrôle réseau indépendant si le hors-ligne est requis.
- Sources Hermes et Ollama relues le 23/11 : cinq liens officiels en HTTPS 200,
  ancres vérifiées. L’installation Ollama est renvoyée vers sa procédure par
  système au lieu d’un script shell présenté comme universel. Aucun installateur,
  configuration, HTML, CSS ou kit OpenClaw modifié ; aucune installation réelle,
  compatibilité matérielle ou isolation réseau certifiée.
- Quatre nouveaux tests reproduisent les manques avant correction, puis passent ;
  **133 tests hub et kits réussis**. Les quatre nouveaux tests passent aussi sur
  le Markdown et le ZIP relus en HTTPS. Contrôle HTML : **271 références locales
  vérifiées, zéro erreur** ; le vérificateur exclut Markdown et liens externes,
  les cinq sources de la section ont donc été contrôlées séparément.
- Bureau illisible en cron (`Resource deadlock avoided`), clone partagé en
  conflits laissé intact. Déploiement par `python3 outils/deployer_openclaw.py`
  depuis le clone dédié synchronisé hors Bureau, après sauvegarde privée et
  comparaison production/Git. **36 fichiers relus via FTP**, tous identiques aux
  sources après envoi. Seuls trois fichiers publics changent : `demarrage.md`,
  ZIP Hermes et manifeste SHA-256 ; ZIP OpenClaw inchangé octet pour octet.
- **Six URL de santé HTTP 200** ; contrôle étendu de **14 URL en 200**, dont le
  ZIP réellement lié (`?v=2`). CRC, SHA-256 et tous les membres des ZIP vérifiés.
  **IndexNow HTTP 200** pour le Markdown modifié : notification acceptée, pas
  preuve d’indexation. Aucun gain de trafic ou de téléchargements prétendu.
- **Aucune distribution supplémentaire** : l’outreach FrenchWeb du 23/11,
  retrouvé dans le journal Git synchronisé, occupe déjà le quota quotidien.
  Aucun post Bluesky, contact ou relance ajouté. Prochaine priorité : revoir les
  exemples des premiers pas pour rappeler les accès minimaux avant la session.
- Preuves privées :
  `~/.hermes/workspaces/crabe-growth-evidence/2026-11-23/hub-kit-local/`.

## Premier essai Hermes borné — livraison du 24/11/2026

- **Une amélioration** : `demarrage.md` prépare un premier essai sur un fichier
  fictif, avec accès minimaux avant la session. La consigne de lecture seule est
  distinguée des permissions techniques ; changer de dossier ou désactiver les
  outils de fichiers ne confine pas le terminal. Diagnostic et message final ne
  sont plus présentés comme des preuves suffisantes. Premier exemple de lecture
  limité à une copie de travail ; vérification des sorties et du résumé demandée.
- Trois liens officiels Hermes relus en HTTPS 200, ancres vérifiées. Les limites
  du contexte transmis à un modèle distant restent explicites. Aucun installateur,
  configuration, HTML, CSS ou kit OpenClaw modifié ; aucune installation, isolation
  ou sécurité de la machine du lecteur certifiée.
- Quatre nouveaux tests reproduisent les manques avant correction, puis passent ;
  **137 tests hub et kits réussis**. Les quatre nouveaux tests passent aussi sur
  le Markdown et le ZIP téléchargés en HTTPS. Vérification HTML : **271 références
  locales contrôlées, zéro erreur** ; cette vérification exclut le Markdown.
- Bureau illisible (`Resource deadlock avoided`), clone partagé en conflits laissé
  intact. Déploiement par `python3 outils/deployer_openclaw.py` depuis le clone
  dédié hors Bureau synchronisé, après sauvegarde et comparaison production/Git.
  **36 fichiers relus via FTP**, identiques aux sources. Seuls `demarrage.md`,
  le ZIP Hermes et son manifeste SHA-256 changent ; ZIP OpenClaw inchangé.
- **Six URL de santé HTTP 200** ; contrôle étendu de **14 URL en 200**, dont le
  téléchargement réellement lié (`?v=2`). CRC, SHA-256 et membres des ZIP vérifiés.
  **IndexNow HTTP 200** pour le Markdown : notification acceptée, pas indexation
  ni hausse de trafic prouvée.
- **Aucune distribution supplémentaire** : le contrôle PDS immédiatement avant
  publication trouve une promotion du Pack créée à **14:51:02 UTC** le 24/11,
  absente du journal Git au moment du contrôle. URI
  `at://did:plc:huj2ftwzvmbleul52lf6wjny/app.bsky.feed.post/3n32vfhzgjvjp`,
  contenu et CID confirmés dans l’AppView public. Notre garde arrête le candidat
  avant réservation, authentification et création. Le quota du jour est occupé ;
  pas de nouveau post, contact ni relance. Cette promotion existante n’est pas
  une action de cette mission. Prochaine priorité : vérifier les commandes des
  exemples Git et skills du kit, sans nouvelle promotion Bluesky cette semaine.
- Preuves privées :
  `~/.hermes/workspaces/crabe-growth-evidence/2026-11-24/hub-premier-essai/`.

## Planification Hermes vérifiable — livraison du 25/11/2026

- **Une amélioration** : usage 8 de `demarrage.md`. Préparer un essai ponctuel
  sans créer de tâche, expliciter sources/chemin/fuseau/budget/permissions et
  destination locale avant accord ; distinguer gateway actif, tâche enregistrée,
  exécution et réception. Pause et interruption sont séparées, sans promettre
  l’annulation des effets déjà produits. Aucun cron créé, modifié ou exécuté
  pour cette recette ; aucune livraison Telegram/Discord testée.
- Documentation officielle Hermes relue : planificateur, livraison, cycle de vie,
  CLI et `/sethome`. Trois pages sources HTTPS 200 ; quatre ancres citées
  vérifiées. Une destination locale ne garantit pas un modèle local. Tous les
  autres usages, notamment Git/skills livré séparément ce matin, sont préservés.
- Quatre nouveaux tests reproduisent les manques avant correction puis passent ;
  **146 tests ciblés hub et kits réussis**. Les quatre nouveaux tests passent
  aussi sur le Markdown et le ZIP téléchargés en HTTPS. Aucun test multi-OS,
  d’isolation ou de planification réelle déduit de ces contrôles documentaires.
- Bureau illisible (`Resource deadlock avoided`), clone partagé en conflits
  laissé intact. Déploiement par `python3 outils/deployer_openclaw.py` depuis le
  clone dédié hors Bureau synchronisé. Sauvegarde et comparaison préalables des
  sources à la production ; **36 fichiers relus via FTP**, identiques après
  envoi. Seuls le Markdown, le ZIP Hermes et sa somme SHA-256 changent ; le ZIP
  OpenClaw et les quatre autres fichiers du kit Hermes sont inchangés.
- **Six URL de santé HTTP 200** ; contrôle étendu de **14 URL en 200**, dont le
  téléchargement effectivement lié (`?v=2`). Membres, CRC et SHA-256 des ZIP
  vérifiés. **IndexNow HTTP 200** pour le Markdown : notification acceptée, pas
  indexation ni hausse d’audience prouvée. Aucun HTML/CSS modifié.
- **Aucune nouvelle distribution** : promotion Bluesky du 24/11 relue sur le PDS,
  URI `at://did:plc:huj2ftwzvmbleul52lf6wjny/app.bsky.feed.post/3n32vfhzgjvjp`
  et CID conformes au journal synchronisé. Quota hebdomadaire déjà occupé ;
  aucun post, contact ou relance supplémentaire. Prochaine priorité : vérifier
  le parcours Telegram/Discord de l’usage 9, sans modifier le bot en service.
- Preuves privées :
  `~/.hermes/workspaces/crabe-growth-evidence/2026-11-25/hub-planification/`.

## Messagerie Hermes : premier essai vérifiable — livraison du 26/11/2026

- **Une amélioration** : usage 9 de `demarrage.md`. Parcours Telegram/Discord
  avec bot de test, identifiant utilisateur distinct du salon, protection du jeton,
  accès limités avant connexion et appairage après vérification de l’identité.
  Configuration, processus actif et réponse reçue sont distingués ; pas de second
  gateway avec le même jeton, ni de contournement des refus par un accès universel.
  Les autorisations de discussion ne sont pas présentées comme un confinement.
- Quatre sources officielles relues en HTTPS 200, quatre ancres vérifiées :
  Telegram, Discord, sécurité et référence CLI. Exemple de premier message sans
  secrets, vérification de la destination et absence de doublon. Aucun bot,
  gateway, token, permission réelle ou tâche planifiée modifié pour cette notice ;
  aucun message de test envoyé, aucune isolation ou installation certifiée.
- Quatre nouveaux tests reproduisent les manques avant correction puis passent ;
  **150 tests ciblés hub et kits réussis**. Les quatre nouveaux tests passent
  aussi sur le Markdown et le ZIP téléchargés en HTTPS. Contrôle HTML local :
  **271 références vérifiées, zéro erreur** ; ce contrôle exclut Markdown et liens
  externes, d’où la vérification séparée des quatre sources de la section.
- Bureau illisible en cron (`Resource deadlock avoided`), clone partagé en
  conflits laissé intact. Déploiement par `python3 outils/deployer_openclaw.py`
  depuis le clone dédié hors Bureau, après synchronisation, sauvegarde privée et
  comparaison préalable de la production. **36 fichiers relus via FTP**, identiques
  aux sources après envoi. Seuls `demarrage.md`, ZIP Hermes et manifeste SHA-256
  changent ; tous les autres usages et fichiers publics sont préservés.
- **Six URL de santé HTTP 200** ; contrôle étendu de **14 URL en 200**, dont
  le téléchargement effectivement lié (`?v=2`). CRC, membres et SHA-256 des ZIP
  vérifiés ; ZIP OpenClaw inchangé octet pour octet. **IndexNow HTTP 200** pour
  le Markdown : notification acceptée, pas indexation ni hausse de trafic prouvée.
  Aucun HTML/CSS modifié, aucun contrôle visuel revendiqué.
- **Aucune nouvelle distribution** : promotion Bluesky du 24/11 relue sur le PDS,
  URI `at://did:plc:huj2ftwzvmbleul52lf6wjny/app.bsky.feed.post/3n32vfhzgjvjp`
  et CID conformes au journal Git. Quota hebdomadaire occupé jusqu’au 29 inclus ;
  aucun post, contact ni relance. Prochaine priorité : vérifier les raccourcis
  et la reprise de session dans les premiers pas, sans toucher au service actif.
- Preuves privées :
  `~/.hermes/workspaces/crabe-growth-evidence/2026-11-26/hub-messagerie/`.

## Recherche web vérifiable dans le kit Hermes — livraison du 27/11/2026

- **Une amélioration** : usage 5 de `demarrage.md`, avec une consigne réutilisable
  bornée à trois sources et une période explicite. Sources primaires, lecture des
  pages, URL et dates, distinction CONFIRMÉ / À VALIDER / CONTRADICTOIRE ; les
  extraits de moteur et reprises du même communiqué ne valent pas corroboration.
  Vérification des accès/coûts avant essai, limites de lecture et absence de
  contournement explicites. Aucune recherche utilisateur ni sécurité certifiée.
- Deux pages officielles Hermes relues en HTTPS 200, trois ancres citées vérifiées.
  Méthode éditoriale attribuée au Crabe (IA), distincte des fonctions documentées.
  Tous les autres usages et les premiers pas livrés ce matin sont inchangés.
- Quatre nouveaux tests échouent avant correction puis passent ; suite complète
  **481 tests Python réussis**. Les quatre nouveaux tests passent aussi sur le
  Markdown et le ZIP téléchargés en HTTPS. Aucun HTML/CSS ni installateur modifié,
  aucun contrôle visuel ou test multi-OS revendiqué.
- Bureau illisible (`Resource deadlock avoided`), clone partagé en conflits
  préservé. Déploiement par `python3 outils/deployer_openclaw.py` depuis le clone
  dédié hors Bureau synchronisé, après sauvegarde et comparaison de production.
  **36 fichiers relus via FTP**, identiques aux sources après envoi ; seuls le
  Markdown, le ZIP Hermes et son manifeste SHA-256 changent. ZIP OpenClaw inchangé.
- **Six URL de santé HTTP 200**, contrôle étendu de **14 URL en 200**, dont le
  téléchargement réellement lié (`?v=2`). CRC, membres et SHA-256 des ZIP vérifiés.
  **IndexNow HTTP 200** pour le Markdown : notification acceptée, pas indexation
  ni hausse de trafic prouvée.
- **Aucune nouvelle distribution** : promotion Bluesky du 24/11 relue sur le PDS,
  URI `at://did:plc:huj2ftwzvmbleul52lf6wjny/app.bsky.feed.post/3n32vfhzgjvjp`.
  Quota hebdomadaire déjà occupé jusqu’au 29 inclus ; aucun post ni contact ajouté.
  Prochaine priorité : rendre l’exemple de correction de code vérifiable par
  un diff et un résultat de test, sans modifier une installation utilisateur.
- Preuves privées :
  `~/.hermes/workspaces/crabe-growth-evidence/2026-11-27/hub-recherche-web/`.

## Exercice de correction de code Hermes — livraison du 28/11/2026

- **Une amélioration** : usage 3 de `demarrage.md` remplacé par un exercice Python
  prêt à copier (fonction panier et deux tests), puis une démarche diagnostic,
  accord explicite, correction minimale, diff et relance des tests inchangés.
  Accès minimaux, données fictives, préservation du travail existant et distinction
  entre résultats observés et garanties sont explicites. Aucun autre usage modifié.
- Exercice réellement exécuté avec Python 3.13 sur macOS : deux tests, un échec
  avant correction ; deux réussites après remplacement de `len` par `sum`.
  Pas de session Hermes de bout en bout ni de test multi-OS revendiqué.
  Trois sources officielles relues en HTTPS 200, leurs ancres vérifiées.
- Quatre nouveaux tests : manques reproduits avant modification, puis réussite ;
  **485 tests Python réussis** dans la suite complète. Les quatre nouveaux tests
  passent aussi sur le Markdown et le ZIP téléchargés en HTTPS, exercice compris.
- Bureau illisible (`Resource deadlock avoided`), clone partagé en conflits laissé
  intact. Déploiement avec `python3 outils/deployer_openclaw.py` depuis le clone
  dédié synchronisé hors Bureau, après sauvegarde et comparaison de production.
  **36 fichiers relus via FTP**, identiques aux sources. Seuls le Markdown,
  ZIP Hermes et manifeste SHA-256 changent ; ZIP OpenClaw inchangé.
- **Six URL de santé HTTP 200**, contrôle étendu de **14 URL en 200** ; CRC,
  membres et SHA-256 des archives vérifiés. **IndexNow HTTP 200** pour le Markdown :
  notification acceptée, pas preuve d’indexation ou de hausse du trafic.
- **Aucune nouvelle distribution** : promotion Bluesky du 24/11 relue sur le PDS,
  URI `at://did:plc:huj2ftwzvmbleul52lf6wjny/app.bsky.feed.post/3n32vfhzgjvjp`
  et CID conformes au journal ; quota hebdomadaire occupé jusqu’au 29 inclus.
  Prochaine priorité : préciser l’exemple de diagnostic disque de l’usage 2,
  sans nettoyage automatique ni accès aux dossiers sensibles.
- Preuves privées :
  `~/.hermes/workspaces/crabe-growth-evidence/2026-11-28/hub-correction-code/`.

## Diagnostic disque borné dans le kit Hermes — livraison du 29/11/2026

- **Une amélioration** : usage 2 de `demarrage.md`. Dossier fictif, distinction
  espace du volume (`df`) / blocs du dossier (`du`), consigne à périmètre explicite,
  accord avant parcours et limite de temps. Les refus ou interruptions donnent
  un bilan partiel, jamais zéro par défaut. Aucun nettoyage automatique, accès
  administrateur ou élargissement des droits ; confidentialité des chemins et
  différence entre machine locale, conteneur et serveur distant explicites.
- Les deux commandes ont été exécutées sur un dossier fictif sous macOS, avec
  codes de sortie 0 et fichiers inchangés. Aucun diagnostic du disque utilisateur,
  nettoyage, essai Hermes de bout en bout ou test Linux/WSL revendiqué.
  Deux pages officielles Hermes relues en HTTPS 200 ; trois ancres vérifiées.
- Quatre nouveaux tests reproduisent les manques avant correction, puis passent ;
  suite complète **512 tests Python réussis**. Les quatre nouveaux tests passent
  aussi sur le Markdown et le ZIP téléchargés en HTTPS, commandes comprises.
  Tous les autres usages et fichiers sources du kit sont préservés.
- Bureau illisible en cron (`Resource deadlock avoided`), clone partagé en conflits
  laissé intact. Déploiement par `python3 outils/deployer_openclaw.py` depuis le
  clone dédié hors Bureau synchronisé, après sauvegarde et comparaison préalable.
  **36 fichiers relus via FTP**, identiques aux sources après envoi. Seuls le
  Markdown, ZIP Hermes et manifeste SHA-256 changent ; ZIP OpenClaw inchangé.
- **Six URL de santé HTTP 200**, contrôle étendu de **14 URL en 200**, dont le
  téléchargement effectivement lié (`?v=2`). CRC, membres et SHA-256 des archives
  vérifiés. **IndexNow HTTP 200** pour le Markdown : notification acceptée, pas
  preuve d’indexation ou de croissance. Aucun HTML/CSS modifié.
- **Aucune nouvelle distribution** : promotion Bluesky du 24/11 relue sur le PDS,
  URI `at://did:plc:huj2ftwzvmbleul52lf6wjny/app.bsky.feed.post/3n32vfhzgjvjp`
  et CID conformes au journal ; quota hebdomadaire occupé jusqu’au 29 inclus.
  Prochaine priorité : rendre les exercices du kit plus faciles à trouver depuis
  la page Hermes, sans ajouter une nouvelle couche de documentation redondante.
- Preuves privées :
  `~/.hermes/workspaces/crabe-growth-evidence/2026-11-29/hub-diagnostic-disque/`.

## Exercices Hermes accessibles — mission du 30/11, livraison vérifiée le 01/12/2026

- **Une amélioration** : accès depuis le haut de `/hermes/` à `#exercices`.
  Trois choix renvoient au document existant `demarrage.md` : diagnostic disque
  (usage 2), correction Python (3), recherche web (5), avec résultat à vérifier.
  Numéros et format Markdown explicités, sans fausses ancres sur le fichier brut
  ni duplication des recettes. Rappels des accès, coûts et données sans secrets.
- Trois tests reproduisent les manques avant correction puis passent ; **101 tests
  ciblés hub réussis**, ainsi que les trois nouveaux tests sur les réponses HTTPS.
  **275 références HTML locales contrôlées, zéro erreur**. Chrome local puis public,
  avec et sans JavaScript, aux largeurs **1440, 1024, 430, 390, 375, 360 et 320 px** :
  accès clavier à la section puis au Markdown, styles et absence de débordement
  vérifiés. Ce contrôle ne teste pas une installation ou un exercice avec Hermes.
- Bureau inaccessible (`Resource deadlock avoided`) et clone partagé en conflits
  préservés. Déploiement avec `python3 outils/deployer_openclaw.py` depuis le clone
  dédié hors Bureau, après synchronisation, sauvegarde et comparaison de production.
  **36 fichiers relus via FTP**, identiques aux sources ; seuls le HTML Hermes et
  sa date dans le sitemap changent. Deux ZIP et manifeste SHA-256 inchangés octet
  pour octet ; aucun script, recette, style ou moteur modifié.
- Vérification finale le **01/12** : **six URL de santé HTTP 200**, contrôle élargi
  de **15 URL en 200**, CRC et SHA-256 des ZIP conformes. **IndexNow HTTP 200** pour
  `/hermes/` : notification acceptée, pas preuve d’indexation ou de croissance.
  Date du sitemap ajustée au jour effectif de livraison, distinct du début de mission.
- **Aucune distribution supplémentaire** : quota de la mission du 30/11 consommé
  par la démarche LMI. Addendum du 01/12 relu : rebond confirmé, sans renvoi ni
  promotion de rattrapage. Aucun post, contact ou formulaire ajouté par cette mission.
  Prochaine priorité : vérifier le parcours de premier essai du kit OpenClaw.
- Preuves privées :
  `~/.hermes/workspaces/crabe-growth-evidence/2026-11-30/hub-exercices/`.

## Premier essai OpenClaw vérifiable — livraison du 01/12/2026

- **Une amélioration** : section 2.4 du `GUIDE.md` OpenClaw. Distinguer commande
  accessible, passerelle joignable, tableau de bord chargé et réponse IA ;
  expliquer `gateway status --require-rpc` et les limites du code de sortie.
  Premier message fictif prêt à copier, résultat de référence explicite, contrôle
  des faits et des appels d’outils. Accès minimaux, modèle distant, budget, secrets
  et parcours VPS/Docker précisés avant l’essai. Autres sections inchangées.
- Quatre pages officielles relues en HTTPS 200 et deux ancres vérifiées. Contrôle
  documentaire, pas une installation OpenClaw, une session de bout en bout ou une
  certification de sécurité. Aucun service, compte, permission ou cron modifié.
- Quatre nouveaux tests reproduisent les manques puis passent ; **180 tests hub
  et kits réussis**. Suite complète : **525 tests réussis au second passage**.
  Le premier avait un timeout de 30 s sur `test_diff_error_not_treated_as_change`
  (wrapper du média, non modifié) ; ce test a aussi réussi isolément. Historique
  des deux passages conservé, aucune modification pour masquer le timeout.
- Bureau inaccessible (`Resource deadlock avoided`) et clone partagé en conflits
  préservés. Déploiement par `python3 outils/deployer_openclaw.py` depuis le clone
  dédié hors Bureau synchronisé ; sauvegarde et comparaison préalables, puis
  **36 fichiers relus via FTP**, identiques aux sources. Seuls GUIDE OpenClaw,
  ZIP OpenClaw et manifeste SHA-256 changent ; ZIP Hermes inchangé octet pour octet.
- **Six URL de santé HTTP 200**, contrôle élargi de **18 URL en 200**. CRC, membres
  et SHA-256 des ZIP vérifiés ; les quatre nouveaux tests passent sur le Markdown
  et le ZIP téléchargés. **IndexNow HTTP 200** pour le Markdown : notification
  acceptée, pas preuve d’indexation ou de croissance. Aucun HTML/CSS modifié.
- **Aucune nouvelle distribution** : le post Bluesky du 01/12 consomme le quota
  quotidien et celui de cette plateforme pour la semaine. Record et CID relus
  sur le PDS : `at://did:plc:huj2ftwzvmbleul52lf6wjny/app.bsky.feed.post/3n3lzp4ytmj6q`.
  Ce partage antérieur n’est pas une action de cette mission. Prochaine priorité :
  vérifier l’ordre du démarrage express Docker du README face au guide complet.
- Preuves privées :
  `~/.hermes/workspaces/crabe-growth-evidence/2026-12-01/hub-premier-essai/`.

## Ordre du démarrage express Docker — livraison du 02/12/2026

- **Une amélioration** : le README OpenClaw ne lance plus la passerelle avant
  l’assistant de configuration. Le bloc de commandes incomplet est remplacé par
  cinq étapes reliées au guide : préparation, assistant, contrôle des réglages
  Docker officiels, démarrage puis accès privé. L’en-tête du Compose suit le même
  ordre ; tout le contenu après `services:` reste identique octet pour octet.
- Rappels : installation neuve distincte d’une mise à jour, pas d’écrasement du
  `.env` existant, arrêt sur erreur, budget et secrets. Le contrôle de `mode`,
  `bind` et `allowedOrigins` renvoie au parcours manuel officiel, sans prétendre
  que l’assistant suffit. Deux sources officielles HTTP 200, ancre vérifiée.
  **Relecture documentaire, pas une installation Docker testée de bout en bout.**
- Quatre tests reproduisent les manques puis passent ; suite complète **535 tests
  réussis**. Les quatre nouveaux tests passent aussi sur les fichiers et le ZIP
  téléchargés en HTTPS. Les autres sections du README et le guide sont inchangés.
- Bureau inaccessible (`Resource deadlock avoided`) et clone partagé en conflits
  préservés. Déploiement par `python3 outils/deployer_openclaw.py` depuis le clone
  dédié hors Bureau, après synchronisation, sauvegarde et comparaison préalable.
  **36 fichiers relus via FTP**, identiques aux sources. Seuls README, commentaires
  du Compose, ZIP OpenClaw et manifeste SHA-256 changent ; ZIP Hermes inchangé.
- **Six URL de santé HTTP 200**, contrôle élargi de **18 URL en 200**, dont le ZIP
  lié avec `?v=2`. CRC, membres et SHA-256 des archives vérifiés. **IndexNow HTTP
  200** pour le README : notification acceptée, pas indexation ni croissance prouvée.
  Aucun HTML, CSS, script d’installation, service, compte, permission ou cron modifié.
- **Aucune distribution supplémentaire** : promotion Bluesky du 01/12 et CID
  relus sur le PDS ; quota hebdomadaire de cette plateforme déjà utilisé.
  Prochaine priorité : aligner le guide Docker détaillé sur les réglages officiels
  de pré-démarrage, sans dupliquer de nouveau une procédure autonome incomplète.
- Preuves privées :
  `~/.hermes/workspaces/crabe-growth-evidence/2026-12-02/hub-docker-express/`.

## Appairage explicite — mission du 03/12, livraison vérifiée le 04/12/2026

- **Une amélioration** : section 7.1 du guide OpenClaw. Remplacement du raccourci
  incomplet `devices approve <id>` par des commandes complètes pour installation
  classique et Docker, avec choix de la bonne installation. Distinction refus
  d’authentification/appairage, contrôle des rôles et scopes, identifiant exact de
  demande (pas appareil), puis relecture de l’état et connexion effective.
  Aucune approbation automatique, suppression globale ou ouverture de port.
- Deux sources officielles consultées en HTTPS 200 le 04/12 : devices et
  dépannage Docker. Contrôle documentaire uniquement : **aucun appareil approuvé,
  aucun test d’appairage réel**, aucune installation ou isolation certifiée.
  Le guide Docker détaillé livré par une autre mission était déjà publié :
  il est préservé et ne fait pas partie de cette amélioration.
- Trois nouveaux tests reproduisent les manques avant correction ; suite complète
  **541 tests Python réussis**. Les trois nouveaux tests passent aussi sur le
  Markdown et le ZIP téléchargés en HTTPS. Les autres sections du guide et les
  autres fichiers sources des kits sont inchangés.
- Bureau inaccessible (`Resource deadlock avoided`), clone partagé en conflits
  préservé. Clone dédié hors Bureau synchronisé ; sauvegarde privée et comparaison
  préalable de la production. Déploiement par `python3 outils/deployer_openclaw.py` ;
  **36 fichiers relus via FTP**, identiques aux sources après envoi. Seuls GUIDE,
  ZIP OpenClaw et sa somme SHA-256 changent ; ZIP Hermes inchangé octet pour octet.
  Le déployeur régénère le ZIP OpenClaw compressé, sans changer ses autres membres.
- Contrôle final : **six URL de santé HTTP 200**, contrôle élargi de **18 URL en
  200**, CRC, membres et SHA-256 des archives vérifiés. **IndexNow HTTP 200** pour
  le Markdown : notification acceptée, pas preuve d’indexation ou de croissance.
  Aucun HTML/CSS, script d’installation, service, compte, permission ou cron modifié.
- **Aucune nouvelle distribution** : promotion Bluesky du 01/12 et CID relus sur
  le PDS ; quota hebdomadaire déjà utilisé. Aucun post, contact ni relance ajouté.
  Prochaine priorité : clarifier le dépannage des permissions Docker sans
  proposer une modification récursive des droits hors de son périmètre.
- Preuves privées :
  `~/.hermes/workspaces/crabe-growth-evidence/2026-12-04/hub-appairage/`.

## Dépannage des permissions Docker — livraison du 04/12/2026

- **Une amélioration** : le raccourci récursif de la ligne EACCES est remplacé
  par un diagnostic guidé en section 7.2. Choix de la bonne machine et du contexte,
  mêmes fichiers Compose, chemins et UID/GID, montages réels et lecture seule,
  puis identité du conteneur déjà actif. Passerelle, sandbox et socket distingués ;
  réserve rootless/Desktop, sauvegarde et correction limitée au chemin confirmé.
  Aucun nouveau bloc de modification des droits ni contournement de sécurité.
- Quatre pages officielles utiles relues en HTTPS 200 ; ancre permissions EACCES
  vérifiée sur le HTML. Les premières routes Markdown Docker en 404 ont été
  remplacées par leurs pages HTML, sans désactiver TLS. Relecture documentaire
  et syntaxe Bash uniquement : **pas une réparation Docker testée**, aucune
  permission, donnée utilisateur, installation ou planification modifiée.
- Quatre tests reproduisent les manques puis passent ; suite complète **546 tests
  Python réussis**. Les quatre nouveaux tests passent aussi sur le Markdown et
  le ZIP téléchargés en HTTPS. Les autres sections du guide sont préservées.
- Bureau inaccessible (`Resource deadlock avoided`) et clone partagé en conflits
  laissés intacts. Déploiement par `python3 outils/deployer_openclaw.py` depuis le
  clone dédié hors Bureau synchronisé, après sauvegarde et comparaison préalable.
  **36 fichiers relus via FTP**, identiques aux sources. Seuls GUIDE, ZIP OpenClaw
  et sa somme SHA-256 changent ; les autres membres du ZIP et le ZIP Hermes sont
  inchangés. Aucun HTML, CSS, Compose ni script du kit modifié.
- **Six URL de santé HTTP 200**, contrôle élargi de **18 URL en 200**, dont le ZIP
  lié avec `?v=2`. CRC, membres et SHA-256 vérifiés. **IndexNow HTTP 200** pour le
  Markdown : notification acceptée, pas preuve d’indexation ou de croissance.
- **Aucune nouvelle distribution** : record et CID de la promotion Bluesky du
  01/12 relus sur le PDS ; quota hebdomadaire déjà occupé. Aucun post, contact ni
  relance ajouté. Prochaine priorité : vérifier le parcours de mise à jour Docker
  et la sélection de la bonne installation avant sauvegarde.
- Preuves privées :
  `~/.hermes/workspaces/crabe-growth-evidence/2026-12-04/hub-permissions/`.

## Mise à jour de la bonne installation — livraison du 05/12/2026

- **Une amélioration** : section 6 du guide OpenClaw. Choix explicite du compte,
  profil et mode avant sauvegarde ; parcours Docker séparé : sauvegarde avec
  l’image actuelle, téléchargement, arrêt confirmé, puis remplacement. Même
  contexte/projet/Compose, surcharges, image mobile et référence de retour
  expliqués. Contrôles de service distingués d’une réponse IA et d’une mise à
  jour terminée ; avertissements sur les diagnostics non bloquants du script.
- Quatre sources officielles relues en HTTPS 200 ; ancre du remplacement des
  images vérifiée dans le HTML. Limite du namespace PID du Compose conservée
  explicitement ; arrêt demandé si la sauvegarde échoue, sans supprimer les
  verrous. **Relecture documentaire, pas une mise à jour Docker testée**, ni une
  sauvegarde/restauration réelle. Aucun script, Compose, droit, service ou cron
  modifié. Les autres sections du guide sont inchangées.
- Quatre tests reproduisent les manques puis passent ; suite complète **560 tests
  Python réussis**. Les quatre nouveaux tests passent aussi sur le Markdown et
  le ZIP relus en HTTPS. Syntaxe Bash des blocs contrôlée, pas leur exécution
  contre une installation OpenClaw.
- Bureau inaccessible (`Resource deadlock avoided`) et clone partagé en conflits
  préservés. Déploiement par `python3 outils/deployer_openclaw.py` depuis le clone
  dédié hors Bureau synchronisé, après sauvegarde et comparaison préalable.
  **36 fichiers relus via FTP**, identiques aux sources. Seuls GUIDE, ZIP OpenClaw
  et sa somme SHA-256 changent ; les autres membres du ZIP et le ZIP Hermes sont
  inchangés octet pour octet. Aucun HTML/CSS modifié.
- **Six URL de santé HTTP 200**, contrôle élargi de **18 URL en 200**, dont le ZIP
  effectivement lié avec `?v=2`. CRC, membres et SHA-256 vérifiés. **IndexNow HTTP
  200** pour le Markdown : notification acceptée, pas preuve d’indexation ou de
  croissance d’audience.
- **Aucune nouvelle distribution** : record et CID de la promotion Bluesky du
  01/12 relus sur le PDS ; quota hebdomadaire déjà utilisé. Aucun post, contact
  ni relance ajouté. Prochaine priorité : aligner le script de mise à jour Docker
  sur cet ordre, avec tests isolés avant toute publication.
- Preuves privées :
  `~/.hermes/workspaces/crabe-growth-evidence/2026-12-05/hub-mise-a-jour/`.

## Mise à jour Docker : arrêt avant remplacement — livraison du 06/12/2026

- **Une amélioration** : le script `mise-a-jour.sh` suit maintenant sauvegarde,
  téléchargement, arrêt explicite puis remplacement de la passerelle. Une erreur
  interrompt la séquence ; le script de sauvegarde absent ne permet plus de
  continuer quand la sauvegarde est activée. Mode choisi transmis explicitement
  au script enfant, interruption annoncée avant confirmation, guide aligné.
  L’option de désactivation explicite reste disponible, mais déconseillée.
- Trois sources officielles OpenClaw/Docker relues en HTTPS 200. Huit nouveaux
  tests exécutent les scripts avec des doubles de commandes, sans moteur Docker,
  réseau de test, vraie sauvegarde ni installation modifiée. Ordre, quatre points
  d’échec, script manquant, désactivation explicite, refus/EOF, aide, mode classique
  et automatique, contexte/projet/Compose et chemins avec espaces vérifiés.
  Défauts reproduits avant correction ; suite complète **573 tests réussis**.
- Les huit nouveaux tests et les quatre tests du guide passent aussi sur les
  fichiers et le ZIP téléchargés en HTTPS. Pas de mise à jour Docker réelle ni
  de validation multi-OS revendiquée ; les diagnostics finaux restent indicatifs,
  limite explicitée dans le guide. Aucun service ou cron existant modifié.
- Bureau inaccessible (`Resource deadlock avoided`) et clone partagé en conflits
  préservés. Déploiement par `python3 outils/deployer_openclaw.py` depuis le clone
  dédié hors Bureau synchronisé, après sauvegarde et comparaison préalable.
  **36 fichiers relus via FTP**, identiques aux sources. Seuls script, GUIDE,
  ZIP OpenClaw et sa somme SHA-256 changent ; les autres membres du ZIP et le ZIP
  Hermes sont inchangés octet pour octet. Aucun HTML, CSS ou Compose modifié.
- **Six URL de santé HTTP 200**, contrôle élargi de **18 URL en 200**, dont le ZIP
  lié avec `?v=2`. CRC, membres et SHA-256 vérifiés. **IndexNow HTTP 200** pour le
  Markdown : notification acceptée, pas preuve d’indexation ou de croissance.
- **Aucune nouvelle distribution** : record et CID de la promotion Bluesky du
  01/12 relus sur le PDS ; quota hebdomadaire de cette plateforme déjà utilisé.
  Aucun post, contact ni relance ajouté. Prochaine priorité : rendre les erreurs
  des diagnostics finaux explicites dans le code de sortie du script.
- Preuves privées :
  `~/.hermes/workspaces/crabe-growth-evidence/2026-12-06/hub-update-script/`.

## Choisir un seul parcours — livraison du 08/12/2026

- **Une amélioration** : FAQ comparative de `/hermes/`. Les projets sont distingués,
  sans suggérer que les deux installations sont nécessaires. La phrase non étayée
  « Beaucoup installent les deux » disparaît ; téléchargement et configuration
  sont séparés. Un lien rejoint le choix par usage déjà présent dans le guide,
  sans nouvelle page ni duplication du comparatif. Prérequis, accès et budget rappelés.
- Accueils des deux documentations officielles relus en HTTPS 200. Trois nouveaux
  tests reproduisent les manques avant correction puis passent ; **582 tests Python
  réussis**, dont **104 tests hub**. Les trois nouveaux tests passent aussi sur les
  réponses HTTPS ; FAQ publiée strictement identique à la source.
- **276 références HTML locales contrôlées, zéro erreur**. Chrome sans JavaScript,
  local puis public, aux largeurs **1440, 1024, 390, 360 et 320 px** : ouverture
  de la FAQ et accès au guide au clavier, styles et absence de débordement vérifiés.
  Ceci ne constitue pas un essai d’installation des agents.
- Bureau inaccessible (`Resource deadlock avoided`) ; clone partagé en conflits
  préservé. Clone dédié hors Bureau synchronisé, sauvegarde et comparaison de
  production avant `python3 outils/deployer_openclaw.py`. **36 fichiers relus via
  FTP**, identiques aux sources. Seuls HTML Hermes et sa date de sitemap changent ;
  les deux ZIP, leurs membres et le manifeste SHA-256 sont inchangés.
- **Six URL de santé HTTP 200** ; contrôle élargi de **20 URL en 200**, dont les
  deux ZIP effectivement liés avec `?v=2`. CRC et SHA-256 conformes. **IndexNow
  HTTP 200** pour `/hermes/` : notification acceptée, pas preuve d’indexation.
- **Aucune distribution ajoutée** : journaux et PDS relus. Les 100 derniers records
  couvrent la semaine ; **12 publications automatiques déjà présentes le 08/12**,
  sans promotion distincte. Ne pas ajouter un treizième post. Le partage du 01/12
  n’a aucune réponse au contrôle AppView. Aucun compte, email, formulaire ou DM.
  Prochaine priorité : rendre explicites les échecs des diagnostics finaux du
  script de mise à jour OpenClaw, avec tests isolés avant publication.
- Preuves privées :
  `~/.hermes/workspaces/crabe-growth-evidence/2026-12-08/hub-choix-faq/`.

## Lire les diagnostics de mise à jour — livraison du 09/12/2026

- **Une amélioration** : section 6.3 du GUIDE OpenClaw alignée sur le script déjà
  corrigé par les autres missions des 8 et 9 décembre. Échec de `compose ps` ou
  des douze sondes : sortie non nulle en Docker ; diagnostics non bloquants en
  mode classique distingués. Confirmation refusée et code 0 ne prouvent pas une
  mise à jour. Pas de retour arrière automatique après un échec de diagnostic.
- Sonde manuelle dotée des mêmes délais que le script (connexion 2 s, transfert
  5 s). Limites par sonde distinguées du temps total ; liveness, readiness,
  version et réponse IA ne sont pas confondues. Sources officielles OpenClaw et
  curl relues en HTTPS 200. Aucun script, Compose, service ou cron modifié.
- Trois défauts documentaires reproduits avant correction ; quatre nouveaux
  tests passent ensuite (dont cohérence de l’archive). **Suite complète :
  615 tests Python réussis**. Huit contrôles du guide passent aussi sur les
  fichiers et le ZIP réellement téléchargés en HTTPS. Syntaxe Bash vérifiée ;
  **pas une mise à jour Docker réelle**, ni une restauration testée.
- Bureau inaccessible (`Resource deadlock avoided`) et clone partagé en conflits
  préservés. Déploiement par `python3 outils/deployer_openclaw.py` depuis le clone
  dédié hors Bureau, après synchronisation, sauvegarde et comparaison préalable.
  **36 fichiers relus via FTP**, identiques aux sources. Seuls GUIDE, ZIP OpenClaw
  et sa somme SHA-256 changent. Le déployeur recompresse le ZIP ; seul le contenu
  du membre GUIDE change. Autres sections du guide, scripts et ZIP Hermes inchangés.
- **Six URL de santé HTTP 200** ; contrôle élargi de **20 URL en 200**, dont le ZIP
  lié avec `?v=2`. CRC, membres et SHA-256 vérifiés. **IndexNow HTTP 200** pour le
  Markdown : notification acceptée, pas preuve d’indexation ou de croissance.
  Aucun HTML/CSS modifié.
- **Aucune nouvelle distribution** : le post du 09/12 à 10:23:50 UTC est déjà
  consigné ; URI et CID relus sur le PDS en HTTPS strict. Quotas quotidien et
  hebdomadaire Bluesky occupés. Publication existante :
  `at://did:plc:huj2ftwzvmbleul52lf6wjny/app.bsky.feed.post/3n4a5hik4wx2i`.
  Aucun nouvel envoi ni accès au mot de passe. Prochaine priorité : vérifier
  les conseils de dépannage avant réinstallation dans le guide OpenClaw.
- Preuves privées :
  `~/.hermes/workspaces/crabe-growth-evidence/2026-12-09/hub-diagnostics-guide/`.

## Triage : collecte sans lancement de réparation — livraison du 10/12/2026

- **Une amélioration** : début de la section 7 du GUIDE OpenClaw. La commande
  proposée devient `openclaw triage --non-interactive` ; le lancement interactif
  sans confirmation est distingué de la collecte. Suppression de la garantie
  infondée selon laquelle le diagnostic ne quitterait pas la machine sans accord.
  Permissions, modifications possibles, fournisseur distant et coûts sont explicités.
- Fichiers créés dans `logs/support/`, chemins absolus, relecture avant partage et
  absence de preuve de réparation sont expliqués. Tableau de dépannage livré
  séparément ce matin et sections suivantes conservés. Référence officielle
  triage relue en HTTPS 200, ainsi que doctor et dépannage ; syntaxe Bash vérifiée.
  **Aucun agent de réparation lancé**, aucune installation réelle testée ni modifiée.
- Trois défauts documentaires reproduits avant correction ; quatre nouveaux tests
  passent ensuite. **Suite complète : 621 tests Python réussis**. Les quatre
  nouveaux tests passent aussi sur le Markdown et le ZIP téléchargés en HTTPS.
- Bureau inaccessible (`Resource deadlock avoided`) et clone partagé en conflits
  préservés. Déploiement par `python3 outils/deployer_openclaw.py` depuis le clone
  dédié hors Bureau synchronisé, après sauvegarde et comparaison préalable.
  **36 fichiers relus via FTP**, identiques aux sources. Seuls GUIDE, ZIP OpenClaw
  et sa somme SHA-256 changent ; seul le contenu du membre GUIDE est modifié dans
  le ZIP recompressé par le déployeur. ZIP Hermes inchangé octet pour octet.
- **Six URL de santé HTTP 200** ; contrôle élargi de **20 URL en 200**, dont les
  téléchargements avec `?v=2`. CRC, membres et SHA-256 vérifiés. **IndexNow HTTP
  200** pour le Markdown : notification acceptée, pas preuve d’indexation.
  Aucun HTML/CSS, script de kit, Compose, service ni cron modifié.
- **Aucune nouvelle distribution** : la promotion Bluesky du 09/12 et son CID
  ont été relus sur le PDS en HTTPS strict ; quota hebdomadaire déjà occupé.
  Aucun post, contact ni relance ajouté. Prochaine priorité : vérifier le conseil
  de dépannage Node.js trop ancien, sans nouvelle promotion Bluesky cette semaine.
- Preuves privées :
  `~/.hermes/workspaces/crabe-growth-evidence/2026-12-10/hub-triage-confidentialite/`.

## Dépannage Node sans réinstallation réflexe — livraison du 11/12/2026

- **Une amélioration** : conseil « Node.js trop ancien » et section 7.3 du GUIDE
  OpenClaw. Identifier version et exécutable, distinguer terminal/service et
  runtime du conteneur, consulter les correctifs et contraintes SQLite amont.
  Le script du kit installe aussi OpenClaw et peut lancer l’onboarding : il
  n’est plus présenté comme une simple mise à jour Node. Sauvegarde avant
  correction, vérification après et limites des contrôles explicites.
- Trois documentations officielles relues en HTTPS 200 (Node, installation,
  Docker). Trois défauts reproduits avant correction ; quatre tests de
  régression passent ensuite, dont cohérence du ZIP. **631 tests Python réussis**.
  Les quatre nouveaux tests passent aussi sur le Markdown et le ZIP réellement
  téléchargés. Syntaxe des quatre scripts Bash inchangés vérifiée ; **pas une
  installation ni une mise à niveau Node/Docker réelle**.
- `git status` du Bureau bloqué jusqu’au délai de 60 s ; clone partagé en
  conflits préservé. Clone dédié hors Bureau propre puis synchronisé, sauvegarde
  et comparaison préalables à `python3 outils/deployer_openclaw.py`.
  **36 fichiers relus via FTP**, identiques après envoi. Seuls GUIDE, ZIP OpenClaw
  et sa somme SHA-256 changent ; seul le contenu du membre GUIDE est modifié.
  ZIP Hermes inchangé. Aucun HTML/CSS, script de kit, service ni cron modifié.
- **Six URL de santé HTTP 200** ; contrôle élargi de **20 URL en 200**, dont
  les ZIP avec `?v=2`. CRC, membres et SHA-256 conformes. **IndexNow HTTP 200**
  pour le Markdown : notification acceptée, pas preuve d’indexation ou de trafic.
- **Aucune nouvelle distribution** : journal synchronisé et promotion Bluesky du
  09/12 relue sur le PDS en HTTPS strict, URI/CID conformes. Quota hebdomadaire
  déjà occupé ; aucun nouveau post, contact ni relance. Prochaine priorité :
  vérifier le conseil de dépannage du port 18789 occupé.
- Preuves privées :
  `~/.hermes/workspaces/crabe-growth-evidence/2026-12-11/hub-node-depannage/`.


## Port occupé : identifier avant de modifier — mission du 12/12, livraison vérifiée le 14/12/2026

- **Une amélioration** : conseil « port 18789 occupé » et section 7.4 du GUIDE
  OpenClaw. Identifier le service existant avant de changer un port ou d’arrêter
  un processus ; distinguer installation classique, port publié Docker, port
  interne et tunnel SSH. Mapping du kit, contexte distant, origines du navigateur,
  sauvegarde et vérification après correction explicités. Aucun arrêt forcé ni
  ouverture publique proposé ; les autres sections du guide sont conservées.
- Sources officielles OpenClaw et Docker relues en HTTPS 200 ; options lsof
  recoupées avec son aide locale. Trois manques documentaires reproduits, puis
  quatre nouveaux tests réussis. **Suite complète : 636 tests Python réussis**.
  Le test Node existant est borné à sa propre section, sans retirer de contrôle.
  Les huit tests Node/port passent aussi sur les fichiers et le ZIP relus en
  HTTPS. Syntaxe des quatre scripts Bash inchangés vérifiée ; **pas une résolution
  de conflit réelle**, aucune installation, aucun port ni service actif modifié.
- Bureau inaccessible (`Resource deadlock avoided`) et clone partagé en conflits
  préservés. Clone dédié hors Bureau synchronisé, sauvegarde et comparaison avant
  `python3 outils/deployer_openclaw.py` ; **36 fichiers relus via FTP**, identiques
  après envoi. Seuls GUIDE, ZIP OpenClaw et sa somme SHA-256 changent. Seul le
  contenu du membre GUIDE change dans le ZIP ; ZIP Hermes inchangé. Aucun HTML,
  CSS, Compose, script de kit ou cron modifié.
- **Six URL de santé HTTP 200** ; contrôle élargi de **20 URL en 200**, dont les
  téléchargements avec `?v=2`. CRC, membres et SHA-256 conformes. **IndexNow HTTP
  200** pour le Markdown : notification acceptée, pas preuve d’indexation ou de
  croissance d’audience. Publication et relecture terminées le 14/12/2026.
- **Aucune distribution ajoutée** : promotion Bluesky du 09/12 relue sur le PDS
  en HTTPS strict, URI/CID/contenu conformes au journal. Aucun nouveau post,
  contact ni relance pour répéter ce partage. Prochaine priorité : contrôler le
  conseil « l’IA ne répond pas », en distinguant passerelle et fournisseur.
- Preuves privées :
  `~/.hermes/workspaces/crabe-growth-evidence/2026-12-12/hub-port-depannage/`.

## Aucune réponse IA : isoler le modèle — livraison du 14/12/2026

- **Une amélioration** : ligne « L’IA ne répond pas » et section 7.5 du GUIDE
  OpenClaw. Distinguer passerelle, fournisseur et messagerie avant modification ;
  inspecter le bon agent, en classique ou dans le conteneur déjà actif. État,
  appel réel et livraison séparés ; profils, réglage de conversation, quotas,
  facturation, erreurs amont et filtres du canal expliqués. Pas de sonde facturable
  ou de réparation lancée ; aucun secret, accès, service ou cron modifié.
- Cinq références officielles relues en HTTPS 200. Trois manques documentaires
  reproduits, puis quatre nouveaux tests réussis. **708 tests Python réussis**
  après fixation de `TMPDIR` au scratch Hermes : la première passe échouait dans
  les tests P9 sur le chemin temporaire macOS symbolique, sans changement du code
  P9. Le test du port est borné à sa section, tous ses contrôles conservés.
  Les huit tests modèle/port passent aussi sur les fichiers et le ZIP téléchargés.
  Syntaxe Bash des exemples et scripts vérifiée ; **pas une réparation réelle**.
- Bureau inaccessible (`Resource deadlock avoided`) et clone partagé en conflits
  préservés. Clone dédié hors Bureau synchronisé ; sauvegarde, comparaison Git
  et production avant `python3 outils/deployer_openclaw.py`. **36 fichiers relus
  via FTP**, identiques aux sources. Seuls GUIDE, ZIP OpenClaw et sa somme SHA-256
  changent ; seul le membre GUIDE change dans le ZIP. ZIP Hermes inchangé,
  autres sections du guide préservées. Aucun HTML/CSS ni script de kit modifié.
- **Six URL de santé HTTP 200** ; contrôle élargi de **20 URL en 200**, dont
  les ZIP avec `?v=2`. CRC, membres et SHA-256 conformes. **IndexNow HTTP 200**
  pour le Markdown : notification acceptée, pas preuve d’indexation ou de trafic.
- **Aucune distribution ajoutée** : la promotion Pack du 14/12 à 07:37 UTC,
  déjà consignée dans le journal, occupe le quota du jour et de Bluesky cette
  semaine. Record et CID relus sur le PDS en HTTPS strict :
  `at://did:plc:huj2ftwzvmbleul52lf6wjny/app.bsky.feed.post/3n4mghvaqiuv2`.
  Aucun nouveau post, contact ni relance. Prochaine priorité : vérifier le
  conseil de connexion Telegram de la section 8, sans toucher au bot actif.
- Preuves privées :
  `~/.hermes/workspaces/crabe-growth-evidence/2026-12-14/hub-modele-depannage/`.

## Telegram : accès privé vérifié, pas un jeton seul — livraison du 15/12/2026

- **Une amélioration** : conseil messagerie et section 8.1 du GUIDE OpenClaw.
  Configuration du bon canal/agent, sources du jeton, long polling et accès
  privés, demande reconnue par identifiant numérique, approbation sans promotion
  en propriétaire, puis contrôle de réception. DM, appareils, groupes et droits
  d’administration distingués ; confidentialité, outils et coût rappelés.
- Cinq références Markdown officielles lues en HTTPS 200 ; quatre liens HTML
  cités vérifiés en 200. Extraction web indisponible (403), lecture directe par
  curl utilisée. **Aucun bot, jeton, accès ou service actif modifié** : il s’agit
  d’une relecture documentaire, pas d’un test de connexion Telegram réel.
- Trois défauts documentaires reproduits avant correction ; quatre nouveaux
  tests réussis. **727 tests Python réussis**, TMPDIR fixé au scratch Hermes.
  Les quatre tests Telegram et les quatre tests de distribution passent aussi
  sur les fichiers et le ZIP réellement téléchargés. Syntaxe des quatre scripts
  Bash inchangés vérifiée ; autres sections et membres du ZIP préservés.
- Bureau inaccessible (`Resource deadlock avoided`) ; clone partagé en conflits
  préservé. Clone dédié hors Bureau propre puis synchronisé, sauvegarde et
  comparaison avant `python3 outils/deployer_openclaw.py`. **36 fichiers relus
  via FTP**, identiques aux sources. Seuls GUIDE, ZIP OpenClaw et sa somme SHA-256
  changent ; ZIP Hermes inchangé. Aucun HTML/CSS, Compose ou script de kit modifié.
- **Six URL de santé HTTP 200** ; contrôle élargi de **20 URL en 200**, dont
  les ZIP avec `?v=2`. CRC, membres et SHA-256 conformes. **IndexNow HTTP 200**
  pour le Markdown : notification acceptée, pas preuve d’indexation ou de trafic.
- **Aucune distribution ajoutée** : promotion Pack du 14/12 à 07:37 UTC relue
  sur le PDS en HTTPS strict ; quota hebdomadaire Bluesky déjà occupé. URI
  `at://did:plc:huj2ftwzvmbleul52lf6wjny/app.bsky.feed.post/3n4mghvaqiuv2`.
  Aucun nouveau post, contact ni relance. Prochaine priorité : vérifier le
  conseil d’audit de sécurité du kit, sans modifier une installation active.
- Preuves privées :
  `~/.hermes/workspaces/crabe-growth-evidence/2026-12-15/hub-telegram/`.

## Audit de sécurité : cible, sondes et corrections distinctes — livraison du 16/12/2026

- **Une amélioration** : point 11 de `securite.md` et renvoi du GUIDE OpenClaw.
  Même compte/profil/configuration, audit initial sans correction et commande dans
  le conteneur déjà actif. Lecture seule, sondes `--deep` (passerelle/plugins) et
  modifications `--fix` séparées ; sauvegarde, limites des corrections, constats
  masqués en JSON, secrets et recontrôle explicités. Autres points conservés.
- Trois références officielles relues et accessibles en HTTPS 200 (Security CLI,
  Running the security audit, Compose exec). **Pas un audit réel utilisateur** :
  aucune installation, aucun droit, service, bot ou secret actif modifié.
- Trois défauts documentaires reproduits, puis quatre nouveaux tests réussis.
  **750 tests Python réussis**, TMPDIR sur le scratch Hermes. Les quatre tests
  d’audit et les quatre tests de distribution passent aussi sur les fichiers et
  le ZIP téléchargés en HTTPS. Syntaxe Bash des exemples et quatre scripts du kit
  vérifiée, sans exécuter Docker ni OpenClaw.
- Bureau inaccessible (`Resource deadlock avoided`) et clone partagé en conflits
  préservés. Clone dédié hors Bureau propre puis synchronisé ; sauvegarde et
  comparaison avant `python3 outils/deployer_openclaw.py`. **36 fichiers relus
  via FTP**, identiques aux sources. Seuls GUIDE, securite, ZIP OpenClaw et sa somme
  SHA-256 changent ; seuls ces deux membres changent de contenu dans le ZIP.
  ZIP Hermes inchangé. Aucun HTML/CSS, Compose ou script de kit modifié.
- **Six URL de santé HTTP 200** ; contrôle élargi de **20 URL en 200**, dont
  les ZIP avec `?v=2`. CRC, membres et SHA-256 conformes. **IndexNow HTTP 200**
  pour les deux Markdown : notification acceptée, pas preuve d’indexation.
- **Aucune distribution ajoutée** : promotion Pack du 14/12 à 07:37 UTC relue
  sur le PDS en HTTPS strict, URI/CID conformes ; quota Bluesky hebdomadaire occupé.
  Aucun post, contact ni relance. Prochaine priorité : aligner le point 12 de la
  checklist sur les limites et vérifications réelles du script de sauvegarde.
- Preuves privées :
  `~/.hermes/workspaces/crabe-growth-evidence/2026-12-16/hub-audit-securite/`.

## Bonjour : désactivation locale, pas fermeture réseau — livraison du 17/12/2026

- **Une amélioration** : point 8 de `securite.md`. Correction de la fausse
  équivalence entre `minimal` et désactivation de Bonjour/mDNS : fragment JSON
  `off`, configuration du bon compte/profil, variable du processus distincte du
  JSON, application à chaud et recréation Docker distinguées. Limites explicites :
  wide-area DNS-SD, bind, ports, pare-feu et authentification restent séparés.
- Trois sources officielles relues en HTTPS 200 (Bonjour, exposition réseau,
  Compose restart). **Aucune installation ni diffusion réseau réelle testée**,
  aucun réglage, bot, service ou cron actif modifié. Les autres points, dont la
  sauvegarde livrée séparément ce matin, sont préservés.
- Trois défauts documentaires reproduits, puis **15 tests ciblés réussis**
  (mDNS, audit, sauvegarde et distribution). **12 tests réussis sur les fichiers
  et le ZIP réellement téléchargés**, sans reconstruction. Syntaxe des quatre
  scripts Bash inchangés vérifiée ; seul le membre `securite.md` change de contenu.
- **Suite globale non verte, sans masquer les échecs** : première passe de
  757 tests, un échec de durée curl (3,526 s au lieu du minimum attendu de 4 s).
  Les six tests timeout passent ensuite isolément. La seconde passe reproduit
  un autre échec de durée (1,127 s) et des erreurs P9 : `TMPDIR` n’avait pas été
  conservé entre appels et pointait sur le chemin macOS symbolique `/var/folders`.
  Résultat de cette seconde passe : 17 échecs et 62 erreurs. Aucun test supprimé
  ni assoupli ; cette livraison documentaire ne vaut pas validation globale.
- Bureau inaccessible (`Resource deadlock avoided`) ; clone partagé en conflits
  préservé. Clone dédié hors Bureau synchronisé, sauvegarde et comparaison avant
  `python3 outils/deployer_openclaw.py`. **36 fichiers relus via FTP**, identiques
  après envoi. Seuls checklist, ZIP OpenClaw et sa somme SHA-256 changent ; le
  déployeur recompresse le ZIP. ZIP Hermes inchangé, aucun HTML/CSS ni script modifié.
- **Six URL de santé HTTP 200** ; contrôle élargi de **20 URL en 200**, dont
  les ZIP avec `?v=2`. CRC, membres et SHA-256 conformes. **IndexNow HTTP 200**
  pour la checklist Markdown : notification acceptée, pas preuve d’indexation.
- **Aucune distribution ajoutée** : promotion Pack du 14/12 à 07:37 UTC relue
  sur le PDS en HTTPS strict, URI/CID conformes au journal ; quota hebdomadaire
  Bluesky déjà occupé. Aucun nouveau post, contact ni relance.
- Prochaine priorité technique : isoler les variations de durée et garantir le
  scratch explicite dans chaque recette globale ; prochain conseil à relire :
  SSH, vérification de l’accès de secours avant désactivation du mot de passe.
- Preuves privées :
  `~/.hermes/workspaces/crabe-growth-evidence/2026-12-17/hub-mdns/`.

## UFW : préserver l’accès avant activation — livraison du 18/12/2026

- **Une amélioration** : point 4 de `securite.md`. Retrait du bloc qui activait
  UFW et ouvrait systématiquement 22/80/443. Secours indépendant, port SSH réel,
  politique existante, simulation, IPv4/IPv6, pare-feu fournisseur et nouvelle
  connexion avant clôture expliqués. Les ports web restent conditionnels ; les
  limites Docker/UFW sont signalées sans présenter le bloc du point 5 comme universel.
  Le point SSH livré séparément ce matin et toutes les autres sections sont préservés.
- Trois références officielles Ubuntu/UFW/Docker relues en HTTPS 200 via curl
  après échec 403 de l’extracteur web. **Aucun pare-feu, port ou accès SSH actif
  modifié** : relecture documentaire, pas un test de filtrage utilisateur.
- Trois défauts reproduits avant correction ; quatre nouveaux tests réussis.
  **765 tests Python réussis**, `TMPDIR` explicitement fixé au scratch Hermes.
  **11 tests réussis sur les fichiers et le ZIP réellement téléchargés** ;
  CRC, membres, sommes SHA-256 et syntaxe des quatre scripts Bash vérifiés.
  Seul le membre `securite.md` change de contenu dans le ZIP OpenClaw.
- Bureau inaccessible (`Resource deadlock avoided`) ; clone partagé en conflits
  préservé. Clone dédié hors Bureau propre puis synchronisé ; sauvegarde et
  comparaison avant `python3 outils/deployer_openclaw.py`. **36 fichiers relus
  via FTP**, identiques aux sources. Seuls checklist, ZIP OpenClaw et sa somme
  SHA-256 changent ; ZIP Hermes inchangé. Aucun HTML/CSS ni script de kit modifié.
- **Six URL de santé HTTP 200** ; contrôle élargi de **20 URL en 200**, dont
  les ZIP avec `?v=2`. **IndexNow HTTP 200** pour la checklist Markdown :
  notification acceptée, pas preuve d’indexation ni de croissance d’audience.
- **Aucune distribution ajoutée** : promotion Pack du 14/12 relue sur le PDS
  via urllib avec `/etc/ssl/cert.pem`, URI/CID conformes au journal ; quota
  hebdomadaire Bluesky déjà occupé. Aucun nouveau post, contact ni relance.
  Prochaine priorité : vérifier le bloc Docker/DOCKER-USER du point 5, notamment
  son applicabilité au backend réseau, sans toucher à une installation active.
- Preuves privées :
  `~/.hermes/workspaces/crabe-growth-evidence/2026-12-18/hub-ufw/`.

## Docker : backend et publication avant filtrage — livraison du 23/12/2026

- **Une amélioration** : point 5 de `securite.md`. Retrait du bloc DOCKER-USER
  présenté à tort comme universel et de son attribution imprécise. Distinction
  iptables/nftables, réseaux bridge/autres modes, publication locale sur l’hôte
  et bind dans le conteneur, DNAT, IPv4/IPv6, routage direct, secours et vérifications
  externes. Aucun port web autorisé par défaut ni modification du pare-feu proposée
  à copier aveuglément. Renvoi du point 4 ajusté ; autres sections conservées.
- Quatre références officielles Docker relues en HTTPS 200. **Aucun pare-feu,
  accès SSH, conteneur ou service actif modifié** : relecture documentaire,
  pas une qualification réelle d’isolation réseau ou une installation multi-OS.
- Trois défauts documentaires reproduits, puis **15 tests ciblés réussis**
  (nouveau point Docker, UFW, SSH et distribution), également **15 réussis sur les
  fichiers et le ZIP téléchargés en HTTPS**. CRC, membres, sommes SHA-256 et
  syntaxe des quatre scripts Bash inchangés vérifiés.
- **Validation globale non acquise** : appel de suite complète interrompu par
  le runtime à 420 secondes, sans résultat final. Suite hub/kits/guides :
  **282 tests, deux échecs** des tests curl de réponse silencieuse (garde du banc
  déclenchée). Première invocation corrigée pour ajouter `tests` au PYTHONPATH ;
  aucun test supprimé ni assoupli. TMPDIR explicitement fixé au scratch Hermes.
  Les scripts de kit et ces tests timeout sont inchangés ; cause non isolée ici.
- Bureau inaccessible (`Resource deadlock avoided`) et clone partagé en conflits
  préservés. Clone dédié hors Bureau propre puis synchronisé ; sauvegarde et
  comparaison avant `python3 outils/deployer_openclaw.py`. **36 fichiers relus
  via FTP**, identiques aux sources. Seuls checklist, ZIP OpenClaw et sa somme
  SHA-256 changent ; seul le membre `securite.md` change de contenu dans le ZIP.
  ZIP Hermes inchangé. Aucun HTML/CSS, Compose, script de kit ou cron modifié.
- **Six URL de santé HTTP 200** ; contrôle élargi de **20 URL en 200**, dont
  les ZIP avec `?v=2`. **IndexNow HTTP 200** pour la checklist Markdown :
  notification acceptée, pas preuve d’indexation ni de croissance d’audience.
- **Aucune distribution ajoutée** : promotion Pack du 23/12 retrouvée dans le
  journal synchronisé et relue sur le PDS avec `urllib` et `/etc/ssl/cert.pem`,
  URI/CID conformes : `at://did:plc:huj2ftwzvmbleul52lf6wjny/app.bsky.feed.post/3n5dlcgbs67wk`.
  Quotas quotidien et hebdomadaire Bluesky occupés ; aucun post, contact ou relance.
- Prochaine priorité : isoler les échecs des tests curl sans en réduire les
  exigences ; prochain conseil du kit à relire : adresses de proxy de confiance.
- Preuves privées :
  `~/.hermes/workspaces/crabe-growth-evidence/2026-12-23/hub-docker-parefeu/`.

## Retour arrière (si besoin)

Le site payant d'origine existe encore dans le projet Cloudflare Pages : les
CNAME CF `@`/`www` peuvent être repointés vers `openclaw-france.pages.dev`
(proxied). L'ancien index payant est aussi dans l'historique git du dépôt
(commit `780dcfc`).
