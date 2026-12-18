# 📦 Kit d'installation OpenClaw — 100 % gratuit

**Installez OpenClaw proprement, en français, même sans être technique.**

Ce kit vous accompagne pas-à-pas pour installer **OpenClaw** — l'assistant
personnel open source qui vit sur votre machine ou votre serveur, et que vous
pilotez depuis un tableau de bord ou vos messageries. Prévoyez environ
**30 minutes**, un terminal, et de quoi suivre des étapes numérotées.

> ℹ️ **À savoir.** Ce kit est un travail **communautaire** (projet OpenClaw
> France, distribué via [openclaw-france.fr](https://openclaw-france.fr)).
> OpenClaw lui-même est un logiciel **open source et indépendant** : sa
> référence officielle est [openclaw.ai](https://openclaw.ai) et sa
> documentation [docs.openclaw.ai](https://docs.openclaw.ai). En cas de doute,
> la doc officielle fait foi — c'est elle que nous avons suivie pour écrire
> ce kit.

---

## 📂 Contenu du kit

| Fichier | Rôle |
| --- | --- |
| **GUIDE.md** | Le guide pas-à-pas principal : prérequis, installation, accès sécurisé, sauvegardes, mises à jour, dépannage. **Commencez ici.** |
| **docker-compose.yml** | Démarrage d'OpenClaw en Docker (option containers), adapté du fichier officiel. |
| **.env.example** | Modèle de configuration à copier en `.env` (jeton, réglages, clés IA). |
| **scripts/install.sh** | Installation en une commande via l'installateur **officiel** (Linux/macOS). |
| **scripts/sauvegarde.sh** | Création/vérification d’archive, pas restauration ; rétention locale. Choisir la cible et préparer cron : GUIDE, section 5. |
| **scripts/mise-a-jour.sh** | Mise à jour en sécurité : sauvegarde → mise à jour → vérifications. |
| **securite.md** | La checklist sécurité en 12 points (pare-feu, HTTPS, secrets…). |
| **README.md** | Ce fichier : vue d'ensemble et démarrage express. |

---

## ✅ Ce qu’il vous faut — avant de lancer les scripts

- **macOS ou Linux, Bash et curl** pour `scripts/install.sh`. Sur un VPS,
  travaillez sur le serveur via **SSH**, avec un compte dédié.
- Pour le chemin classique, **Node.js 24.16+ dans la branche 24 ou 26.1+ dans
  la branche 26** ; vérifiez `node -v` s’il est déjà installé. L’installateur
  officiel peut le provisionner s’il manque.
- **Windows** : méthode officielle native (PowerShell / Windows Hub) ou **WSL2**.
  Dans WSL2, les commandes Bash se lancent dans le terminal Linux,
  **pas dans PowerShell**. Le kit ne fournit pas d’installateur PowerShell.
- **Docker reste une option** : Docker Engine ou Desktop, **Docker Compose v2**,
  moteur démarré et espace disque. Les **6 Go** indiqués par la documentation
  concernent la **construction locale depuis les sources** ; le kit utilise
  une image officielle **préconstruite**. Ce n’est pas une garantie de mémoire
  suffisante à l’exécution : les outils et les autres services changent les besoins.
- Un accès à un **modèle IA** compatible. Le modèle et l’**hébergement** peuvent
  être **payants**, contrairement au kit. Vérifiez les conditions et quotas ;
  fixez un **plafond de dépense**. Un abonnement à une application ne garantit
  pas un accès à son API.

Prérequis relus le **2026-10-15**, d’après les sources officielles liées dans
[GUIDE.md](GUIDE.md). C’est une vérification documentaire, **pas une installation testée**
sur chaque plateforme. Lisez la section 1 du guide avant toute exécution.

---

## 🚀 Démarrage express

### 1. Lisez le guide

Tout est expliqué dans **GUIDE.md** : il vous laisse choisir entre deux chemins
(machine personnelle ou serveur, installateur officiel ou Docker).

### 2. Le chemin classique (le plus simple, recommandé)

Sur votre ordinateur **ou** votre serveur, dans le dossier du kit :

```bash
bash scripts/install.sh
```

Le script vérifie vos prérequis, utilise l'installateur officiel, puis vous
indique les commandes suivantes (`openclaw onboard`, `openclaw gateway status`,
`openclaw dashboard`…).

### 3. Le chemin Docker (pour isoler OpenClaw sur un serveur)

**Pour une nouvelle installation**, suivez cet ordre dans [GUIDE.md](GUIDE.md),
plutôt que de lancer la passerelle avant sa configuration. Ce résumé est une
carte de lecture, **pas une procédure autonome à copier dans le terminal**.
Si vous avez déjà une installation, **ne remplacez pas** son fichier `.env`
ni ses données : faites une sauvegarde et consultez la procédure de mise à jour.

1. **Préparer la machine et les données — sections 3.1 à 3.3.** Vérifiez Docker
   et Compose, le dossier du kit, le jeton privé et les droits des volumes.
   Les commandes Linux de gestion des utilisateurs et des propriétaires ne
   s’appliquent pas aveuglément à macOS ou Windows. Vérifiez aussi l’accès au
   fournisseur IA et votre **plafond** de dépense ; ne publiez pas vos secrets.
2. **Configurer avant de démarrer — section 3.4.** Après le téléchargement de
   l’image, terminez l’assistant de configuration. Le premier lancement utilise
   le service `openclaw-gateway` avec `--no-deps --entrypoint node` :
   `openclaw-cli` partage le réseau de la passerelle et n’est pas le raccourci
   à utiliser avant sa création. Si une étape échoue, **arrêtez-vous** ; ne
   démarrez pas la passerelle pour contourner l’erreur.
3. **Vérifier les réglages Docker avant le démarrage.** Le
   [parcours manuel officiel](https://docs.openclaw.ai/install/docker#manual-flow)
   prévoit aussi `gateway.mode`, `gateway.bind` et les origines autorisées
   `gateway.controlUi.allowedOrigins`. Comparez votre configuration à cette
   étape officielle : l’assistant seul ne dispense pas de ce contrôle. Le
   réglage `lan` concerne l’intérieur du conteneur ; le port publié par le kit
   reste limité à `127.0.0.1`. N’élargissez pas l’exposition pour résoudre un refus.
4. **Démarrer puis contrôler — section 3.5.** Seulement après les étapes de
   configuration réussies, démarrez la passerelle et lisez son état. Un
   conteneur actif ou un contrôle de vie réussi ne prouve **pas une réponse du modèle**.
5. **Accéder au tableau de bord — section 3.6 et section 4.** Sur un VPS,
   préparez l’accès privé depuis votre ordinateur (par exemple le tunnel SSH)
   avant d’ouvrir l’interface. Ne rendez pas le port public. Le premier essai
   limité et ses vérifications sont décrits en section 2.4 du guide.

**Sources et limites — 2026-12-02 :** documentation Docker officielle OpenClaw
liée ci-dessus et [comportement de Compose run](https://docs.docker.com/reference/cli/docker/compose/run/).
Relecture de l’ordre des étapes et contrôle du kit, **pas une installation Docker testée**
de bout en bout, ni un audit de sécurité. En cas d’écart, la documentation officielle
prévaut ; ce résumé ne valide pas toutes les autres instructions du guide.

### 4. Après l'installation

```bash
# Sauvegarde : suivez d’abord GUIDE.md, section 5 (cible, mode, destination,
# secrets, vérification d’archive et essai de restauration séparé).
bash scripts/mise-a-jour.sh       # pour mettre à jour en toute sécurité
```

Et parcourez **securite.md** : ses 12 points demandent des vérifications, pas
seulement une lecture. Sur un VPS, **avant de désactiver le mot de passe SSH**,
suivez le **[point 6](securite.md)** : **session actuelle** conservée, accès par clé
testé dans une **seconde connexion** sans multiplexage et **console du fournisseur**
indépendante de SSH. Validez la configuration et la procédure d’application
adaptée au système avant de modifier le service. Ce résumé est documentaire,
**pas un accès SSH testé** ni une garantie de sécurité.

---

## 🔗 Liens utiles

- **Documentation officielle OpenClaw** : <https://docs.openclaw.ai>
- **Support communautaire (La Communauté)** : <https://communaute-ia.fr>
- **Code source de ce kit et du site** :
  <https://github.com/mael-ctrl/openclaw-france-communaute>
- **Site du kit** : <https://openclaw-france.fr/openclaw/>

---

## ⚖️ Honnêteté et limites

- Ce kit est **gratuit, sans compte, sans carte bancaire** — et le restera.
- Il ne fait que **faciliter** l'installation officielle : aucun composant
  modifié, aucun code caché. Les scripts sont courts, commentés en français et
  lisibles : ouvrez-les dans un éditeur de texte pour vérifier par vous-même.
- Il est fourni « tel quel », sans garantie : vous restez maître de votre
  machine et de vos données. En cas de doute sur une commande, la
  [documentation officielle](https://docs.openclaw.ai) tranche toujours.

🦀 Bonne installation, et bienvenue dans la communauté !
