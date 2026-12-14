# Veille Microsoft Agent Framework — qualification du 14 décembre 2026

## Une amélioration

Ajout du flux officiel `https://github.com/microsoft/agent-framework/releases.atom`,
libellé « Microsoft Agent Framework (Python et .NET, préversions incluses) »,
anglais, priorité 3. Le catalogue passe de **58 à 59 sources** ; les 58 entrées
précédentes et leur ordre sont conservés. Réemploi du collecteur existant,
de l'export OPML et du compteur de Transparence, sans nouveau moteur.

Effet attendu : couvrir directement les annonces Python et .NET de ce framework
d'agents. Ce flux ne couvre pas le dépôt Go séparé. Aucun gain d'audience mesuré,
aucune nouvelle brève promise : les dix entrées observées sont **hors de la fenêtre
de trois jours**. Ni redatation ni élargissement de fenêtre pour les faire entrer.
Quotas et plafond DeepSeek **30 €/mois** inchangés ; la priorité ne départage
que les dates égales, elle n'est pas un quota par source.

## Qualification primaire

- Recherche GitHub puis dépôt canonique [microsoft/agent-framework](https://github.com/microsoft/agent-framework),
  non archivé ; licence principale **MIT**, dernier push observé
  `2026-12-13T14:34:10Z`. Révision épinglée
  **`b9385bb774ec1d3a19d736606c38618cc4c75f21`**.
- README et LICENSE conservés, octets vérifiés contre leurs OID Git.
  Le README distingue Python/.NET et le dépôt Go. Aucun code amont copié,
  installé ou exécuté ; les capacités commerciales annoncées ne sont pas auditées.
- Capture HTTPS stricte du **14 à 05:02:58 UTC** : **200**, **406 866 octets**,
  SHA256 `4284636a77c42005ee991a51ccc4e20b3c168d99419340b9fee08cdacf901767`.
- Parseur/transport réels : **dix entrées**, toutes datées, aucune future,
  **zéro candidate récente**. Replay sur le XML conservé avec état privé :
  zéro candidate aux deux passages. L'essai global confirme zéro entrée neuve.
- Les deux versions les plus récentes observées sont `python-1.27.0` et
  `dotnet-1.29.0` ; dates API `published_at` du 8 décembre conservées séparément
  des dates Atom. Les préversions restent possibles, sans filtre de stabilité.

## Recette locale initiale

Mission commencée le 13, contrôles ci-dessus exécutés le 14 : les sondes ne sont
pas antidatées. Base **`f3eb7f74e4d435195a8ac75b71eab84c9ca915a8`**.
Le Bureau est illisible depuis ce contexte et le clone partagé contient six
conflits et un journal indexé : laissés intacts. Worktree indépendant sur
`origin/main`, `pull --rebase` réussi uniquement ici. Dernier rapport de vague
et manifeste relus ; aucun lot préparatoire importé.

- `tests/test_source_agent_framework.py` : **rouge puis vert** ; présence unique,
  projection OPML exacte et compteur cohérent.
- **633 tests Python réussis** dans une copie isolée ; **1 329 fichiers suivis
  inchangés** après la suite et dans le worktree de livraison.
- Vrai `engine/run.py --essai --sans-redaction` réussi : **3 104 pages**,
  zéro rédaction payante, transfert ou publication Bluesky. Clé chargée seulement
  pour lire le solde, jamais affichée. Les quatre erreurs de flux tiers restent
  consignées dans `essai.log`, sans correction hors périmètre.
- Seuls état de collecte, statistiques et journal de la copie ont changé ;
  préfixe du journal intact, manifestes préservés, aucune donnée de recette
  reprise en production.
- Garde des liens sur le build réel : **115 161 références contrôlées,
  zéro erreur**, budgets existants respectés.

Preuves privées : `crabe-chantiers/croissance/2026-12-13/` — `evidence/`,
`rouge.log`, `vert.log`, `suite.log`, `essai.log`, `validation.json`, `liens.json`.
La recette locale ne prouve pas la publication. Vérifier séparément les blobs
Git distants, le workflow et les projections HTTPS ; ne pas devancer un ancien
run encore susceptible de republier le catalogue à 58 sources.

## Livraison ciblée vérifiée le 14 à 08:39 UTC

Commit d'ajout **`27697a9e324333055b1a6fd0459bdad56bde6b81`**, trois blobs
relus sur `origin/main`. Le premier push a été refusé après une mise à jour
voisine de `data/trafic.json` : seul notre commit a été rebasé, sans fusion
forcée ni reprise des conflits du clone partagé.

**637 tests Python réussis** après intégration du podcast et du diagnostic de
port du kit voisins ; **1 337 fichiers suivis préservés** avant/après suite.
Après l'avancée trafic seule, six contrats source/OPML rejoués avec succès.
Les résultats initiaux 633 et leur base restent conservés séparément.

Dispatch unique **`49240860731`**, annulé en attente **sans job**. Le successeur
**`49243695151`** utilise `55f1b1884db5e2d9235e579edd94e4548a61c4fa` :
ascendance du commit d'ajout et identité des trois fichiers vérifiées.
Aucun run annulé par cette mission, aucun second dispatch. L'ancien run
**`49239178061`**, au catalogue de 58 sources, a terminé **avec succès à
08:38:39 UTC**, pipeline et sauvegarde compris ; les expirations des watchers
locaux ne constituaient pas des échecs du workflow.

Après cette clôture : inventaire paginé des cinq statuts actifs, catalogues
vérifiés, aucun producteur local détecté. Ce contrôle n'est pas un verrou
transactionnel. Clé hôte épinglée avant secret, préimages SFTP/HTTPS conformes
au parent et sauvegardées ; publication par `.part` puis renommage de **deux
cibles seulement**, sans données de recette :

- `/veille/sources.opml` : **59 couples nom-URL exacts**, SHA256
  `dd50b70833ea93ecde70f4dfecfd25bf2d68c7b055a91912dfca30d9db5fadb1` ;
- `/transparence/` : **seul compteur passé de 58 à 59**, SHA256
  `a6a55000aced563e6b78fae4cbf79e8776e76d991acb68845a93f45a14a9c7c8`.

Première comparaison HTTPS discordante après relecture SFTP exacte : refus et
corps conservés, aucune réécriture pour le masquer, cause non établie.
Recontrôle neuf : **deux paires SFTP/HTTPS canoniques exactes**, statuts 200,
terminées à **08:39:58 UTC**. Témoins `.htaccess` racine, veille et CORS Skool
inchangés. Pièces : `livraison/preflight.json`, `sftp-result.json` et
`recontrole-https-01/result.json` avec les corps.

Le successeur cloud est encore dans les contrats au dernier relevé : publication
ciblée vérifiée, **pas** clôture de son pipeline ni de sa sauvegarde.
