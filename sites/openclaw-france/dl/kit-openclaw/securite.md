# 🛡️ Checklist sécurité — OpenClaw

**Kit OpenClaw France — 100 % gratuit · [communaute-ia.fr](https://communaute-ia.fr)**

---

OpenClaw est un assistant qui a accès à votre machine et à vos comptes : la sécurité
n'est pas un extra, c'est le mode d'emploi. Les sources et limites sont précisées
aux points concernés : la [documentation de sécurité OpenClaw](https://docs.openclaw.ai/gateway/security)
ne remplace pas celles d’**OpenSSH**, de votre distribution ou de votre fournisseur
pour l’administration de l’hôte (point 6).

**Comment l'utiliser :** parcourez les 12 points à votre installation, puis refaites
un tour régulièrement. Cochez chaque point après ses vérifications réelles ; la
lecture seule de cette liste ne valide pas la sécurité de votre installation.

---

## Les 12 points

### 1. ☐ Tenir OpenClaw et le système à jour

Les failles connues sont corrigées dans les mises à jour. Appliquez-les vite.

```bash
openclaw update                  # mise à jour d'OpenClaw (voir mise-a-jour.sh)
sudo apt update && sudo apt upgrade -y    # mises à jour du serveur (Linux)
```

### 2. ☐ Utiliser un jeton d'accès fort (et rien d'autre)

Le tableau de bord et la passerelle sont protégés par un **jeton**. L'assistant en
génère un ; sinon créez-le vous-même et gardez-le secret :

```bash
openssl rand -hex 32             # génère un jeton solide → à coller dans .env
```

- Jamais le jeton d'exemple de la documentation (il est refusé, et c'est normal).
- Au moins 24 caractères (un avertissement s'affiche en dessous).
- S'il a pu fuiter : régénérez-le et vérifiez que l'ancien ne fonctionne plus.

### 3. ☐ Garder la passerelle en local (loopback)

Par défaut, OpenClaw n'écoute que sur la machine elle-même (`loopback`, port `18789`).
C'est **le réglage le plus sûr** — gardez-le, et accédez au tableau de bord par
tunnel SSH ou Tailscale (voir le GUIDE.md, « Accéder au tableau de bord »).

- ✅ Bien : `gateway.bind` vaut `"loopback"` (valeur par défaut).
- ⚠️ Si vous devez écouter sur le réseau (`lan`/`tailnet`) : jeton obligatoire **et**
  pare-feu strict (points 4 et 5).

### 4. ☐ Pare-feu UFW : préparer les accès avant activation

Ce point vise **UFW sur un hôte Ubuntu compatible**, pas une commande universelle
pour tous les systèmes. Si un autre gestionnaire pilote le pare-feu, suivez sa
documentation : ne superposez pas UFW à une politique inconnue.

1. **Vérifier le secours.** Comme au **point 6**, gardez une **session ouverte**
   et testez la **console du fournisseur**, avec un accès administrateur
   **indépendant de SSH**. Activer UFW peut **couper** une connexion existante ;
   conserver une fenêtre SSH ne garantit donc pas un retour arrière. Sans secours
   utilisable, arrêtez-vous avant toute modification.
2. **Inventorier la cible.** Identifiez le **port SSH réel** (**pas forcément 22**),
   le protocole, les adresses et interfaces utilisés pour administrer ce serveur.
   Vérifiez les besoins du VPN/Tailnet éventuel et le **pare-feu du fournisseur**.
   Sur un hôte où UFW est installé, commencez par ces lectures :

```bash
sudo ufw status verbose
sudo ufw status numbered
```

   Si UFW est **déjà actif**, examinez sa politique et ses règles avant de changer
   quoi que ce soit ; **ne réinitialisez pas** les règles ni les politiques par
   défaut pour reproduire un tutoriel. Conservez la configuration actuelle et une
   procédure de retour arrière accessible depuis la console. Un état « inactive »
   ne prouve pas l’absence d’un autre filtrage réseau.
3. **Préparer uniquement les exceptions nécessaires.** Autorisez le bon accès
   SSH **avant** l’activation ; UFW permet de préparer des règles lorsqu’il est
   inactif. Utilisez le port réellement vérifié, pas aveuglément le service nommé
   `ssh` ou un profil applicatif dont les ports peuvent différer. Une restriction
   à votre adresse source doit tenir compte de ses changements et du chemin VPN.
   N’ouvrez **80/443** que pour un service web public volontairement déployé,
   **uniquement** sur les ports dont il a besoin. Un accès privé au tableau de bord
   ne justifie pas ces ouvertures. Gardez **18789** inaccessible depuis Internet.
   Examinez séparément **IPv4** et **IPv6**, les interfaces et l’ordre des règles.
   L’option **`--dry-run`** affiche les modifications prévues mais **ne les applique
   pas** : une simulation réussie **ne prouve pas** que SSH restera accessible.
4. **Activer seulement après ces vérifications.** Suivez la procédure UFW de votre
   distribution, avec le secours prêt ; ne forcez pas la confirmation de sécurité
   d’une session distante. Après application, ouvrez une **seconde connexion** SSH
   réellement nouvelle, **sans multiplexage**, sur le bon port ; vérifiez les droits
   d’administration et l’accès privé habituel avant de fermer les sessions conservées.
   En cas de perte d’accès, utilisez la console et la procédure de retour arrière,
   plutôt qu’une désactivation générale improvisée.

**Contrôler le résultat, pas seulement « active ».** Relisez les règles puis
vérifiez les services autorisés et l’absence d’accès public à la passerelle
**depuis un autre réseau**, sur les adresses IPv4 et IPv6 utilisées, uniquement
sur vos propres serveurs. `ufw status` ne décrit pas tout le filtrage de l’hôte
ni celui du fournisseur. **Docker** peut détourner le trafic des ports publiés
avant les chaînes utilisées par UFW : « active » ne prouve pas leur protection.
Consultez la documentation Docker correspondant au backend réellement employé ;
ne considérez pas les conseils du point 5 comme universels.

**Sources et limites — 2026-12-18 :**
[pare-feu Ubuntu](https://documentation.ubuntu.com/server/how-to/security/firewalls/),
[manuel UFW — administration distante, rapports et IPv6](https://manpages.ubuntu.com/manpages/noble/en/man8/ufw.8.html),
[interaction Docker/UFW](https://docs.docker.com/engine/network/packet-filtering-firewalls/).
Relecture documentaire uniquement : **aucun pare-feu réel modifié**, aucun accès
SSH ni filtrage réseau utilisateur éprouvé. Ne cochez ce point qu’après vos essais.

### 5. ☐ Docker : vérifier le backend et les ports réellement publiés

**UFW actif ne suffit pas.** Avec **Docker Engine sur Linux**, le trafic des
ports publiés peut être détourné avant les chaînes utilisées par UFW. Ce point
concerne les réseaux **bridge** ; les modes `host`, `macvlan` et `ipvlan`, Docker
Desktop et les autres déploiements demandent une vérification adaptée. Ne copiez
pas un bloc dans `/etc/ufw/after.rules` en le supposant universel.

1. **Identifier le moteur et le réseau.** Sur le bon hôte et le bon contexte
   Docker, relevez version, réseau, ports publiés et configuration effective du
   démon, notamment **`firewall-backend`**. Avec le backend **iptables**, les
   règles de **`DOCKER-USER`** précèdent celles de Docker dans le filtrage des
   paquets transférés. Avec le backend **nftables** natif, il **n’y a pas de
   chaîne DOCKER-USER** créée par Docker : les règles personnalisées vont dans
   des tables séparées, avec les hooks et priorités adaptés. Une ancienne chaîne
   peut subsister après migration ; sa présence seule ne prouve pas son usage.
   La documentation consultée qualifie encore ce backend nftables d’expérimental.
   Ne migrez pas le backend simplement pour appliquer cette checklist.
2. **Contrôler la publication avant de changer le pare-feu.** Le Compose du kit
   utilise `127.0.0.1:${OPENCLAW_GATEWAY_PORT:-18789}:18789` : adresse de
   publication sur l’**hôte**, port hôte configurable, puis **port interne**
   du conteneur. Le `--bind lan` de la passerelle concerne le **conteneur** ;
   ce n’est pas une publication sur toutes les interfaces de l’hôte. Vérifiez
   les paramètres du conteneur réellement lancé, pas seulement le fichier.
   Gardez cette publication locale et le tunnel privé ; ne remplacez pas
   `127.0.0.1` par `0.0.0.0` pour résoudre un problème d’accès. Examinez aussi
   **IPv4**, **IPv6**, le **routage direct** et les modes du réseau : le mapping
   seul ne décrit pas tous les chemins. Docker signale une limite pour les
   versions **antérieures à 28.0.0** : des voisins du même segment réseau peuvent
   atteindre des ports publiés sur localhost. Utilisez une version maintenue.
3. **Adapter une politique, sans recette aveugle.** Préparez le secours par
   **console du fournisseur**, la sauvegarde et le **retour arrière** des points
   4 et 6. Avec iptables, les paquets ont déjà subi le **DNAT** lorsqu’ils
   atteignent `DOCKER-USER` : un filtre de destination simple vise le port interne,
   pas nécessairement le **port publié** sur l’hôte. La source Docker explique
   le suivi de connexion nécessaire pour retrouver la destination initiale.
   Tenez compte des interfaces, des connexions établies et des **connexions
   sortantes** utiles au modèle, au DNS et aux messageries. Ne faites pas confiance
   à tous les réseaux privés ni aux ports **80/443** par principe ; n’autorisez
   que les services et sources nécessaires. **Ne modifiez pas** directement les
   tables gérées par Docker et ne désactivez pas sa gestion du pare-feu pour
   faire fonctionner UFW : cela peut casser le réseau ou exposer des services.
   Suivez la documentation du backend et de la distribution pour la persistance.
4. **Vérifier après application volontaire.** Depuis un **autre réseau**, sur
   **vos propres serveurs** uniquement, contrôlez les adresses IPv4 et IPv6,
   les ports et protocoles réellement concernés, y compris **UDP** si utilisé.
   Testez aussi la nouvelle connexion SSH, l’accès privé à la passerelle et les
   services nécessaires. Un scan TCP depuis un seul endroit ne prouve pas
   l’absence de toute exposition ; aucun résultat universel « SSH + 80/443 »
   n’est attendu. Recontrôlez lors d’un redémarrage planifié : une règle présente
   maintenant n’est pas forcément persistante. Un port fermé ne remplace pas
   l’authentification ni la vérification des droits OpenClaw.

**Sources et limites — 2026-12-23 :**
[Docker, pare-feu et UFW](https://docs.docker.com/engine/network/packet-filtering-firewalls/),
[backend iptables et DNAT](https://docs.docker.com/engine/network/firewall-iptables/),
[backend nftables et migration](https://docs.docker.com/engine/network/firewall-nftables/),
[publication des ports et routage](https://docs.docker.com/engine/network/port-publishing/).
Relecture documentaire et cohérence du kit uniquement : **aucun pare-feu réel
modifié**, aucune installation Docker ni isolation réseau utilisateur éprouvée.
Ne cochez ce point qu’après vos vérifications.

### 6. ☐ SSH : vérifier le secours avant de restreindre les accès

Ce point concerne **OpenSSH sur l’hôte du VPS**, pas la passerelle OpenClaw ni
son conteneur. **Avant toute désactivation** du mot de passe, suivez cet ordre :

1. **Préparer le secours.** Gardez la **session actuelle ouverte**. Vérifiez que
   vous pouvez réellement ouvrir la **console du fournisseur**, vous authentifier
   sur le serveur et y administrer sa configuration : ce chemin doit être
   **indépendant de SSH**. Un bouton « console » visible ou une autre fenêtre SSH
   ne suffit pas. Si ce secours manque ou si vous ne savez pas l’utiliser,
   **ne poursuivez pas** la désactivation ; consultez la procédure de votre fournisseur.
2. **Tester la clé.** Depuis votre ordinateur, ouvrez une **seconde connexion**
   vers le même serveur, le bon **compte** et le bon **port**, sans fermer la
   première. Exigez une **nouvelle connexion réseau**, sans réutiliser une session
   par **multiplexage** : pour le client OpenSSH, `ControlPath none` désactive ce
   partage. Vérifiez que l’authentification par **clé publique** aboutit, sans repli
   sur le mot de passe du serveur, et que les droits nécessaires à l’administration
   fonctionnent. La **phrase secrète** qui déverrouille localement votre clé privée
   n’est pas le mot de passe du compte distant. Ne copiez ni ne publiez la clé privée.
3. **Préparer et valider.** Conservez une copie privée de la configuration SSH
   actuelle et le moyen de la rétablir depuis la console. Identifiez le binaire,
   le fichier et les options réellement utilisés par le service ; le défaut
   `/etc/ssh/sshd_config` n’est pas une garantie. Lisez aussi les fichiers `Include`
   et les blocs `Match` applicables au compte et à l’adresse de connexion.
   `PasswordAuthentication no` désactive la méthode « password », **pas à lui seul
   tous les accès par mot de passe** : `KbdInteractiveAuthentication` et **PAM**
   peuvent encore en demander un. Examinez aussi `AuthenticationMethods` ; ne
   supprimez pas à l’aveugle un second facteur requis. Adaptez la politique à votre
   cible, plutôt que d’ajouter une ligne en fin de fichier en supposant qu’elle gagne.
   **Avant application**, utilisez le mode de validation `sshd -t` avec le bon
   fichier (option `-f` si nécessaire), les options du service et les droits
   requis selon votre distribution. `sshd -T`, avec le contexte de connexion
   fourni par `-C` pour les règles `Match`, permet de lire la configuration
   effective. Ces contrôles ne démarrent pas le serveur ; un succès **ne prouve pas**
   qu’une nouvelle connexion sera autorisée. En cas d’erreur, corrigez d’abord,
   sans rechargement ni redémarrage.
4. **Appliquer et retester.** Suivez la procédure de votre **distribution** et de
   son gestionnaire de services. Un **rechargement** (`reload`) demande la relecture
   de la configuration ; OpenSSH traite `SIGHUP` en réexécutant le démon avec ses
   options initiales. Un **redémarrage** (`restart`) arrête puis relance le service :
   ce n’est pas un synonyme, ni un repli automatique si le rechargement échoue.
   Le nom du service, la disponibilité de `reload` et le sort des sessions ouvertes
   dépendent du système : aucune commande universelle ni maintien garanti de la
   session. Gardez donc le secours indépendant prêt. Après application, refaites
   une nouvelle connexion par clé, sans multiplexage, et vérifiez les droits et
   l’accès privé habituel avant de fermer les sessions conservées. En cas d’échec,
   utilisez la session encore disponible ou la console pour rétablir la configuration
   conservée, la valider, puis suivre la procédure d’application du système.

**Sources et limites — 2026-12-18 :** OpenSSH portable, révision
`f4fd1fd49680566003e4411484bd15620e7c9b35` :
[validation et SIGHUP](https://github.com/openssh/openssh-portable/blob/f4fd1fd49680566003e4411484bd15620e7c9b35/sshd.8#L64-L121),
[modes de test](https://github.com/openssh/openssh-portable/blob/f4fd1fd49680566003e4411484bd15620e7c9b35/sshd.8#L217-L236),
[configuration et authentification](https://github.com/openssh/openssh-portable/blob/f4fd1fd49680566003e4411484bd15620e7c9b35/sshd_config.5),
[multiplexage client](https://github.com/openssh/openssh-portable/blob/f4fd1fd49680566003e4411484bd15620e7c9b35/ssh_config.5#L715-L768),
[traitement du signal dans le code](https://github.com/openssh/openssh-portable/blob/f4fd1fd49680566003e4411484bd15620e7c9b35/sshd.c#L535-L564).
Le secours par console est une précaution à qualifier chez votre fournisseur,
pas une fonction OpenSSH garantie. Relecture documentaire uniquement : **aucun
accès SSH réel testé**, aucune console fournisseur, configuration active ou
installation multi-distribution éprouvée. Ne cochez ce point qu’après vos contrôles.

### 7. ☐ HTTPS via reverse proxy : uniquement avec les précautions officielles

La doc officielle préfère le tunnel SSH ou Tailscale (point 3). Si vous exposez
quand même le tableau de bord derrière un domaine HTTPS (voir GUIDE.md) :

- La passerelle garde un **jeton obligatoire** (point 2) ;
- Le proxy est le **seul** chemin d'accès (port 18789 fermé au public) ;
- Vous déclarez le proxy dans la configuration — **uniquement son adresse** :

```json5
{
  gateway: {
    trustedProxies: ["172.17.0.1"],          // IP du proxy (127.0.0.1 si natif ; 172.17.0.1 si Docker)
    controlUi: { allowedOrigins: ["https://votre-domaine.fr"] }
  }
}
```

- Le proxy doit **écraser** les en-têtes de transfert (sinon un visiteur peut
  usurper son adresse) ;
- Jamais d'exposition sur `0.0.0.0` sans authentification. Si un avertissement de
  sécurité apparaît au démarrage ou dans les journaux, lisez-le avant de continuer.

### 8. ☐ Désactiver la découverte locale si elle est inutile

**Le mode `minimal` ne désactive pas Bonjour/mDNS.** Quand le plugin `bonjour`
est actif, il réduit les informations annoncées, mais peut encore diffuser la
présence de la passerelle sur le réseau local. La documentation actuelle indique
un démarrage automatique sur macOS ; Linux et les autres hôtes demandent une
activation explicite. En conteneur détecté, le multicast est désactivé par défaut
si aucune variable ne le force : ne présumez pas du réglage réellement appliqué.

Pour supprimer le **multicast local**, identifiez le **même compte**, le **même
profil** et le fichier de configuration de la passerelle. Sauvegardez ce fichier,
puis fusionnez ce fragment **sans remplacer** les autres réglages :

```json
{
  "discovery": {
    "mdns": { "mode": "off" }
  }
}
```

Il va dans la configuration OpenClaw (habituellement
`~/.openclaw/openclaw.json` en installation classique ;
`donnees/etat/openclaw.json` dans le Docker du kit, sur son hôte).
`off` conserve le plugin, mais coupe ses annonces locales. La documentation
actuelle prévoit une application à chaud du changement de mode ; contrôlez
sa prise en compte sur votre version, sans redémarrage réflexe.

**Alternative liée au déploiement :** placez la variable suivante dans
l’environnement du **processus** de la passerelle, **pas dans le JSON** :

```dotenv
OPENCLAW_DISABLE_BONJOUR=1
```

Une affectation dans un autre terminal ne modifie pas un service déjà lancé.
Le Compose du kit transmet cette variable depuis son `.env` ; changer ce fichier
nécessite une **recréation** contrôlée du conteneur avec le bon projet et ses
volumes, pas un simple `docker compose restart`. Préparez cette opération selon
le GUIDE, sans effacer les données ni activer la découverte pour la tester.

**Vérifier sans confondre découverte et sécurité réseau :** contrôlez la
configuration effective et les journaux `bonjour:` ; si nécessaire, observez
les annonces depuis le **même réseau local** (outils décrits dans la source).
Une absence de résultat **ne prouve pas** l’arrêt de la passerelle : le multicast
peut être filtré. Vérifiez séparément que votre accès privé habituel fonctionne.
Désactiver mDNS ne désactive pas un éventuel **wide-area DNS-SD**, ne change pas
`gateway.bind`, ne ferme aucun port et ne remplace ni **pare-feu** ni
**authentification**. Gardez ces protections et votre accès SSH/Tailnet.

**Sources et limites — 2026-12-17 :**
[Bonjour et modes de découverte](https://docs.openclaw.ai/gateway/bonjour),
[exposition réseau](https://docs.openclaw.ai/gateway/security/network-exposure)
et [limites de Compose restart](https://docs.docker.com/reference/cli/docker/compose/restart/).
Relecture documentaire et cohérence du kit uniquement : **aucun réglage actif
modifié**, aucune diffusion réseau ni installation utilisateur testée.

### 9. ☐ Protéger vos secrets

- `.env` : jamais publié, jamais sur GitHub — `chmod 600 .env` ;
- le jeton du tableau de bord ne se partage pas (même à un « ami ») ;
- les **sauvegardes contiennent des identifiants** : rangez-les dans un endroit
  sûr, et chiffrez si vous les copiez chez un hébergeur externe ;
- en cas de doute : générez de nouveaux secrets et remplacez les anciens.

### 10. ☐ Verrouiller les messageries connectées

Chaque messagerie branchée (Telegram, Discord…) est une porte d'entrée.

- Messages privés : mode **appairage** ou liste d'autorisation, jamais « ouvert à tous » ;
- dans les groupes : exiger une **mention** (ou liste stricte) avant que l'agent réponde ;
- si plusieurs personnes écrivent au bot, activer `session.dmScope: "per-channel-peer"`
  (chaque conversation reste isolée des autres).

### 11. ☐ Auditer la bonne installation avant de corriger

**Choisissez la cible.** Utilisez le **même compte**, le **même profil** et les
mêmes chemins de configuration que la passerelle concernée. Un contrôle lancé
sur votre ordinateur ne décrit pas automatiquement celle du VPS. Ne le lancez
pas en administrateur pour contourner un refus d’accès.

Pour une installation classique, commencez sans sonde active ni correction :

```bash
openclaw security audit
# Variante structurée, à examiner en privé :
openclaw security audit --json
```

Avec le **Docker du kit**, depuis le **dossier du kit** et dans le **conteneur
déjà démarré** de la bonne passerelle :

```bash
docker compose exec -T openclaw-gateway node dist/index.js security audit
```

Cette commande utilise la configuration montée et le runtime du conteneur ; elle
ne démarre pas la passerelle. Si le service est arrêté, identifiez la cause avec
le GUIDE (section 7) plutôt que de lancer un autre conteneur pour ce contrôle.
Le résultat porte sur cet environnement : il ne valide pas le pare-feu de l’hôte
ni l’exposition réelle des ports depuis Internet.

**Distinguez les trois modes :**

- Sans option, l’audit inspecte configuration et fichiers en **lecture seule**,
  sans charger les collecteurs de sécurité des runtimes de plugins. Il peut
  résoudre les références de secrets prises en charge ; une référence inaccessible
  peut produire `secretDiagnostics`. Ce n’est pas une garantie de fonctionnement
  du modèle ni un inventaire exhaustif du serveur.
- `--deep` ajoute une tentative de contrôle de la **passerelle active** et les
  collecteurs de sécurité des **plugins** : ce n’est pas seulement plus de texte.
  Réservez-le à une cible identifiée et à des plugins de confiance, après lecture
  de la référence officielle. Un contrôle distant incomplet n’est pas une validation.
- `--fix` **modifie** certains réglages et **permissions**, notamment des
  `groupPolicy` ouvertes vers une liste d’autorisation. Avant de l’envisager,
  faites une **sauvegarde** privée et examinez les changements pris en charge.
  Il **ne renouvelle pas** les secrets, **ne désactive pas** les outils et
  **ne change pas** les choix d’exposition réseau. Ce n’est pas une réparation
  générale ; ne l’ajoutez pas automatiquement pour faire disparaître une alerte.

**Lisez, corrigez de façon ciblée, puis recontrôlez.** Traitez les accès ouverts
avec outils puissants et l’exposition réseau en priorité, puis les permissions
et les plugins. Lisez le `checkId`, le détail et la recommandation de chaque
constat, pas seulement le compteur. Les constats **masqués** par une suppression
restent dans `suppressedFindings` en JSON : zéro alerte active **ne prouve pas**
que tous les risques sont corrigés. Après une modification volontaire, relancez
l’audit sur la même cible et vérifiez séparément le service et l’usage attendu.

Gardez le rapport privé : **ne publiez pas** de secrets, chemins personnels,
identifiants, configuration complète ou journaux bruts. N’insérez pas de jeton
ou de mot de passe dans une commande enregistrée dans l’historique pour obtenir
un résultat plus rassurant ; suivez le mode d’authentification documenté.

**Sources et limites — 2026-12-16 :**
[référence security](https://docs.openclaw.ai/cli/security),
[périmètre et priorité des constats](https://docs.openclaw.ai/gateway/security/running-the-audit)
et [Compose exec](https://docs.docker.com/reference/cli/docker/compose/exec/).
Relecture documentaire et cohérence du kit vérifiées : **pas un audit réel**
d’une installation utilisateur, aucun réglage ni service actif modifié.

### 12. ☐ Tester les sauvegardes et préparer le retour arrière

Une archive vérifiée n’est **pas une restauration testée**. Avant de cocher ce
point, suivez la **section 5 du [GUIDE.md](GUIDE.md)** pour identifier compte,
profil, configuration et installation, puis choisissez **une seule** méthode :

- `MODE=classique bash scripts/sauvegarde.sh` : destination par défaut
  `~/Backups/openclaw` (ou votre `DOSSIER_BACKUPS`).
- `MODE=docker bash scripts/sauvegarde.sh` : `sauvegardes/` du kit, avec le bon
  contexte/projet Compose, les montages et la passerelle déjà démarrée.

Le script crée une archive locale avec `--verify`, puis applique sa rétention :
ce n’est ni une copie distante ni un chiffrement. Contrôlez le résultat et le
périmètre du manifeste. Les archives peuvent contenir des **secrets** et des
connexions enregistrées : protégez-les, chiffrez toute copie externe et vérifiez
que cette copie reste récupérable. Ne copiez pas systématiquement `sauvegardes/`
si votre installation classique écrit ailleurs.

Préparez un essai avec une **version** compatible dans un **environnement isolé**,
sans écraser ni activer l’installation courante. La commande officielle
`openclaw backup restore` prépare une récupération ; son activation et les
contrôles de fonctionnement restent distincts. Avec PostgreSQL, préparez aussi
la cible de base de données dédiée (GUIDE, section 5.3).

**Sources et limites — 2026-12-17 :**
[restauration officielle](https://docs.openclaw.ai/cli/backup#restore-a-full-archive)
et sources épinglées en section 5 du GUIDE. Relecture documentaire uniquement :
aucune sauvegarde ou restauration utilisateur, ni compatibilité multi-OS éprouvée.

**En cas de doute (compte peut-être exposé) :** repassez la passerelle en `loopback`,
coupez les canaux, arrêtez le proxy, changez le jeton, puis relancez l'audit (point 11).

---

## Routine express — 5 minutes par mois

1. ☐ `openclaw update` puis `openclaw --version` (à jour ?)
2. ☐ `openclaw security audit` (des points critiques ? corrigés ?)
3. ☐ `sudo ufw status` (toujours aussi fermé ?)
4. ☐ Sauvegarde récente ? copiée ailleurs ? (point 12)

---

## Pour aller plus loin (doc officielle)

- Guide sécurité complet : [docs.openclaw.ai/gateway/security](https://docs.openclaw.ai/gateway/security)
- Checklist d'exposition (avant d'ouvrir un accès) : [docs.openclaw.ai/gateway/security/exposure-runbook](https://docs.openclaw.ai/gateway/security/exposure-runbook)
- Exposition réseau (bind, pare-feu, reverse proxy) : [docs.openclaw.ai/gateway/security/network-exposure](https://docs.openclaw.ai/gateway/security/network-exposure)
- Secrets et stockage : [docs.openclaw.ai/gateway/security/secrets-and-storage](https://docs.openclaw.ai/gateway/security/secrets-and-storage)

**Une question ?** Le support communautaire vit sur
[communaute-ia.fr](https://communaute-ia.fr) — et le code source du kit sur
[GitHub (mael-ctrl/openclaw-france-communaute)](https://github.com/mael-ctrl/openclaw-france-communaute).
