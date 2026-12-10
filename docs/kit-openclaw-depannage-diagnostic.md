# Kit OpenClaw — diagnostiquer avant de réinstaller

## Périmètre du 10 décembre 2026

Une seule intégration : candidat n° 1 du relais de préparation du 10 décembre. Dans le tableau de dépannage du GUIDE, le symptôme « La passerelle ne tourne pas » prescrivait installation/redémarrage ou `compose up` avant diagnostic. Le nouveau conseil commence par l’état et les journaux, cible le même compte/profil/contexte et rappelle de conserver les données et masquer les secrets. Aucune commande obsolète ou perte de données observée n’est alléguée.

La page publique `/openclaw/#depannage` était déjà correcte : HTML, README, scripts et section 6.3 du GUIDE préservés. Seuls GUIDE, ZIP, sommes et un contrat statique sont modifiés. Les autres candidats de la vague, notamment P9 et les clôtures podcast, ne sont pas intégrés. Les couvertures, balises et archives déjà livrées ne sont pas refaites ; les reliquats SEO ne sont pas déclarés clos.

## Sources et réemploi

Réemploi du moteur d’alignement ZIP existant, sans remplacement de son CLI historique. Aucun code amont incorporé ni installé. Référence : [openclaw/openclaw](https://github.com/openclaw/openclaw), **MIT** ; métadonnées relues le 10 décembre à 09:53:48 UTC, dernier push observé à 09:53:34 UTC. Licence et source représentative retéléchargées et vérifiées par OID Git, sans exécution.

Sources épinglées à `0b05080f208e12e519136b906b913a1246f7b51d` :
- [Diagnostic du service](https://github.com/openclaw/openclaw/blob/0b05080f208e12e519136b906b913a1246f7b51d/docs/gateway/troubleshooting/gateway-service-and-process.md#L11-L38) : état et journaux, causes distinctes.
- [Ordre des diagnostics](https://github.com/openclaw/openclaw/blob/0b05080f208e12e519136b906b913a1246f7b51d/docs/gateway/troubleshooting.md#L12-L22).
- [Installation du service](https://github.com/openclaw/openclaw/blob/0b05080f208e12e519136b906b913a1246f7b51d/src/cli/daemon-cli/register-service-commands.ts#L81-L119) : ce n’est pas une simple sonde.

## Recette réellement exécutée

Base propre `acb546143f0118233cbfeb86054f8740b6738d0f`. Pull partagé refusé pour conflits : état conservé. Pull réussi seulement dans le worktree isolé créé sur la pointe distante, sans reprise du rebase d’exploitation.

- **66 pièces du relais vérifiées** ; replay confiné de 12 contrats statiques, manifeste de 250 fichiers intact avant/après, canaris et refus conservés.
- Nouveau test appliqué d’abord à la base : **rouge d’assertion constaté**, puis vert après correction du GUIDE. Quatre postimages exactes au candidat préparé.
- `python3 -m unittest discover -s tests` dans une copie scratch : **616 tests réussis** en 285,948 s. Les transferts imprimés par les fixtures ne sont pas des transferts de production.
- Deux appels réels à `construction.construire()` dans cette copie, horloge commune de recette : **3 084 pages, 6 196 fichiers identiques**, **287 861 649 octets**, **854 fichiers sources données/contenus inchangés**. Cinq XML reparsés. Aucun moteur média modifié.
- ZIP déterministe **67 421 octets**, SHA-256 `fa6c8ceeb34697c475e0387f117e912e5b270e05eae95b8dde355cd3f6c0dadc`. Huit membres, sept non-cibles préservés jusque dans les flux compressés/métadonnées. Le GUIDE remplacé utilise un DEFLATE stocké déterministe : l’augmentation de taille n’est pas un ajout de fichiers. Sommes des deux kits contrôlées.
- Préflight SFTP : **trois cibles exactement conformes à la base**, **18 témoins existants sauvegardés** ; clé hôte contrôlée avant lecture du secret. Aucune écriture lors de ce préflight.

Preuves privées : `crabe-chantiers/site-quotidien/2026-12-10/` ; lot préparatoire immuable : `crabe-chantiers/hub-hermes/2026-12-10-vague-0930-depannage/`. Aucun ancien manifeste modifié, aucun nettoyage d’archives ni changement de cron/exploitation.

## Publication

**Hub publié le 10 décembre à 09:55:15 UTC**, commit `c2f625e0fa30f7321b130df49ed3fd4569fe8c99`. Six fichiers GitHub relus octet pour octet ; transfert SFTP ciblé des trois ressources par `.part` puis renommage et relecture exacte, **18 témoins préservés**. Deux recettes HTTPS achevées à **09:56:55 puis 10:05:13 UTC**, chacune avec **14 réponses**, **11 ressources exactes**, ZIP canonique et URL réellement liée exacts ; **43 contrats réussis sur les corps publics capturés** à chaque passage. Les huit membres individuels du kit sont inclus, pas seulement le ZIP. Relecture SFTP séparée également conforme.

**Dispatch unique `48519516270` créé à 09:55:04 UTC**, au commit du correctif. Au contrôle du **10:02:19 UTC**, il reste `pending`, sans job démarré ; le run précédent `48518853816` occupait le groupe de concurrence lors du relevé exhaustif. **Publication du hub vérifiée, clôture cloud média non acquise** : aucun résultat de contrats cloud, pipeline ou sauvegarde n’est déduit de cette file. `maj.yml` ne déploie pas le hub. Aucun run actif annulé, aucun redispatch en boucle ni modification d’exploitation pour accélérer la file.

## Limites

Le nouveau contrat vérifie le conseil documentaire, pas une installation ou restauration. Les contrats existants utilisent des doubles Docker/OpenClaw. Aucune installation multi-OS, restauration de volume, disponibilité d’un service réel ni gain d’audience n’est attesté. Les interruptions cloud et le rebase partagé restent des problèmes distincts de P9.
