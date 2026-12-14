# P9 — identité exacte du workflow dans le lecteur hors réseau

## Périmètre du 14 décembre 2026

Une seule intégration ciblée : relais n° 1 du rapport de préparation du 14. Le banc P9 est déjà intégré ; ses 25 additions ne sont pas réappliquées. Les priorités SEO déjà livrées ne sont pas refaites. Le correctif prolonge ce même chantier sans activer de sauvegarde en production.

Le lecteur `outils/qualification_artifacts/after_run.py` exige maintenant exactement `.github/workflows/qualification-artifacts.yml` dans `run.path`, avant création de la restauration. Le collecteur appliquait déjà ce contrôle : aucun contournement de son acquisition authentifiée n'a été démontré. Les entrées hors réseau ne prouvent pas à elles seules leur provenance GitHub.

Deux cibles de code : une garde dans le lecteur, cinq tests dans `tests/test_p9_reader_identity.py`. Workflow manuel, sources embarquées, permissions, moteur, `maj.yml`, wrapper local, données et sceaux inchangés. Aucun second lot Telegram/podcast, contact ou modification de cron.

## Préparation et réemploi vérifiés

Base réelle : `091bd755255af8e1dede9aa7f954ca3c46153b56`. Pull du clone partagé refusé pour fichiers non fusionnés ; ses conflits sont préservés. Pull réussi seulement dans le worktree isolé. **49 pièces du manifeste parent et 131 pièces du lot enfant vérifiées** avant intégration.

Le patch préparé est conservé octet pour octet : `94448758e773f7686616fd1252bfb137d669eb44722aef476ac26cb4e704c349` (3 781 octets). Application sans adaptation ; postimages exactes, même après les corrections de portabilité voisines.

Chasse GitHub relue le 14 décembre :

| Dépôt | Licence | Révision épinglée | Dernier push observé |
|---|---|---|---|
| [actions/upload-artifact](https://github.com/actions/upload-artifact) | MIT | `cf430e030ddbb5b0abf93d22962f4752f3646cd9` | 07/10/2026 10:18:23 UTC |
| [actions/download-artifact](https://github.com/actions/download-artifact) | MIT | `9000827ccba6bdab643e8b6fd33ac0654aef8333` | 07/10/2026 10:19:59 UTC |

Quatre fichiers (licences et `action.yml`) retéléchargés aux révisions exactes, OID Git vérifiés. Aucun amont exécuté ni paquet ajouté ; correction du lecteur Python propre au projet.

## Recettes exécutées, pas seulement rapportées

- Rouge sur la base courante : cinq tests, **quatre échecs attendus**, témoin de restauration exacte positif. Autre workflow, champ absent, suffixe ressemblant et CLI indûment zéro reproduits ; refus attendu avant écriture.
- Après correctif : **67 tests P9 réussis**. Les corrections voisines avaient ajouté quatre contrats aux 63 de la préparation ; l'ancien total n'est pas réutilisé.
- **`python3 -m unittest discover -s tests` : 704 tests, 306,949 s, OK**, sans `-B`, échec, erreur ni skip.
- Deux builds isolés `construction.construire()`, horloge commune **14/12/2026 09:53:12.478012 UTC**, réseau refusé : **6 253 fichiers identiques, 293 099 676 octets ; 866 fichiers sources préservés**. Aucun fichier du banc dans la sortie publique ; aucun `data/` de recette importé.

Preuves privées : `crabe-chantiers/site/2026-12-14-p9-identite/` — préflight, empreintes, rouges/verts, suite complète et inventaires des builds. Les anciennes préparations restent immuables.

## Continuité cloud et publication

Le run précédent **`49249700798` est désormais `completed/cancelled`** : contrats réussis, pipeline annulé à **09:45:59 UTC**, consignation ignorée. Les logs montrent des transferts en cours puis l'annulation, au voisinage de la borne de job de 45 minutes. Il ne faut plus le présenter comme en cours, ni en déduire une sauvegarde réussie. Les preuves intermédiaires sont conservées.

**Au commit initial de cette garde : code et builds validés localement ; push, contrôle cloud et HTTPS après déploiement restaient à vérifier.** Seul le workflow média ordinaire `maj.yml` est dans le périmètre de dispatch ; pas le banc de qualification.

### Résultat final observé le 14 décembre, 11:55–11:56 UTC

- **Code publié `7e2bfd41e4c74d946242362aa70365fa85c73ca3`**, les quatre blobs distants relus exactement ; toujours présents après les runs. Le push et le dispatch sont confirmés, pas seulement demandés.
- **Run `49259352255`** sur ce commit : **704 tests Linux réussis en 293,921 s**, puis annulation pendant transfert à **10:40:41 UTC** ; consignation ignorée. L'annotation officielle du check-run précise : `The job has exceeded the maximum execution time of 45m0s`. Le journal de transfert ne va pas jusqu'à un bilan de déploiement réussi.
- **Successeur `49271406804`**, observé sur le même commit et non déclenché par cette mission : contrats réussis, pipeline annulé à **11:48:47 UTC**, consignation ignorée ; même annotation de durée maximale. Il n'est ni encore en attente ni une sauvegarde réussie. Aucun troisième dispatch par ce chantier.
- **HTTPS après ces arrêts : 12 réponses 200**, XML parsés ; `/podcast/`, `/robots.txt` et `/veille/sources.opml` exactement identiques au build local. Marqueur aux deux bornes identique, mais daté **14/12 08:00:04 UTC**, donc antérieur à ces runs. Aucun SHA déployé n'est déduit de ce seul marqueur ni des trois corps exacts.
- Le workflow de qualification n'a toujours aucun run `workflow_dispatch` dans le relevé complet : son unique run listé reste le rejet `push/failure` historique. Aucun transfert/rétention qualifié par substitution.
- Un appel de suivi local groupant deux fenêtres a dépassé le délai de l'outil ; les sorties partielles restent conservées, état GitHub relu séparément. Cette expiration locale n'a pas servi à conclure à l'annulation : seules l'API finale et ses annotations la prouvent.

**Intégration du code et contrats acquis ; clôture opérationnelle bloquée par le déploiement inachevé et l'absence de consignation cloud.** Priorité suivante : traiter ce dépassement et la conservation des données, séparément, sans multiplier des relances identiques ni augmenter implicitement les plafonds. Les conflits du clone partagé restent préservés. Le complément documentaire ne redéclenche pas de déploiement.


Même avec contrats cloud verts et site HTTP 200, **transfert réel du banc, acquisition indépendante après run, rétention, coordination des écrivains et reprise du rebase restent non qualifiés ; activation production fermée**. Cette garde n'est ni une sauvegarde durable ni une clôture globale de P9.
