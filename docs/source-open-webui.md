# Veille Open WebUI — croissance livrée depuis la reprise du 8 décembre 2026

## Une amélioration

Ajout du flux primaire `https://github.com/open-webui/open-webui/releases.atom`,
libellé « Open WebUI (releases, préversions incluses) », anglais, priorité 3.
Le catalogue passe de **53 à 54 sources** ; les 53 entrées antérieures sont
identiques et dans le même ordre. Le constructeur existant projette cette
entrée dans l'export OPML et le compteur de Transparence.

Effet attendu : compléter la veille sur les interfaces IA auto-hébergées et
leurs connexions aux modèles locaux, à côté du blog Ollama. Aucun gain
d'audience mesuré et aucune release annoncée comme déjà publiée par le média.
Pas de code amont copié, installé ou exécuté, ni dépendance ajoutée.
Budget DeepSeek **30 €/mois**, quotas et fenêtre de fraîcheur de **trois jours**
conservés. La priorité départage les dates égales, pas les volumes par source.
Les préversions sont signalées, pas filtrées.

## Qualification en lecture seule

- Recherche GitHub puis dépôt primaire [open-webui/open-webui](https://github.com/open-webui/open-webui).
  README consulté à `f8e9e6cef585b4bb83029d717ac4bef47ddb2a28` ;
  dernier push API observé `2026-12-08T03:10:25Z`, distinct de la date des releases.
- API licence `NOASSERTION`, **pas absence de licence** : lecture de
  [LICENSE](https://github.com/open-webui/open-webui/blob/f8e9e6cef585b4bb83029d717ac4bef47ddb2a28/LICENSE)
  et de `LICENSE_HISTORY`, octets vérifiés contre leurs OID Git. Licence
  spécifique Open WebUI avec condition de conservation de marque et exceptions ;
  matériaux antérieurs sous leurs licences historiques. Référencer le flux
  n'est pas adopter le code ni qualifier l'ensemble sous MIT/BSD.
- HTTPS strict à **07:25:39 UTC le 8 décembre** : HTTP 200,
  `application/atom+xml; charset=utf-8`, **639 303 octets**,
  SHA256 `6fa594330268df04c37581e9cbbe84f12fc323d180130d4a46fb7131b4807a8b`.
- Vrai parseur du média sur la capture conservée : dix entrées datées,
  une récente, **v0.14.0**, date du flux `2026-12-07T23:23:39+00:00`.
  Collecteur isolé avec les règles courantes : un candidat au premier passage,
  zéro au second ; aucune date réécrite, aucune fenêtre élargie.

## Validation locale

Base `7e94f65a3fdf87d4e3116b513f58f469fb82f04e`.
Le Bureau est illisible depuis ce contexte et le pull rebase du clone partagé
est refusé pour conflits. Ils restent intacts ; pull réussi seulement dans
le worktree isolé. Dernier rapport de vague relu, ses **998 pièces de projection**
vérifiées sans importer ses autres chantiers.

Contrat `tests/test_source_open_webui.py` : rouge puis vert sur l'entrée
unique et ses projections exactes. **580 tests Python réussis**, puis vrai
`engine/run.py --essai --sans-redaction` terminé à **07:32:15 UTC** :
**3 027 pages**, zéro rédaction payante, transfert ou post Bluesky.
**839 fichiers protégés** (preuves/publications/contenus) identiques,
préfixe du journal intact. Les écritures de collecte/statistiques de l'essai
restent dans sa copie privée ; aucune donnée de recette reprise dans Git.
Clé chargée seulement pour lire le solde, jamais affichée. Les refus des flux
tiers constatés durant l'essai sont conservés sans correction hors périmètre.

Preuves privées sous `crabe-chantiers/croissance/2026-12-08-open-webui/` :
qualification, rouge/vert, suite, essai et `validation.json`. Une seule copie
de recette séquentielle, aucun ancien lot purgé. Ces contrôles locaux sont
distincts de la publication vérifiée ci-dessous.

## Publication vérifiée le 8 décembre à 07:52 UTC

Commit de l'amélioration **`c066457f5420d2fe370f76acfaa8a3433b8f5516`** :
les trois blobs ont été relus identiques sur `main` distant après rebase du
seul commit, avec uniquement des compléments de gouvernance entre les bases.
Dispatch unique **`48011643723`**, sans nouvelle relance ni annulation par
la mission. L'ancien run `48007971657` a été attendu jusqu'à sa réussite à
**07:51:14 UTC**, pipeline et sauvegarde compris.

Préflight à **07:52:01 UTC** : listes paginées des cinq statuts actifs,
totaux contrôlés, seul le nouveau catalogue encore actif ; aucun moteur
local de production détecté. Ce contrôle n'est pas un verrou transactionnel.
Clé hôte épinglée avant le secret, sauvegardes des cibles et préimages exactes,
transfert des deux seuls fichiers par `.part` puis renommage atomique :

- `/veille/sources.opml` : **54 couples nom-URL exacts**, **6 842 octets**,
  SHA256 `0a06134a1723c361eae359c9412496d214577fbc944c662ea3fb6004a641eea6` ;
- `/transparence/` : **seul compteur passé de 53 à 54**, **42 579 octets**,
  SHA256 `32778f23727e5620e367b6efdb0122ad17d5f7d4decdd16b979412a109a5140a`.

Relectures SFTP exactes, deux lectures HTTPS puis recontrôle indépendant
SFTP/HTTPS à **07:52:21 UTC**, sans écart. Autres octets/statistiques de
Transparence, règles racine/veille et CORS Skool conservés. Preuves privées :
`livraison/preflight.json`, `livraison/https-result.json` et
`recontrole-01/result.json`. Aucun autre contenu ni donnée de recette transféré.

Le cloud était encore aux contrats au relevé de **07:53 UTC** : cette
livraison ciblée ne vaut pas clôture du pipeline ou sauvegarde de son état.
La sauvegarde réussie de l'ancien run reste distincte. Aucune brève Open
WebUI publiée ni hausse de trafic n'est déduite de l'ajout du flux.

**Complément à 07:55:36 UTC : contrats cloud réussis à 07:55:16**, pipeline
en cours et sauvegarde encore en attente. Aucun nouveau dispatch. Le pull
de clôture récupère aussi une évolution voisine du hub sans la réappliquer ;
les 580 tests ci-dessus décrivent bien notre recette figée, pas une nouvelle
suite sur tous les changements voisins.
