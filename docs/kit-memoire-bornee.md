# Kit Hermes — mémoire bornée, 1er décembre 2026

## Une intégration, candidat public n° 1

Réemploi exact de l’addendum mémoire du 30, requalifié par le relais du 1er décembre. Le test et le texte n’étaient pas intégrés à `621eaaf` ; les trois cibles conservaient les octets de `715cb7f`. Les priorités SEO déjà livrées ne sont pas refaites. Cache/budget FTP expérimentaux et arbitrage Git restent privés, non activés.

Seul l’usage 6 de `demarrage.md` change : essai fictif dans un profil de test, état avant, confirmation par outil et relecture du fichier, nouvelle session du même profil, retrait éventuel d’une seule note après accord. Notes intégrées, instantané, historique et fournisseurs sont distingués ; aucune promesse d’effacement général. Les autres usages, exercices HTML, liens et fichiers du kit restent inchangés.

## Sources et réemploi

Référence : [NousResearch/hermes-agent](https://github.com/NousResearch/hermes-agent), **MIT**, révision préparatoire `8fe94adb872cd178e1987431c0266dc3261aec13`, dernier push API observé par la vague le 01/12 à 08:35:11 UTC. Source représentative : [tools/memory_tool.py](https://github.com/NousResearch/hermes-agent/blob/8fe94adb872cd178e1987431c0266dc3261aec13/tools/memory_tool.py). Métadonnées relues pendant l’intégration ; documentation officielle mémoire/fournisseurs/sessions relue le 1er décembre. Aucun code amont copié, moteur externe installé ou mémoire réelle modifiée. La notice garde sa date de rédaction du 30.

## Recettes exécutées

- **66 pièces du manifeste du relais revérifiées intactes** avant intégration.
- Quatre tests mémoire ajoutés d’abord : **quatre échecs attendus**, puis quatre réussites après application du seul patch.
- **521 tests Python réussis**, suite complète `python3 -m unittest discover -s tests`, sans exclusion ; quatre tests Node de copie du Pack réussis.
- Deux vrais builds `construction.construire()` en copie scratch à horloge commune, réseau/sous-processus interdits après extraction : **5 479 fichiers média identiques**, **660 fichiers données et 110 contenus préservés**.
- Préfixe/suffixe de l’usage 6 inchangés ; ZIP cinq membres exacts aux fichiers individuels, quatre membres non ciblés conservés jusque dans leurs flux compressés/métadonnées. SHA256 ZIP : `08bfe09db9c0ab3ff41e1f721653f85cb4e246470a5e3c3b1b32664b43def63c`.
- Préflight SFTP : trois cibles exactes à la base, **14 témoins sauvegardés**, clé hôte épinglée avant secret.

Preuves privées : `crabe-chantiers/site/2026-12-01-memoire/` ; préparation réemployée : `hub-hermes/2026-12-01-vague-083255-memoire-relais/`. Ni données ni sorties de recette importées. La copie jetable du build a été retirée après conservation des inventaires ; aucune ancienne preuve purgée.

## Publication et limites

Au commit initial : recettes locales achevées ; publication des trois ressources par SFTP ciblé, relectures SFTP/HTTPS, contrats cloud et sauvegarde encore à vérifier. `maj.yml` contrôle les contrats et déploie le média, **pas le hub**. Vérifier le ZIP canonique et celui réellement lié avec `?v=2`, tous ses membres publics, la page des exercices et les témoins.

**Aucune session Hermes, persistance/retrait réel ni installation multi-OS éprouvés** : ce sont des contrats documentaires. Aucun gain d’audience ou garantie de confidentialité déduit. Pull partagé refusé pour conflits ; pull réussi seulement dans le worktree isolé du même dépôt. Aucun reset, reprise du rebase, changement de cron, de runtime ou de fournisseur mémoire.

Continuité : le complément documentaire de fermeture FTP du 29/30 est publié avec ce lot après relecture de ses preuves et du statut cloud. Il ne constitue pas une seconde intégration moteur.
