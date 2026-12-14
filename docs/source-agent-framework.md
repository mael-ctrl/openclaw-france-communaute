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
