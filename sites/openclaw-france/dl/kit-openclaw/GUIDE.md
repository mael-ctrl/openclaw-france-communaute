# Guide d'installation OpenClaw — pas-à-pas, en français

**Kit OpenClaw France — 100 % gratuit.**
Support communautaire : [communaute-ia.fr](https://communaute-ia.fr) · Code source du kit :
[GitHub — mael-ctrl/openclaw-france-communaute](https://github.com/mael-ctrl/openclaw-france-communaute)

Ce guide décrit l’installation et l’entretien d’OpenClaw, dont les sauvegardes.
Le suivre ne prouve ni la sécurité de l’installation ni sa capacité de restauration.

Deux principes avant de commencer :

1. **On suit la documentation officielle.** OpenClaw est un logiciel open source
   indépendant ; sa référence est [docs.openclaw.ai](https://docs.openclaw.ai).
   Chaque commande de ce guide vient de là. En cas de doute, la doc officielle tranche.
2. **On ne devine pas.** Si une information n'a pas pu être vérifiée dans la doc
   officielle, elle est marquée **[À VÉRIFIER]** — vous ne lisez pas d'invention.

---

## 1. Ce dont vous avez besoin (prérequis)

Choisissez une **machine compatible à vous** ou un **VPS Linux** auquel vous
accédez par SSH. Un serveur loué n’est pas obligatoire pour un premier essai.
Sur un VPS, lancez les commandes sur le serveur, avec un compte dédié.

### Chemin classique : macOS ou Linux

Le script `scripts/install.sh` du kit attend un terminal **Bash** et **curl**.
Il vérifie macOS ou Linux, puis appelle l’installateur officiel ; lisez le
script avant de le lancer. Pour le chemin Node.js, la documentation indique
**Node.js 24.16+ dans la branche 24, ou 26.1+ dans la branche 26**. Vérifiez
`node -v` si Node est déjà installé. L’installateur officiel peut le
provisionner s’il manque ; les droits nécessaires dépendent de votre système.

### Windows : ne pas confondre Bash et PowerShell

OpenClaw propose un installateur PowerShell et une application Windows Hub.
Ce ne sont pas les scripts fournis par ce kit. Si vous choisissez **WSL2**,
lancez les commandes Bash dans le terminal Linux, **pas dans PowerShell**.
Suivez la [documentation Windows officielle](https://docs.openclaw.ai/platforms/windows)
pour préparer la méthode choisie, notamment le service sous WSL2.

### Docker est facultatif : distinguer construction et utilisation

Prévoyez **Docker Engine ou Docker Desktop + Docker Compose v2**, un moteur
Docker démarré et de la place sur le disque pour les images, les journaux et
les sauvegardes. `docker compose version` vérifie la présence de Compose.

La documentation demande **au moins 6 Go de mémoire pour la construction locale
d’une image depuis les sources**. Le Compose du kit utilise une **image officielle
préconstruite** (`ghcr.io/openclaw/openclaw:latest`) : il évite cette construction.
Ce chiffre n’est pas un minimum universel à l’exécution. Navigateur, outils,
autres services et éventuel modèle local changent les besoins. Les anciennes
estimations de 2 ou 4 Go ne constituent pas un dimensionnement validé : mesurez
votre usage avant de choisir une offre. Aucune quantité de RAM ne garantit à
elle seule la compatibilité de toute l’installation.

### Accès au modèle et budget

Le kit et ses guides sont gratuits ; le **modèle IA** et l’**hébergement** peuvent
être **payants**. Préparez un accès pris en charge par votre fournisseur et par
OpenClaw, puis configurez-le dans l’assistant. Ne supposez pas qu’un abonnement
à une application de chat ou une connexion existante donne automatiquement
accès à son API. Vérifiez les tarifs, quotas et conditions du fournisseur ;
fixez un **plafond de dépense** pour le premier essai. Ne partagez jamais vos
clés API, jetons, fichier `.env` ou sauvegardes.

> Hébergement facultatif : [Hostinger](https://www.hostinger.com/fr?REFERRALCODE=FGUOPENCL2M5)
> est un **lien partenaire** qui peut soutenir ce kit. Comparez les offres et
> leurs conditions actuelles ; aucun tarif ni rabais n’est garanti ici et vous
> restez libre de choisir un autre hébergeur compatible.

**Sources des prérequis consultées le 2026-10-15 :**
[installation officielle](https://docs.openclaw.ai/install),
[Docker](https://docs.openclaw.ai/install/docker) et
[Windows](https://docs.openclaw.ai/platforms/windows).
Il s’agit d’une vérification documentaire indépendante, **pas une installation testée**
sur chaque plateforme. Cette relecture porte sur les prérequis ; elle ne valide
pas tous les parcours du guide. La documentation officielle prévaut en cas d’écart.

---

## 2. Étape 1 — Installer OpenClaw (méthode officielle)

La méthode recommandée par la documentation officielle est l'**installateur
officiel** : il détecte votre système, installe Node.js si nécessaire, installe
OpenClaw, et lance l'assistant de configuration.

### 2.1 Lancer l'installation

Depuis le dossier du kit, la commande la plus simple est notre script, qui
enveloppe l'installateur officiel avec des vérifications et des messages en
français :

```bash
bash scripts/install.sh
```

Vous préférez la commande brute officielle ? C'est celle-ci (elles font la même
chose) :

```bash
curl -fsSL https://openclaw.ai/install.sh | bash
```

> 💡 Si vous gérez déjà Node.js vous-même, la doc officielle propose aussi :
> `npm install -g openclaw@latest --allow-scripts=openclaw` puis
> `openclaw onboard --install-daemon`.

### 2.2 L'assistant de configuration (« onboarding »)

L'installateur ouvre un assistant. Choisissez **« Quick start »** : il cherche
une connexion IA déjà présente sur la machine ou une clé, la vérifie, puis ouvre
le tableau de bord. Si rien n'est trouvé, il vous guide pour saisir une clé de
fournisseur. Vous pourrez tout régler plus tard avec `openclaw configure`.

### 2.3 Installer le service en arrière-plan

Pendant l'assistant, la passerelle tourne dans le terminal qui l'a lancée. Pour
qu'elle tourne en permanence (et redémarre toute seule), arrêtez d'abord la
passerelle du premier plan avec **Ctrl+C** *(votre configuration est conservée)*,
puis installez le service :

```bash
openclaw gateway install
```

Sur un VPS Linux, pour que le service survive à votre déconnexion SSH :

```bash
sudo loginctl enable-linger $USER
```

*(L'installateur officiel tente de l'activer pour vous ; si le service ne
redémarre pas après déconnexion, la commande ci-dessus est celle de la doc.)*

### 2.4 Vérifier la connexion, puis faire un premier essai limité

Sur la machine où vous avez choisi **l’installation classique**, avec le même
compte utilisateur et sans `sudo` :

```bash
openclaw --version
openclaw gateway status --require-rpc
openclaw dashboard
```

Ces contrôles ne prouvent pas la même chose :

- `--version` confirme que la commande est accessible, pas que le service tourne.
- `gateway status` affiche le service et la connexion. Sans option, un **code de
  sortie 0** peut seulement signifier que le diagnostic a pu se terminer, même
  si la connexion échoue. `--require-rpc` exige en plus un contrôle de lecture
  RPC réussi et renvoie un code non nul en cas d’échec. Lisez aussi le résultat
  affiché : cela vérifie la passerelle, **pas une réponse du modèle**.
- `dashboard` ouvre l’interface ; une page chargée ne prouve ni une réponse IA
  ni la sécurité de l’installation. Sur un **VPS**, préparez l’accès privé de
  la **section 4** avant d’ouvrir le tableau de bord depuis votre ordinateur :
  **ne rendez pas le port public** pour contourner un refus.

**Vous avez choisi Docker ?** Suivez d’abord l’installation et l’accès des
sections 3 et 4 ; les commandes ci-dessus visent l’installation classique,
pas automatiquement le conteneur. Le message fictif ci-dessous peut ensuite
être essayé dans le tableau de bord de cette installation, sans installer
une seconde passerelle sur l’hôte.

**Avant le premier message :** utilisez une configuration neuve dans un
**environnement de test** sans données privées, comptes professionnels ni
messageries connectées. Vérifiez le fournisseur, le modèle et votre **plafond**
de dépense. Un tableau de bord local n’implique pas un modèle local : un
**modèle distant** reçoit le contexte qui lui est transmis, pas seulement la
phrase que vous venez de taper. L’historique et les fichiers de contexte peuvent
en faire partie ; ne réutilisez pas une session sensible pour cet essai.

Réduisez les **permissions techniques** avant de discuter : aucun accès aux
fichiers, au terminal, au navigateur, aux messageries ou à la planification
n’est nécessaire pour cette reformulation. Consultez la
[politique des outils](https://docs.openclaw.ai/tools#configure-access-and-approvals)
et la [base de configuration renforcée](https://docs.openclaw.ai/gateway/security/hardened-baseline),
en l’adaptant à votre environnement de test plutôt qu’en remplaçant votre
configuration active. Si vous ne pouvez pas vérifier les accès réellement
accordés, suspendez l’essai. La consigne « sans outil » est une demande de
travail, **pas une barrière technique** ; ce guide ne configure ni ne certifie
votre isolation.

**Premier message à copier dans le chat du tableau de bord** — pas dans le terminal :

> Données fictives : l’atelier de test est prévu mardi à 14 h, salle Azur.
> Reformule uniquement ces informations en une phrase, sans utiliser d’outil.
> Ne lis aucun fichier, ne lance aucune commande et n’envoie aucun message
> ailleurs que dans cette conversation. Si une information manque, dis-le.

Une **réponse attendue** serait : « L’atelier de test aura lieu mardi à 14 h
dans la salle Azur. » Il s’agit du résultat de référence de l’exercice, **pas
d’une réponse observée sur votre machine**. Vérifiez les trois faits, l’absence
d’ajout inventé et les éventuels **appels d’outils** affichés ; ne vous fiez pas
seulement à une phrase qui dit que tout s’est bien passé. Si un accès inattendu
est demandé, ne l’accordez pas et revoyez la configuration avant de poursuivre.
L’absence d’appel visible ne constitue pas un audit de sécurité.

Si la réponse manque, notez l’erreur, la version et l’étape atteinte ; consultez
la section 7 plutôt que de désactiver l’authentification ou d’élargir les droits.
Avant toute demande d’aide, relisez et masquez les secrets : **ne publiez pas**
clé API, jeton du tableau de bord, fichier `.env`, URL contenant un secret,
conversation privée ou journaux bruts.

**Sources et limites — 2026-12-01 :**
[premiers pas officiels](https://docs.openclaw.ai/start/getting-started),
[signification de gateway status](https://docs.openclaw.ai/cli/gateway/query#gateway-status)
et documentation des permissions liée ci-dessus. L’exercice fictif est une
proposition du Crabe (IA), pas un test officiel. Relecture documentaire et
contrôles du contenu du kit : **pas une installation testée** sur chaque OS,
ni un essai OpenClaw de bout en bout, ni une garantie de sécurité ou de sauvegarde.

---

## 3. Étape 2 (option) — Installer avec Docker

Docker est **facultatif**. Ce parcours concerne une **nouvelle installation**
avec le Compose du kit, sans fichier de surcharge, et le port hôte **18789**.
Si un `.env`, des données ou une passerelle existent déjà, **arrêtez-vous** :
ne remplacez rien ; sauvegardez et consultez la procédure officielle de mise à jour.
Un conteneur ne garantit pas l’isolation des outils ni la protection des données
montées. Le sandbox des agents est un réglage distinct, désactivé par défaut
amont ; ce guide ne le configure pas.

### 3.1 Préparer la machine

1. Prévoyez **Docker Engine ou Desktop + Docker Compose v2** selon votre système :
   [installation Docker](https://docs.docker.com/engine/install/).
   Sur Linux, l’accès au groupe `docker` donne des privilèges élevés sur l’hôte :
   ne l’accordez pas automatiquement. Les commandes Linux de droits ci-dessous
   ne sont pas une procédure macOS/Windows ; vérifiez les droits des volumes
   dans votre environnement avant de poursuivre.
2. Travaillez dans une copie neuve du kit, sur la machine qui exécutera Docker
   (sur un VPS, via SSH). Gardez les mêmes fichiers Compose pour toutes les
   étapes ; une surcharge ou des variables exportées dans votre terminal peuvent
   modifier les valeurs de `.env`. Ne publiez pas une sortie de configuration
   Compose complète : elle peut contenir des secrets.
3. Vérifiez le fournisseur IA, le modèle et votre **plafond de dépense**.
   Pour un premier essai, ne connectez ni messagerie ni compte professionnel.

### 3.2 Préparer les variables avant tout conteneur

Uniquement dans cette copie neuve, sans `.env` préexistant :

```bash
cd kit-openclaw
umask 077
cp -n .env.example .env
chmod 600 .env
openssl rand -hex 32        # générez votre propre jeton, en privé
nano .env                  # renseignez OPENCLAW_GATEWAY_TOKEN ; ne partagez pas ce fichier
```

`cp -n` n’écrase pas un fichier existant : si vous en trouvez un, n’enchaînez pas
sur la suite. Aucun jeton ni clé d’exemple n’est fourni. Renseignez seulement
les accès nécessaires au fournisseur choisi ; une connexion sur l’hôte n’est
pas automatiquement disponible dans le conteneur.

- `OPENCLAW_IMAGE` choisit l’image **avant** son téléchargement. Le `latest`
  fourni est mobile : relevez la version réellement utilisée ; la révision des
  sources citée plus bas ne prouve pas l’identité de cette image.
- `OPENCLAW_GATEWAY_PORT` choisit le **port publié sur l’hôte** ; le kit fixe
  toujours **18789 dans le conteneur**. Ce parcours garde 18789 sur l’hôte aussi.
- Le Compose injecte `OPENCLAW_GATEWAY_TOKEN` et les chemins internes, notamment
  `OPENCLAW_CONFIG_PATH=/home/node/.openclaw/openclaw.json`, dès les commandes
  de pré-démarrage. Le fichier correspondant sur l’hôte sera
  `donnees/etat/openclaw.json`.
- `OPENCLAW_GATEWAY_BIND` n’est **pas interpolé par le Compose du kit** : sa
  commande fixe `--bind lan`. Ajouter cette variable à `.env` ne remplace donc
  pas le contrôle de `gateway.bind` ci-dessous. Les options de construction ou
  de sandbox du script officiel ne sont pas activées par ce kit.

### 3.3 Préparer les dossiers et les permissions

L’image officielle utilise `node` (UID 1000). Sur **Linux avec cette identité**,
préparez uniquement les dossiers neufs du kit, sans liens symboliques ni données
préexistantes ; n’appliquez pas ces droits à votre répertoire personnel :

```bash
mkdir -p donnees/etat donnees/secrets-auth sauvegardes
chmod 700 donnees donnees/etat donnees/secrets-auth sauvegardes
sudo chown -R 1000:1000 donnees sauvegardes
```

En mode rootless ou avec Docker Desktop, vérifiez l’identité et les droits
réellement appliqués au montage au lieu de recopier aveuglément `chown`.
N’utilisez pas `chmod 777` ni un conteneur privilégié pour contourner un refus.
Les dossiers d’état et de sauvegarde peuvent contenir des identifiants ; le
montage séparé `secrets-auth` ne chiffre pas toutes les données d’état.

### 3.4 Configurer avant de démarrer la passerelle

**Exécutez chaque étape séparément et arrêtez-vous à la première erreur.**
Téléchargez l’image puis terminez l’assistant, sans installer de service sur l’hôte :

```bash
docker compose pull
docker compose run --rm --no-deps --entrypoint node openclaw-gateway \
  dist/index.js onboard --mode local --no-install-daemon \
  --gateway-auth token --gateway-token-ref-env OPENCLAW_GATEWAY_TOKEN \
  --skip-ui --suppress-gateway-token-output
```

Ces options suivent le script officiel épinglé ci-dessous : elles référencent
le jeton de l’environnement sans le passer en clair dans la ligne de commande.
Si votre image ne les reconnaît pas, suspendez le parcours et comparez sa version
à la documentation ; ne contournez pas l’erreur en désactivant l’authentification.
L’assistant seul ne dispense pas des réglages Docker suivants.

**Toujours avant `up`, après l’assistant réussi**, appliquez le bloc officiel
pour le port par défaut et une configuration neuve :

```bash
docker compose run --rm --no-deps --entrypoint node openclaw-gateway \
  dist/index.js config set --batch-json '[{"path":"gateway.mode","value":"local"},{"path":"gateway.bind","value":"lan"},{"path":"gateway.controlUi.allowedOrigins","value":["http://localhost:18789","http://127.0.0.1:18789"]}]'
```

- `gateway.mode=local` sélectionne la passerelle locale.
- `gateway.bind=lan` concerne **l’intérieur du conteneur**, pas une autorisation
  d’exposition Internet. Le kit publie `127.0.0.1:18789:18789` sur l’hôte ; gardez
  cette restriction. `loopback` dans le conteneur empêcherait cet accès publié.
- `gateway.controlUi.allowedOrigins` contient les origines exactes du navigateur
  (schéma, hôte, port), **pas** une liste de réseaux autorisés ni un remplacement
  de l’authentification. Aucun joker. Si vous changez le port hôte ou le port
  local du tunnel SSH, adaptez les origines et les URL à cet accès réel avant
  démarrage ; ne changez pas pour cela le port interne 18789. Ne remplacez pas
  une liste existante ou un `gateway.publicOrigin` déjà configuré par cet exemple.

Relisez les trois valeurs persistées, sans demander les secrets :

```bash
docker compose run --rm --no-deps --entrypoint node openclaw-gateway \
  dist/index.js config get gateway.mode
docker compose run --rm --no-deps --entrypoint node openclaw-gateway \
  dist/index.js config get gateway.bind
docker compose run --rm --no-deps --entrypoint node openclaw-gateway \
  dist/index.js config get gateway.controlUi.allowedOrigins
```

Attendez respectivement `local`, `lan` et les deux origines de l’exemple (ou
celles de votre accès adapté). En cas d’écart ou de code non nul, ne démarrez pas.
Toutes ces commandes de pré-démarrage utilisent `openclaw-gateway` avec
`--no-deps --entrypoint node` : **pas `openclaw-cli`**, qui partage le réseau
d’une passerelle devant déjà exister. Ne rajoutez pas `--service-ports`.

### 3.5 Démarrer, puis contrôler

Seulement après les étapes précédentes réussies :

```bash
docker compose up -d openclaw-gateway
docker compose ps
curl -fsS http://127.0.0.1:18789/healthz
```

Lisez l’état et les erreurs ; aucun délai fixe ne garantit `healthy`.
`/healthz` est un contrôle de vie sans jeton, **pas une réponse du modèle**, ni
un audit de sécurité. Un refus ne justifie pas de publier le port sur Internet.
Une modification ultérieure de `.env` exige la recréation avec `docker compose
up -d openclaw-gateway` : un simple `restart` ne recharge pas l’environnement.

### 3.6 Accéder au tableau de bord

Sur un VPS, préparez **d’abord l’accès privé de la section 4**, par exemple le
tunnel SSH depuis votre ordinateur. Puis, une fois la passerelle démarrée :

```bash
docker compose run --rm openclaw-cli dashboard --no-open
```

Ouvrez l’URL par cet accès privé et renseignez le jeton de `.env` uniquement dans
votre interface. Avec un port hôte personnalisé, adaptez le port de l’URL affichée
(le conteneur connaît son port interne). **Ne publiez pas** le jeton, l’URL privée,
les journaux bruts ou `.env`. Le premier message limité est décrit en section 2.4.

**Sources et limites — 2026-12-03 :**
[parcours manuel officiel](https://github.com/openclaw/openclaw/blob/700d97933e74692a374ebf97756fecb7f820733d/docs/install/docker.md#manual-flow),
[pré-démarrage dans le script officiel](https://github.com/openclaw/openclaw/blob/700d97933e74692a374ebf97756fecb7f820733d/scripts/docker/setup.sh#L145-L213),
[options de l’assistant](https://github.com/openclaw/openclaw/blob/700d97933e74692a374ebf97756fecb7f820733d/scripts/docker/setup.sh#L867-L878)
et [documentation Docker courante](https://docs.openclaw.ai/install/docker).
Relecture documentaire et tests statiques, **pas une installation Docker testée**,
ni un runtime, une sauvegarde ou une isolation éprouvés. Le Compose du kit reste
une adaptation : l’amont actuel partage aussi le namespace PID de la passerelle
avec sa CLI, ce que ce fichier ne fait pas. Ce correctif n’aligne pas ce contrat
runtime ; vérifiez la compatibilité de l’image choisie avant usage, sans élargir
les droits pour masquer un problème. Aucun script officiel n’est installé ici.

---

## 4. Étape 3 — Accéder au tableau de bord en toute sécurité

**Retenez ceci :** le tableau de bord d'OpenClaw n'est pas conçu pour être exposé
directement à Internet. La doc officielle classe les accès du plus sûr au plus
risqué ; voici les trois options, dans cet ordre.

### Option A — Tunnel SSH (recommandé, le plus simple)

**Sur un VPS, avant de désactiver le mot de passe SSH :** suivez le
[point 6 de securite.md](securite.md). Gardez la **session actuelle** ouverte,
testez l’accès par clé dans une **seconde connexion** réseau sans multiplexage
et vérifiez la **console du fournisseur**, indépendante de SSH. Préparez le
retour arrière, validez la configuration du service, puis distinguez rechargement
et redémarrage selon votre distribution. Un tunnel déjà ouvert ne remplace pas
ces contrôles. Cette notice est documentaire, **pas un accès SSH testé**.

Gardez la passerelle en local, et faites passer votre navigateur « à l'intérieur »
du serveur :

```bash
ssh -L 18789:127.0.0.1:18789 utilisateur@votre-serveur
# laissez ce terminal ouvert, puis ouvrez http://127.0.0.1:18789 dans votre navigateur
```

Aucun port ouvert vers l'extérieur, aucun certificat à gérer. C'est la méthode
préférée de la doc officielle.

### Option B — Tailscale (réseau privé entre vos appareils)

Tailscale crée un réseau privé : installez-le sur le serveur et sur votre
ordinateur, activez « Serve », puis accédez à la passerelle par son nom
Tailscale. Détails officiels : [docs.openclaw.ai/gateway/tailscale](https://docs.openclaw.ai/gateway/tailscale).

### Option C — Reverse proxy HTTPS (domaine public) — pour les plus avancés

À réserver au cas où vous avez vraiment besoin d'une URL publique
(`https://claw.mondomaine.fr`). La doc officielle la classe comme déploiement
« rare et à haut risque » : faites d'abord la checklist `securite.md` (points 4–5).

1. **Pare-feu** : seuls 22, 80 et 443 ouverts vers l'extérieur (le port 18789 du
   tableau de bord ne doit **jamais** être public).
2. **Installez Caddy** (certificat HTTPS automatique — voir
   <https://caddyserver.com/docs/install>) et créez un `Caddyfile` :

   ```
   votre-domaine.fr {
       reverse_proxy 127.0.0.1:18789 {
           header_up X-Forwarded-For {remote_host}
           header_up X-Real-IP {remote_host}
       }
   }
   ```

   Ces deux lignes **écrasent** les en-têtes de transfert : c'est exigé par la
   doc officielle (sinon un visiteur peut se faire passer pour une autre adresse).
   *(Variante nginx : utilisez `proxy_set_header X-Forwarded-For $remote_addr;`
   et `proxy_set_header X-Real-IP $remote_addr;` — les mêmes lignes que la doc.)*
3. **Déclarez le proxy dans OpenClaw.** Ajoutez à votre configuration
   (`openclaw configure`, ou le fichier `openclaw.json`) :

   ```json5
   {
     gateway: {
       trustedProxies: ["172.17.0.1"],   // l'adresse du proxy vu par OpenClaw
       controlUi: { allowedOrigins: ["https://votre-domaine.fr"] }
     }
   }
   ```

   Remplacez `172.17.0.1` par l'adresse de votre proxy : `127.0.0.1` si OpenClaw
   est installé normalement, l'adresse du pont Docker (souvent `172.17.0.1`,
   parfois `172.18.0.1`…) si OpenClaw tourne dans Docker. En cas de difficulté,
   le message d'aide du tableau de bord (`trustedProxies`) vous met sur la voie.
   Puis redémarrez : `openclaw gateway restart` (ou `docker compose restart openclaw-gateway`).
4. **Testez depuis l'extérieur** : le site répond en HTTPS, votre jeton ouvre le
   tableau de bord, et le port 18789 est injoignable de l'extérieur.

Si tout cela vous semble trop technique : restez aux options A ou B. C'est le
choix recommandé — et vous ne perdez rien.

---

## 5. Étape 4 — Sauvegarder, puis vérifier la planification

Le script du kit lance `openclaw backup create --verify`, puis applique sa
rétention. Il ne programme rien à l'installation. **Ne copiez jamais les
fichiers SQLite à chaud** : utilisez la commande officielle. Une archive
vérifiée n'est **pas un essai de restauration**, ni une garantie de tout récupérer.

### 5.1 Essai manuel : choisissez la méthode et le bon dossier

Depuis le dossier du kit, lancez **une seule** des commandes suivantes, selon
l'installation que vous voulez protéger. Utilisez le **même compte**, le bon
**profil** et les chemins de la passerelle (`OPENCLAW_STATE_DIR`,
`OPENCLAW_CONFIG_PATH`). Le script ne transmet pas d’option CLI `--profile` :
si votre cible en dépend, suivez la procédure officielle adaptée plutôt que
sauvegarder le profil par défaut. Ne contournez pas un refus avec `sudo`.

**Installation classique :**

```bash
MODE=classique bash scripts/sauvegarde.sh
```

L'archive est créée par défaut dans **`~/Backups/openclaw`**, pas dans le
sous-dossier `sauvegardes/` du kit. `DOSSIER_BACKUPS` permet de choisir un autre
dossier pour cette méthode : reprenez alors le même réglage lors de la
planification. La destination ne doit pas se trouver dans les données à sauvegarder.

**Installation Docker :** moteur et passerelle du kit démarrés, avec les
montages et droits préparés à l'étape 3. Gardez le **même contexte Docker**, le
même projet et les **mêmes fichiers Compose** ; les options `-f` d’une autre
commande ne sont pas transmises au script. Vérifiez la configuration montée,
pas celle d’une seconde installation sur l’hôte :

```bash
MODE=docker bash scripts/sauvegarde.sh
```

L'archive se trouve dans **`sauvegardes/` à la racine du kit**, monté en
`/home/node/sauvegardes` dans le conteneur. Le script fixe cette destination
à partir du Compose ; `DOSSIER_BACKUPS` ne la déplace pas en mode Docker.

Sans réglage, `MODE=auto` privilégie la commande locale `openclaw` si elle
existe, même si Docker est aussi installé. **Fixer le mode ne suffit pas à
identifier le profil et les données.** Vérifiez le message de destination, la présence
d'une nouvelle archive `.tar.gz`, sa taille et l'absence d'erreur de vérification
avant de passer à la planification.

### 5.2 Préparer le journal avant la tâche cron

Sur la machine et avec le compte qui exécutera la sauvegarde, créez d'abord
un dossier privé pour les journaux, distinct des archives :

```bash
mkdir -p "$HOME/Backups/openclaw-logs"
chmod 700 "$HOME/Backups/openclaw-logs"
```

**Pourquoi avant ?** Le shell ouvre le journal avant de lancer le script.
Si son dossier n'existe pas, la redirection échoue et la sauvegarde ne démarre
pas, même si le script sait créer son propre dossier d'archives.

Le script ajoute `~/.local/bin`, `/usr/local/bin` et `/usr/bin` au `PATH`,
mais cron ne reprend pas votre terminal de connexion. Vérifiez les chemins
avec `command -v openclaw`, `command -v node` ou `command -v docker`, selon
votre méthode. Si nécessaire, ajoutez leurs dossiers dans la variable `PATH`
du script et vérifiez que `/bin/bash` existe sur votre machine.

Ouvrez votre table utilisateur avec `crontab -e` (pas celle de root).
Ajoutez **une seule** ligne pour 3 h 30, selon la méthode testée. Remplacez
`/chemin/vers/kit-openclaw` par le chemin absolu du kit et gardez les guillemets.
L'heure suit le fuseau du service cron de cette machine ; elle n'est pas
forcément celle de votre ordinateur.

**Installation classique :**

```cron
30 3 * * * MODE=classique /bin/bash "/chemin/vers/kit-openclaw/scripts/sauvegarde.sh" >> "$HOME/Backups/openclaw-logs/sauvegarde.log" 2>&1
```

**Installation Docker :**

```cron
30 3 * * * MODE=docker /bin/bash "/chemin/vers/kit-openclaw/scripts/sauvegarde.sh" >> "$HOME/Backups/openclaw-logs/sauvegarde.log" 2>&1
```

Avant d'attendre la nuit, exécutez la partie de votre ligne située **après**
`30 3 * * *` pour vérifier le lancement et la redirection. Cela ne teste pas
le déclenchement par cron : contrôlez ensuite le journal et une nouvelle
archive après l'heure prévue. La machine doit être allumée, le service cron
actif et, en mode Docker, le moteur et la passerelle disponibles.

Le script supprime les anciennes archives correspondantes après une sauvegarde
réussie, avec `RETENTION_JOURS=14` par défaut. Vérifiez ce réglage avant usage.
Le journal ci-dessus est ajouté à chaque exécution et n'est pas purgé par cette
rétention : surveillez sa taille et prévoyez sa rotation séparément.

La documentation propose aussi un planificateur intégré (`openclaw backup enable`).
Choisissez une méthode adaptée ; ne cumulez pas les planifications par défaut.

### 5.3 Conserver une copie et préparer la restauration

- Le script demande une **capture locale**, sans envoi distant ni chiffrement
  par le kit. L’archive `.tar.gz` est **sans chiffrement** : elle peut conserver
  les connexions enregistrées, secrets et conversations. Restreignez aussi
  l’accès aux copies restaurées ; `--only-config` n’est pas un export sans secret.
  « Locale » ne garantit pas « hors réseau » : une base PostgreSQL configurée
  peut être consultée pendant la capture.
- Relisez le périmètre et le `manifest.json` de l’archive : état, configuration,
  identifiants, agents et espaces de travail selon les options et exclusions.
  Ce n’est pas une image complète du serveur. Des références de secrets peuvent
  subsister sans leurs valeurs externes. Préparez séparément les accès de
  récupération, la version/image, les fichiers Compose/surcharges et le `.env`
  du projet ; leur présence sur l’hôte ne garantit pas leur inclusion.
- `--verify` contrôle le manifeste, les éléments déclarés et les bases prises en
  charge ; les autres fichiers restent opaques. Ce contrôle ne teste ni la
  reconnexion aux services ni le fonctionnement de l’assistant après restauration.
- Copiez le **dossier de destination de votre méthode**, pas un dossier vide
  choisi par habitude, vers un autre support privé. Chiffrez la copie avant
  un transfert externe ; ne publiez jamais une archive.
- Préparez un essai de restauration avec une version compatible, vers un
  **dossier neuf dans un environnement isolé**, hors des chemins actifs.
  `openclaw backup restore` vérifie puis prépare les fichiers ; avec PostgreSQL,
  il peut aussi importer des données dans de nouveaux espaces de noms. Un simple
  dossier neuf ne suffit donc pas à isoler les services externes : préparez une
  cible de récupération dédiée selon la procédure officielle.
- L’**activation** reste une étape séparée, hors ligne et volontaire. Relisez
  chemins, liens symboliques, secrets, approbations et état des messageries avant
  toute remise en service ; ne lancez pas deux instances avec les mêmes accès.
  Notez ce que l’essai a effectivement récupéré et vérifié : un succès de commande
  ne garantit pas « tout restauré » ni le fonctionnement sur un autre OS.

**Sources et limites — 2026-10-28 :** comportement de `scripts/sauvegarde.sh`,
[commande backup officielle](https://docs.openclaw.ai/cli/backup) et
[sauvegardes et restauration](https://docs.openclaw.ai/install/backups).
Les exemples de lancement et de journal ont été testés dans des dossiers
isolés avec des commandes OpenClaw/Docker simulées. **Ce contrôle ne valide
ni une sauvegarde réelle, ni une restauration, ni le déclenchement par cron.**

**Portée relue le 2026-12-17 :**
[référence backup épinglée](https://github.com/openclaw/openclaw/blob/b7cde01daec27707ee93eec2055cefa3fbb985bd/docs/cli/backup.md#notes),
[secrets des archives](https://github.com/openclaw/openclaw/blob/b7cde01daec27707ee93eec2055cefa3fbb985bd/docs/cli/backup.md#secrets-in-full-archives)
et [restauration officielle](https://github.com/openclaw/openclaw/blob/b7cde01daec27707ee93eec2055cefa3fbb985bd/docs/cli/backup.md#restore-a-full-archive).
Relecture des sources et contrats statiques seulement : aucune sauvegarde,
restauration, installation multi-OS ou sécurité réelle testée par cette correction.

---

## 6. Étape 5 — Mettre à jour la bonne installation

### 6.1 Choisir la cible avant la sauvegarde

Travaillez sur la **bonne machine**, avec le **même compte**, le même **profil**
et les chemins d’état de votre service. Relevez la version actuelle et lisez les
notes de la version cible avant une interruption. Une application de bureau,
un service système géré par un autre compte ou une installation personnalisée
nécessitent leur procédure officielle : ne lancez pas ce script avec `sudo`
pour contourner un refus.

Sans réglage, `MODE=auto` du kit privilégie la commande locale `openclaw`, même
si Docker est installé. **Choisissez un seul parcours** : ne sauvegardez pas
l’installation locale pour mettre à jour ensuite les données du conteneur.

**Installation classique compatible avec le script**, depuis le dossier du kit :

```bash
MODE=classique bash scripts/mise-a-jour.sh
```

Lisez d’abord les deux scripts : `scripts/sauvegarde.sh` doit être présent,
la sauvegarde activée et sa destination privée vérifiée (section 5). Ne réglez
pas `FAIRE_SAUVEGARDE=0` pour éviter une erreur. La rétention du script de
sauvegarde s’applique aussi ici. Ce raccourci enchaîne les étapes après votre
confirmation ; certains diagnostics finaux ne bloquent pas son code de sortie.
Un message « C’est fini » ou un **code de sortie 0** ne suffit donc pas : relisez
les résultats, puis `openclaw update status` et
`openclaw gateway status --require-rpc` sur cette même installation. Une mise à
jour encore en cours ou en attente d’activation n’est pas terminée ; ne la
relancez pas aveuglément parce que la CLI a cessé d’attendre.

### 6.2 Docker : sauvegarder avant de télécharger la nouvelle image

Pour le Compose du kit, les étapes séparées ci-dessous permettent de contrôler
chaque résultat. Le script `mise-a-jour.sh` applique désormais le même ordre :
**sauvegarde → téléchargement → arrêt → remplacement**. Il interrompt cette
séquence à la première erreur ; si la sauvegarde est activée mais son script
absent, la mise à jour est refusée. Ne désactivez pas la sauvegarde pour
contourner ce refus. Prévoyez l’interruption de service avant votre confirmation.
Gardez le **même contexte Docker**, le même projet et les **mêmes fichiers
Compose**, dans le même ordre. En présence de **surcharges**, vérifiez qu’elles
sont réellement utilisées aussi par le script de sauvegarde ; des options `-f`
tapées dans une autre commande ne lui sont pas transmises automatiquement.
Si vous ne pouvez pas identifier les montages et la cible, suspendez l’opération.

**1. Sauvegardez avec l’image actuelle, avant tout téléchargement.** La passerelle
doit déjà fonctionner pour le chemin de sauvegarde du kit :

```bash
MODE=docker bash scripts/sauvegarde.sh
```

Contrôlez la nouvelle archive dans `sauvegardes/` et la vérification réussie
(section 5), puis conservez une copie privée hors de cette machine. Gardez aussi
votre `.env`, vos fichiers Compose et la référence exacte de l’ancienne image
(version et **digest**) dans un stockage privé : ne supposez pas que l’archive
OpenClaw inclut tout le déploiement. Une archive vérifiée n’est pas un essai de
**restauration**. Le tag `latest` est mobile ; choisissez la cible via
`OPENCLAW_IMAGE` seulement après avoir relevé l’image actuelle.

**Limite du kit :** son service CLI ne partage pas le **namespace PID** de la
passerelle, contrairement au Compose officiel actuel (section 3.6). Vérifiez la
compatibilité de votre version ; une erreur de propriété de l’état n’autorise
pas à forcer la sauvegarde. En cas d’échec, **ne mettez pas à jour** et
**ne supprimez ni données ni verrous** pour passer outre.

**2. Exécutez chaque étape séparément ; arrêtez-vous à la première erreur.**
Après la sauvegarde validée, depuis le même projet Compose :

```bash
docker compose pull openclaw-gateway openclaw-cli
```

Le téléchargement réussi ne remplace pas encore le conteneur actif. Prévoyez
l’interruption et terminez les opérations CLI en cours avant l’arrêt :

```bash
docker compose stop openclaw-gateway
```

Seulement après l’arrêt confirmé :

```bash
docker compose up -d openclaw-gateway
```

Gardez **une seule passerelle** par volume d’état. Dans l’image officielle,
`openclaw update` ne remplace pas l’image ; un simple `restart` ne sélectionne
pas non plus la nouvelle image. Le démarrage applique les migrations prises en
charge, mais ne remplace ni votre sauvegarde préalable ni les contrôles suivants.

### 6.3 Vérifier le service, puis l’usage

Pour le port hôte par défaut du kit, sur la machine qui héberge la passerelle :

```bash
docker compose ps
curl -fsS --connect-timeout 2 --max-time 5 http://127.0.0.1:18789/healthz
```

Adaptez l’URL au **port hôte** réellement publié ; un contexte Docker distant
ne transforme pas votre `127.0.0.1` local en celui du serveur. Relisez l’état,
les erreurs et la version réellement exécutée, pas seulement le tag configuré.
`/healthz` confirme la vie du service, **pas une réponse du modèle**, ni la fin
de toutes les opérations de plugins. Il ne valide pas non plus la disponibilité
complète (**readiness**) ou la version installée. Vérifiez ensuite votre accès
privé au tableau de bord et un essai limité (section 2.4), sans ouvrir le port public.

**Délais par sonde, pas pour toute la mise à jour.** La commande ci-dessus utilise
les mêmes options que le script : **2 secondes** au maximum pour établir la
connexion, **5 secondes** au maximum pour le transfert entier, connexion comprise.
Ces limites concernent chaque appel de curl ; elles ne bornent **pas la durée totale**
de la sauvegarde, du téléchargement des images, des commandes Docker ou des pauses.
Le contrôle manuel ci-dessus fait une seule tentative ; le script en prévoit
jusqu’à **12 tentatives**, avec des pauses entre les sondes et après la dernière
sonde en échec. Il ne promet pas une mise à jour terminée en une minute.

**Ce que signifie la sortie du script actuel :**

- En **mode Docker**, un échec de `docker compose ps` ou l’échec des **12 tentatives**
  de santé provoque un **code de sortie non nul**. Le message « Mise à jour terminée »
  apparaît seulement après ces contrôles ; il ne remplace pas la vérification d’usage.
- En **mode classique**, les diagnostics de version, `doctor` et de passerelle
  restent **non bloquants** : suivez les vérifications de la section 6.1.
- Une **confirmation refusée** arrête le script sans mise à jour et avec un
  **code 0**. Lisez donc aussi le message affiché et les étapes réellement exécutées,
  plutôt que d’assimiler tout code 0 à une installation mise à jour.

Un échec de diagnostic **n’est pas un retour arrière automatique** : le conteneur
peut être **déjà remplacé** et ses données migrées. **Ne relancez pas** la mise à
jour en boucle pour obtenir un message de succès ; identifiez la cause d’abord.
En cas d’échec, conservez l’archive et l’ancienne image, puis consultez la
procédure officielle de récupération. Ne purgez pas les images et ne réinjectez
pas une sauvegarde dans les données actives au hasard : une ancienne version
peut ne plus lire les données migrées. Pour le support, masquez les secrets ;
ne publiez ni `.env`, ni archive, ni **journaux bruts**.

**Sources et limites — 2026-12-05 :**
[mises à jour officielles](https://docs.openclaw.ai/install/updating),
[remplacement des images Docker](https://docs.openclaw.ai/install/docker#upgrading-container-images),
[opérations Compose](https://docs.openclaw.ai/install/docker/compose-operations)
et [sauvegarde officielle](https://docs.openclaw.ai/cli/backup).
**Contrôle du script — 2026-12-06 :** ordre et arrêts sur erreur exécutés avec
des commandes Docker/OpenClaw simulées, dans des dossiers temporaires. Relecture
documentaire et syntaxe vérifiées : **pas une mise à jour Docker testée** sur un
moteur réel, ni une sauvegarde ou restauration réelle. Aucun service, droit ou
planificateur existant modifié pour ces tests.

**Alignement du guide — 2026-12-09 :** comportement relu dans le script distribué
après les corrections de diagnostics et de délais. Références :
[sondes de santé OpenClaw](https://docs.openclaw.ai/gateway/health),
[délai de connexion curl](https://curl.se/docs/manpage.html#--connect-timeout) et
[durée maximale du transfert](https://curl.se/docs/manpage.html#--max-time).
Cette explication distingue les deux modes ; elle ne prouve ni disponibilité
complète, ni restauration réussie. Appliquez les contrôles d’usage même après
un diagnostic sans erreur.

---

## 7. Dépannage de base

**Distinguez diagnostic et réparation.** Les commandes ci-dessous visent une
installation classique, sur la bonne machine avec le même compte et le même profil.
Ne lancez pas une seconde installation sur l’hôte pour dépanner Docker : utilisez
les contrôles Compose du tableau ci-dessous, notamment si la passerelle est arrêtée.
Lisez les effets de chaque commande plutôt que d’exécuter tout le bloc à la suite.

```bash
openclaw doctor                    # diagnostic et réparations guidées : lire les propositions
openclaw triage --non-interactive  # prépare les diagnostics sans lancer un agent
openclaw gateway status            # état de la passerelle et de sa connexion
openclaw logs --follow             # journaux en direct (Ctrl+C pour quitter)
```

**Pour collecter sans lancer d’agent**, conservez explicitement
`--non-interactive` ; `--json` est un autre mode de collecte sans lancement.
**Ne retirez pas l’option pour contourner une erreur** : vérifiez la version et
la documentation si elle n’est pas reconnue. Cette collecte écrit un prompt et
une archive dans `logs/support/` du dossier d’état ; « sans réparation » ne veut
pas dire « sans fichier créé ». Les chemins affichés restent ceux de votre
installation. Un dossier de diagnostic créé **ne prouve pas** que la panne est résolue.

**Attention à `openclaw triage` sans option** : dans un terminal interactif, il
peut démarrer un **agent de code sans confirmation de lancement**, avec son
compte et ses **permissions existantes**, pour tenter une réparation. Cet agent
peut **modifier des fichiers** et utiliser un **fournisseur distant**, avec des
**coûts** et un traitement de données selon sa configuration. Un agent lancé sur
votre machine ne garantit donc pas que le diagnostic y reste. Ne lancez pas de
réparation avant d’avoir vérifié l’agent, son modèle, ses accès et vos sauvegardes.

La documentation décrit une archive expurgée des secrets, jetons, contenus bruts
de conversations et journaux bruts ; ce n’est **pas une garantie d’anonymat de toute la sortie**.
Les chemins absolus des fichiers de support et les commandes de reprise restent
nécessaires au fonctionnement. **Relisez** le prompt, les chemins et l’extrait
utile avant tout partage ; **ne publiez pas** `.env`, l’archive complète ou des
journaux bruts. N’exécutez pas une commande de reprise simplement parce qu’elle
est affichée : elle peut lancer l’agent qui effectuera des changements.

**Source et limites — 2026-12-10 :**
[référence officielle de triage](https://docs.openclaw.ai/cli/triage), relue pour
ces modes et leurs effets. Vérification documentaire et syntaxique uniquement :
**pas un test de réparation réel**, aucun agent de réparation lancé pour cette notice.

**Les soucis les plus fréquents :**

| Symptôme | À essayer |
| --- | --- |
| `openclaw: command not found` | Ouvrez un nouveau terminal ; vérifiez `node -v`, `npm prefix -g`, `echo $PATH` (doc officielle : « Node.js troubleshooting »). |
| La passerelle ne tourne pas | **Diagnostiquez avant de réinstaller ou redémarrer.** Sur la bonne machine, avec le même compte et le même profil : installation classique, `openclaw gateway status` puis `openclaw logs --follow` (Ctrl+C pour quitter) ; Docker, depuis le dossier du kit avec les mêmes fichiers Compose et le même contexte, `docker compose ps --all` puis `docker compose logs --tail 50 openclaw-gateway`. Lisez l’état et l’erreur avant toute modification ; conservez les données et masquez les secrets avant de partager un extrait. |
| Node.js trop ancien | Identifiez le runtime réellement utilisé avant de réinstaller : terminal, service et Docker peuvent différer. Suivez la section 7.3. |
| Le port 18789 est occupé | Identifiez le service qui écoute avant de changer un port ou d’arrêter un processus. Distinguez port hôte, conteneur et tunnel SSH ; suivez la section 7.4. |
| Docker : erreurs de permission (EACCES) | Identifiez le chemin, le montage et l’identité concernés ; suivez la section 7.2 avant de modifier des droits. |
| Le tableau de bord refuse la connexion | Distinguez authentification et demande d’appairage ; suivez la section 7.1 avant toute approbation. |
| L’IA ne répond pas | Distinguez passerelle, fournisseur et messagerie avant de changer une clé ou de réinstaller ; suivez la section 7.5. |

Toujours bloqué ? Décrivez l’étape, la version et l’erreur masquée à la communauté
(section 9), après relecture de vos diagnostics. Ne forcez pas une réparation
ni des commandes au hasard sur un serveur.


### 7.1 Tableau de bord : vérifier la demande avant d’approuver

Un refus **unauthorized** peut concerner le jeton ou le mot de passe ; **pairing
required** concerne une demande d’appairage. Ne traitez pas tous les refus en
approuvant un appareil. Vérifiez d’abord la bonne passerelle, votre mode de
connexion et l’erreur exacte ; gardez les secrets dans votre environnement privé.
Ne désactivez pas l’authentification et ne rendez pas le port public pour réussir.

**Listez les demandes sur la bonne installation.** Choisissez une seule variante,
avec le compte et le profil habituels. En Docker, travaillez depuis le dossier
du kit, avec les mêmes fichiers Compose et une passerelle déjà démarrée
(section 3) ; ne lancez pas une seconde installation sur l’hôte.

Installation classique :

```bash
openclaw devices list
```

Docker avec le Compose du kit :

```bash
docker compose run --rm openclaw-cli devices list
```

**Relisez la demande juste avant la décision.** Identifiez le navigateur ou
l’appareil que vous venez réellement de connecter ; un nom affiché seul ne
prouve pas son identité. Comparez les **rôles** et les **scopes** demandés aux
accès déjà approuvés : une demande peut être une augmentation de droits,
pas une connexion cassée. Si vous ne reconnaissez pas la demande ou si les
droits sont excessifs, **ne l’approuvez pas**. Ne vous accordez pas des droits
administrateur uniquement pour faire disparaître le diagnostic.

Après cette vérification seulement, remplacez **ID_DE_DEMANDE** par l’**identifiant
de demande** exact et actuel affiché dans la liste — **pas l’identifiant de
l’appareil**, ni un code reçu sans contexte. Ce repère n’est pas à copier tel quel.
Une nouvelle tentative peut remplacer l’identifiant précédent : relistez plutôt
que de deviner. L’approbation **modifie les accès** ; choisissez une seule commande.

Installation classique :

```bash
openclaw devices approve "ID_DE_DEMANDE"
```

Docker avec le Compose du kit :

```bash
docker compose run --rm openclaw-cli devices approve "ID_DE_DEMANDE"
```

**Après la commande**, contrôlez son résultat, **relancez la liste** avec la même
variante, puis reconnectez le navigateur concerné. Vérifiez l’appareil et les
droits effectivement accordés. Une approbation enregistrée ne prouve ni le
chargement du tableau de bord ni une réponse du modèle. En cas d’échec ou de
résultat incertain, arrêtez-vous et relisez l’état avant toute nouvelle écriture ;
ne supprimez pas en bloc les appareils pour contourner le problème.

Ces exemples visent l’appairage par demande locale. Un navigateur géré par
**OpenClaw ID** se gère sur la page **Access**, pas en forçant cet appairage.
Les droits disponibles et le comportement dépendent de la version et de la
configuration. Pour demander de l’aide, masquez jetons, URL secrètes, identifiants
privés et journaux sensibles ; ne publiez ni `.env` ni la liste brute.

**Sources et limites — 2026-12-04 :**
[commandes devices et droits demandés](https://docs.openclaw.ai/cli/devices)
et [dépannage Docker officiel](https://docs.openclaw.ai/install/docker/sandbox-and-troubleshooting).
Relecture documentaire et vérification des exemples du kit : **pas un test
d’appairage réel**, aucune autorisation d’appareil modifiée pour cette notice.

---

### 7.2 Docker : diagnostiquer EACCES avant de changer les droits

`EACCES` signifie un accès refusé, **pas automatiquement un mauvais propriétaire**.
Notez le chemin exact et le composant en échec : passerelle, sauvegarde ou sandbox
d’un agent. Un refus du socket Docker n’est pas un refus d’accès aux données du
kit ; ne modifiez pas les droits du socket et n’ajoutez pas un compte au groupe
`docker` uniquement pour faire disparaître ce message.

**Sur la bonne machine**, depuis le dossier de cette installation, gardez les
**mêmes fichiers Compose**, leur ordre et le même contexte Docker. Les exemples
visent le Compose du kit ; reprenez vos options `-f` si vous utilisez des
surcharges. Si le moteur Docker est distant, les montages appartiennent à son
hôte, pas à l’ordinateur qui envoie les commandes.

**1. Relevez les chemins et droits sans les modifier.** Sur l’hôte des données,
dans un terminal Linux/macOS, pas dans PowerShell :

```bash
pwd -P
ls -ldn donnees donnees/etat donnees/secrets-auth sauvegardes
```

La liste montre les droits, **UID** et **GID** numériques des dossiers, pas la
validité de tout leur contenu. Repérez aussi les **liens symboliques**, les
répertoires parents et les ACL éventuelles. Un dossier absent ou un chemin qui
sort du périmètre prévu doit être compris avant toute création ou correction.

**2. Vérifiez le montage du conteneur existant**, même s’il est arrêté :

```bash
docker compose ps -a -q openclaw-gateway
```

Après avoir identifié le conteneur de cette installation, remplacez
**ID_DU_CONTENEUR** par son identifiant exact affiché ci-dessus ;
**ne le copiez pas tel quel**. Si la liste est vide ou ambiguë, arrêtez-vous
plutôt que de viser un autre conteneur.

```bash
docker inspect --format '{{json .Mounts}}' "ID_DU_CONTENEUR"
```

Relisez `Source`, `Destination` et `RW` : un montage en **lecture seule** ne se
répare pas avec un changement de propriétaire. Sans surcharge, le kit prévoit :

- `donnees/etat` → `/home/node/.openclaw` ;
- `donnees/secrets-auth` → `/home/node/.config/openclaw` ;
- `sauvegardes` → `/home/node/sauvegardes`.

Une erreur dans le **sandbox** concerne ses propres montages et son utilisateur,
pas automatiquement ces trois dossiers de la passerelle. Consultez le dépannage
sandbox officiel au lieu d’appliquer les droits de la passerelle à tout le disque.

**3. Vérifiez l’identité sans passer root.** Seulement si la passerelle est
**déjà en cours** d’exécution :

```bash
docker compose exec -T openclaw-gateway id
```

L’image officielle utilise normalement `node`, UID **1000**. Cette commande
affiche l’identité du processus de diagnostic lancé dans le conteneur ; une
surcharge `user`, une autre image ou un processus qui change d’identité peut
modifier l’analyse. Si le conteneur ne démarre pas, n’en lancez pas un autre
avec des droits élargis : examinez l’image et la configuration existantes.
En mode **rootless**, avec remappage d’utilisateurs ou **Docker Desktop**, ne
transposez pas mécaniquement `1000:1000` aux propriétaires de l’hôte.

**Avant une correction**, préservez une **sauvegarde** des données et des droits
actuels. Sur Linux classique, si l’identité et le mauvais propriétaire du
montage sont confirmés, adaptez la procédure officielle au **seul chemin
concerné**. Le bloc de préparation de la section 3.3 concerne des dossiers neufs,
pas une réparation générique de données existantes. Ne faites pas de changement
récursif sur votre dossier personnel, les sauvegardes non concernées ou un chemin
non vérifié. N’utilisez ni `chmod 777`, ni un conteneur privilégié, ni la
suppression de données pour contourner le refus. Si la cause reste incertaine,
suspendez la correction et demandez de l’aide.

Après une correction ciblée, relisez droits et montages, puis retestez uniquement
l’opération qui échouait. Un conteneur démarré ne prouve pas une sauvegarde réussie
ni une réponse du modèle. Pour le support, donnez l’étape, l’erreur masquée et la
version ; **ne publiez pas** `.env`, jetons, chemins privés ou **journaux bruts**,
ni une sortie complète de `docker inspect` ou `docker compose config`.

**Sources et limites — 2026-12-04 :**
[permissions de la passerelle](https://docs.openclaw.ai/install/docker/compose-operations#permissions-and-eacces),
[dépannage sandbox](https://docs.openclaw.ai/install/docker/sandbox-and-troubleshooting),
[montages Docker](https://docs.docker.com/engine/storage/bind-mounts/)
et [commande Compose exec](https://docs.docker.com/reference/cli/docker/compose/exec/).
Relecture documentaire, syntaxe et contenu du kit vérifiés : **pas une réparation
Docker testée**, aucune permission ni installation active modifiée pour cette notice.

---

### 7.3 Node.js : identifier le runtime avant de réinstaller

Une erreur Node ne justifie pas une réinstallation complète. Sur la **bonne
machine**, avec le **même compte** que votre installation classique, dans un
terminal **macOS/Linux** (ou Linux sous WSL2), relevez version et exécutable :

```bash
node -v
node -p process.execPath
```

Comparez-les aux [versions et correctifs recommandés par OpenClaw](https://docs.openclaw.ai/install/node).
La compatibilité dépend aussi de la bibliothèque **SQLite** liée : un numéro de
version seul ne suffit pas. Si Node manque, identifiez votre méthode
existante (gestionnaire de versions, paquet système ou runtime privé) avant
d’en ajouter une autre. Le **Node de votre terminal** peut différer de celui du
**service** de passerelle ; changer de version dans le shell ne prouve pas que
le service utilise ce nouvel exécutable.

**Docker : examinez le conteneur, pas le Node de l’hôte.** Depuis le dossier du
kit, avec les **mêmes fichiers Compose** et le même contexte Docker, seulement
si cette passerelle est **déjà démarrée** :

```bash
docker compose exec -T openclaw-gateway node -v
```

Si elle ne démarre pas, revenez au diagnostic de la section 7 ; ne créez pas
un autre conteneur pour ce contrôle. Mettre Node à jour sur l’hôte ne modifie
pas celui de l’image. **Ne lancez pas** le script d’installation classique
sur l’hôte pour corriger le runtime du conteneur.

**Avant de corriger**, préservez une **sauvegarde** et choisissez la procédure
officielle correspondant à votre installation. `bash scripts/install.sh`
**installe aussi OpenClaw** et peut lancer l’**onboarding** : ce n’est pas une
commande de mise à jour de Node seul. Ne supprimez ni données ni configuration
pour contourner l’erreur. Après correction, relisez version et chemin dans le
contexte concerné, puis vérifiez la passerelle selon la section 2.4 ou 3.5.
Un numéro de version compatible **ne prouve pas** une réponse du modèle.
Pour le support, **ne publiez pas** de chemins privés ni de journaux bruts.

**Sources et limites — 2026-12-11 :**
[Node.js](https://docs.openclaw.ai/install/node),
[installateur officiel](https://docs.openclaw.ai/install) et
[parcours Docker](https://docs.openclaw.ai/install/docker).
Relecture documentaire et syntaxe des commandes vérifiées : **pas une mise à
niveau Node testée**, aucune installation active modifiée pour cette notice.

---

### 7.4 Port occupé : identifier le service avant de modifier

Un port occupé peut être celui de votre **passerelle déjà démarrée**, pas un
service indésirable. Notez la machine et le port cités par l’erreur : le port
local d’un **tunnel SSH**, le port publié sur un serveur et le port interne
d’un conteneur ne sont pas interchangeables. Ne lancez pas une seconde
passerelle pour vérifier la première.

**Installation classique**, sur la bonne machine, avec le **même compte** et
le **même profil** que le service :

```bash
openclaw gateway status
```

Relisez le service, la cible et les chemins de configuration affichés. Un code
0 signifie que le diagnostic a abouti, **pas nécessairement une connexion réussie**.
Si la passerelle attendue fonctionne déjà, utilisez-la au lieu de libérer son
port. Un réglage `gateway.port` peut être supplanté par une option `--port`
ou l’environnement du service : modifier un fichier ne prouve pas que le
processus en cours utilise cette valeur.

**Pour identifier une écoute TCP**, sur la machine concernée, dans un terminal
**macOS/Linux** disposant de `lsof` (pas dans PowerShell), pour le port par défaut :

```bash
lsof -nP -iTCP:18789 -sTCP:LISTEN
```

Adaptez le numéro au port réellement signalé. Comparez processus, PID et compte
au service attendu ; un nom seul ne suffit pas. Une sortie vide ou un refus
d’accès **ne prouve pas** que le port est libre : visibilité, droits et instant
du contrôle comptent. N’ajoutez pas automatiquement `sudo` et n’arrêtez pas un
processus inconnu. Avec Docker distant, contrôlez **l’hôte du moteur**, pas
seulement l’ordinateur qui envoie les commandes.

**Docker avec le kit**, depuis son dossier, avec les **mêmes fichiers Compose**,
le même projet et le **même contexte** ; ces commandes inspectent les conteneurs
existants, elles n’en créent pas :

```bash
docker compose ps --all
docker compose port openclaw-gateway 18789
```

Une erreur ou aucune correspondance demande de relire l’état et les journaux,
pas de créer une autre installation. Dans le Compose fourni sans surcharge,
`OPENCLAW_GATEWAY_PORT` dans `.env` choisit le **port publié sur l’hôte** ; le
**port interne reste 18789**. Le résultat attendu reste lié à **127.0.0.1**,
pas à une interface publique. Vérifiez aussi les variables exportées et les
surcharges avant d’attribuer la valeur effective à `.env` seul.

**Si un changement est réellement nécessaire**, conservez une **sauvegarde**
privée de la configuration et des données, puis préparez l’interruption du bon
service. Pour Docker, adaptez ensemble le port hôte, les URL de contrôle, le
tunnel éventuel et les origines exactes du navigateur (sections 3.4 et 4) ;
ne changez pas le port interne pour résoudre un conflit sur l’hôte. Un simple
`restart` ne recharge pas le mapping modifié : suivez la procédure de
remplacement du conteneur, arrêt avant remplacement (section 6.2), sans mise à
jour d’image non nécessaire. Ne copiez pas toute la recette de mise à jour pour
un changement de port. Pour plusieurs passerelles classiques, un autre port
ne suffit pas : profils et données doivent aussi être isolés selon la doc officielle.

**Ne forcez pas la libération** avec `openclaw gateway --force` ou un arrêt brutal ; cette option
peut tuer un processus qui écoute. Ne supprimez ni données ni verrous et
n’ouvrez pas le port sur Internet pour contourner le conflit. Après correction,
relisez l’écoute et la cible, puis retestez l’accès privé et l’usage initial :
un port accessible ne prouve pas une réponse du modèle. Pour le support,
**ne publiez pas** `.env`, secrets, chemins privés ou journaux bruts.

**Sources et limites — mission du 2026-12-12 :**
[diagnostic de passerelle](https://docs.openclaw.ai/cli/gateway/query),
[options de lancement](https://docs.openclaw.ai/cli/gateway/running),
[passerelles multiples](https://docs.openclaw.ai/gateway/multiple-gateways) et
[mapping Compose](https://docs.docker.com/reference/cli/docker/compose/port/).
Relecture documentaire, mapping du kit et syntaxe vérifiés : **pas une résolution
de conflit testée**, aucun port ni service actif modifié pour cette notice.

---

### 7.5 Aucune réponse : isoler le modèle avant de changer les accès

Une passerelle démarrée ou un tableau de bord accessible **ne prouve pas** que
le modèle répond. Commencez par l’état et les journaux du tableau de dépannage,
sur la bonne machine, avec le **même compte** et le **même profil**. Relevez
l’heure, l’agent et l’erreur masquée ; si la passerelle est arrêtée, résolvez
ce problème avant d’accuser la clé du fournisseur.

**Inspectez l’agent concerné**, pas un autre modèle par défaut. Remplacez
**ID_AGENT** par son identifiant exact dans votre configuration : **ne le copiez
pas tel quel** et ne supposez pas que tout le monde utilise `main`. Choisissez
une seule variante ; si l’identifiant ou l’option est inconnu, consultez la
documentation de votre version au lieu de créer un agent pour réussir le contrôle.

Installation classique :

```bash
openclaw models status --agent "ID_AGENT"
```

Docker avec le kit, depuis son dossier, avec les **mêmes fichiers Compose**,
le **même projet**, le **même contexte** et la passerelle **déjà démarrée** :

```bash
docker compose exec -T openclaw-gateway node dist/index.js models status --agent "ID_AGENT"
```

La variante Docker utilise le conteneur existant ; n’installez pas OpenClaw sur
l’hôte pour la remplacer. Le résultat décrit modèle par défaut, replis et état
d’authentification ; **pas un test d’appel au modèle**. Sans `--probe`, la commande
peut tout de même **résoudre des secrets** et inspecter l’état d’authentification :
ce n’est pas une garantie d’absence d’accès à un service externe. Un profil
présent ne prouve pas qu’il est utilisable ; `indeterminate` signifie que la
validité n’a pas pu être confirmée, pas que le fournisseur a rejeté la clé.
Un **réglage propre à la conversation** peut différer : consultez `/model status`
dans la conversation concernée, pas dans le terminal système.

**Lisez la cause avant de modifier :**

- **Authentification ou route de modèle** : vérifiez le fournisseur, le modèle,
  le compte et la source d’identifiants réellement sélectionnés. Une clé dans
  `.env` ne garantit pas qu’elle est utilisée : un profil enregistré peut être
  prioritaire. Ne copiez pas des secrets au hasard entre installations ; suivez
  le parcours officiel du fournisseur après avoir identifié la source active.
- **Quota, facturation ou HTTP 429** : lisez le détail et le délai éventuel.
  Une limite de débit, un crédit insuffisant et un accès au contexte long ne se
  corrigent pas de la même façon. Ne bouclez pas sur les essais et n’activez pas
  de dépenses supplémentaires sans décision explicite.
- **HTTP 403, délai dépassé ou modèle introuvable** : examinez la route, l’URL et
  l’erreur du fournisseur. Un 403 peut venir d’un proxy ou d’un filtrage amont,
  pas forcément d’une mauvaise clé. Un petit appel direct réussi ne prouve pas
  la compatibilité avec une vraie requête d’agent ; ne désactivez pas les protections.
- **Réponse dans le tableau de bord mais pas en messagerie** : vérifiez le
  routage, la mention attendue, l’appairage et la **liste d’autorisation** du canal.
  Ne rendez pas le bot public et n’approuvez pas un inconnu pour contourner ce filtre.

**Pas de sonde automatique.** `models status --probe` effectue de vraies requêtes,
potentiellement **facturables**, et peut rencontrer des limites de débit. La
référence actuelle exige aussi un accès exclusif au dossier d’état pour cette
sonde directe : n’arrêtez pas la passerelle et ne supprimez pas de **verrous**
pour l’essayer à l’aveugle. Préparez séparément tout test réel, avec la méthode
compatible avec votre version, la bonne cible et un budget accepté.

Avant une correction, gardez une **sauvegarde** privée et limitez le changement
à la cause confirmée. Après correction, un seul essai court sans données sensibles
permet de vérifier la réponse, puis sa réception sur le canal voulu ; les accès
aux outils doivent rester minimaux. Ne rejouez pas une ancienne demande qui
pouvait déjà avoir produit des effets. Pour le support, **ne publiez pas** `.env`,
clés, jetons, URL privées, sorties complètes ou journaux bruts.

**Sources et limites — 2026-12-14 :**
[état des modèles et authentification](https://docs.openclaw.ai/cli/models),
[erreurs de fournisseurs](https://docs.openclaw.ai/gateway/troubleshooting/skills-and-model-providers)
et [absence de réponse et canaux](https://docs.openclaw.ai/gateway/troubleshooting/agent-replies-and-control-ui).
Relecture documentaire et syntaxe vérifiées : **pas une réparation testée**,
aucun appel de modèle, secret, accès ou service actif modifié pour cette notice.

---

## 8. Et maintenant ?

- **Branchez une messagerie après le premier essai du modèle.** Telegram demande
  une configuration du canal et une autorisation d’accès, pas seulement un jeton.
  Pour un premier échange privé, suivez la section 8.1.
- **Vérifiez la sécurité sur la bonne installation.** Commencez par le
  **point 11** de [securite.md](securite.md), sans correction automatique :
  audit local, sonde active et modification des réglages sont distincts.
- **Explorez.** Outils, tâches planifiées, navigateur, mémoire… la doc officielle
  est riche : [docs.openclaw.ai](https://docs.openclaw.ai).


### 8.1 Telegram : autoriser un premier échange privé, pas ouvrir le bot à tous

**1. Préparez la bonne installation.** Gardez le **même compte**, le **même profil**
et le bon agent. Avec **Docker**, utilisez la configuration montée dans le
conteneur du kit, pas une seconde installation sur l’hôte. Conservez une
**sauvegarde** privée avant modification. Ne remplacez pas le jeton ou le routage
d’un bot déjà utilisé ailleurs pour faire cet essai.

Créez un bot avec le compte officiel **@BotFather** (vérifiez ce nom exact), puis
suivez la [configuration officielle Telegram](https://docs.openclaw.ai/channels/telegram/setup).
Le jeton est un secret : ne le placez pas dans une commande enregistrée dans
l’historique, une capture, un dépôt ou une conversation d’aide. La source active
compte : `tokenFile` est prioritaire sur `botToken`, lui-même prioritaire sur
`TELEGRAM_BOT_TOKEN` ; cette variable ne concerne que le **compte par défaut**.
Un chemin `tokenFile` en Docker doit exister dans le conteneur. Ne recopiez pas
les secrets entre installations au hasard ; protégez aussi leur sauvegarde.

**2. Limitez les accès avant le premier message.** Pour un nouveau canal de test,
activez Telegram et choisissez explicitement `dmPolicy: "pairing"` et
`groupPolicy: "disabled"` : le parcours ci-dessous concerne les messages privés,
pas les groupes. Ne remplacez pas une liste d’autorisation restrictive déjà en
place par cette recette. En multi-compte, vérifiez les réglages effectifs du
compte visé et son agent ; ne supposez pas que tout utilise `default` ou `main`.

Le **long polling** est le transport par défaut : il ne demande pas de **port
public** ni de **webhook** entrant. Gardez l’accès privé à la passerelle. Vérifiez
l’état du canal selon la documentation ; les changements de configuration et
d’environnement ne se rechargent pas de la même façon. Ne lancez pas une autre
passerelle et ne redémarrez pas un service sans avoir identifié son propriétaire.

**3. Vérifiez la personne avant d’approuver.** Depuis votre propre compte Telegram,
envoyez un message banal en privé au bon bot. En mode `pairing`, la réponse donne
votre **identifiant numérique** et un code ; ce premier message n’est pas traité
par l’agent avant autorisation. Le code expire après **une heure**. Répéter un
message lorsqu’une demande attend déjà ne garantit pas une nouvelle réponse.

Dans le tableau de bord privé de cette même passerelle, ouvrez
**Settings → Channels → DM access requests**. Filtrez le canal et le compte,
comparez l’identifiant numérique à celui reçu dans votre échange, puis choisissez
**Approve** uniquement pour la demande reconnue. Un pseudonyme ne suffit pas.
Laissez les options supplémentaires de notification, de **propriétaire** des
commandes et de lien à une personne décochées pour ce seul essai. L’accès aux DM,
les commandes d’administration, les **groupes** et l’**appairage des appareils**
sont des autorisations distinctes ; cette approbation ne fournit pas une sandbox.
Si la demande manque, expire ou reste ambiguë, arrêtez-vous plutôt que d’approuver
un autre compte. Si cette interface manque dans votre version, consultez la
[référence pairing](https://docs.openclaw.ai/cli/pairing), sans élargir les droits.

**4. Relisez le résultat, puis vérifiez la réception.** Une approbation confirmée
**ne prouve pas** une réponse du modèle ni sa livraison. Vérifiez l’état de la
demande et la **liste d’autorisation** du compte ; après un résultat incertain,
**ne réapprouvez pas** à l’aveugle et ne réutilisez pas un code consommé.
Avec des **outils** limités au strict nécessaire, envoyez un seul essai court
**sans données sensibles**, puis constatez la réponse dans le bon échange privé.
Le message passe par **Telegram** et peut être transmis au **fournisseur** du
modèle et aux outils configurés : installer l’agent chez soi ne rend pas cet
échange local. L’appel au modèle peut être **facturable**.

Si le canal paraît prêt mais reste muet, distinguez accès, routage, modèle et
livraison (section 7.5). N’ouvrez pas le bot à tout le monde pour contourner un
refus. Pour le support, **ne publiez pas** le jeton, le code, les identifiants
privés, la configuration complète ou les journaux bruts.

**Sources et limites — 2026-12-15 :**
[installation Telegram](https://docs.openclaw.ai/channels/telegram/setup),
[contrôle des accès](https://docs.openclaw.ai/channels/telegram/access-control),
[appairage des messages privés](https://docs.openclaw.ai/channels/pairing)
et [référence CLI pairing](https://docs.openclaw.ai/cli/pairing).
Relecture documentaire et cohérence du kit vérifiées : **pas un test de connexion
réel**, aucun bot, jeton, droit ou service actif modifié pour cette notice.

---

## 9. Besoin d'aide ?

- **Support communautaire (français)** : <https://communaute-ia.fr>
- **Code source du kit et retours** : <https://github.com/mael-ctrl/openclaw-france-communaute>
- **Documentation officielle OpenClaw** : <https://docs.openclaw.ai>

Dernier mot d'honnêteté : ce kit est communautaire et gratuit. Il vous simplifie
l'installation officielle, rien de plus — et c'est déjà beaucoup. Si une
information de ce guide divergeait un jour de la documentation officielle,
c'est la documentation officielle qui fait foi.

🦀 Bonne installation !
