# Rétablir la publication après saturation du scan — 2 décembre 2026

## Une correction bornée

Le journal du 2 décembre passe d'un scan complet de **99 743 369 octets HTML** à 02:03 UTC à des refus de publication à partir de 04:47 UTC. Le run [46879158458](https://github.com/mael-ctrl/openclaw-france-communaute/actions/runs/46879158458) confirme le refus avant FTP. À la consultation de cette mission, `version.txt` en HTTPS indique encore le build de 02:03:23 UTC.

La reproduction utilise la base exacte `64222723980d1ffc3f83f9c468543aebdf8eb7a1` (« MAJ automatique — 2026-12-02 12:19 UTC »). Aucun ancien journal ni sceau n'est corrigé. Le clone partagé en conflit est laissé intact ; le changement est préparé dans un worktree propre de `origin/main`.

**Le seul réglage de production modifié est le budget total HTML du scan dans `engine/run.py` : 100 000 000 → 120 000 000 octets.** Ce plafond fixe reste inférieur au plafond CLI existant de 128 000 000 octets. Il ne concerne ni le budget DeepSeek (30 €/mois), ni la taille d'un transfert, ni le stockage. Aucun relèvement automatique ou abandon du contrôle n'est ajouté.

Les quatre autres bornes restent : **10 000 entrées fichiers/dossiers, 2 000 000 octets par page, 200 000 références, profondeur 32**. Les refus sur rapport incomplet, lien/fragment absent, symlink, schéma ou compteurs incohérents restent actifs avant FTP et annonces.

## Mesure avant activation

Build local réel, sans réseau ni rédaction, données et sceaux préservés :

| Mesure | Valeur |
|---|---:|
| HTML analysables | 2 791 |
| Total HTML | 101 299 372 octets |
| Entrées fichiers/dossiers | 8 421 |
| Plus grosse page (`articles/index.html`) | 896 588 octets |
| Profondeur maximale des fichiers | 4 composants |
| Références | 136 887 |
| Références contrôlées | 103 946 |
| Exemptions (non validées) | 32 941 |

Sur **le même build immobile**, le plafond de 100 Mo provoque `budget_exceeded` sur `bytes`, puis 52 326 diagnostics `missing_target` dus à l'inventaire interrompu. Ils ne démontrent pas autant de liens cassés. Le scan avec le plafond de 120 Mo est complet et sans erreur, en 5,179 s sur cette machine. Les fichiers construits sont identiques avant/après les deux scans.

Réserves mesurées : **18 700 628 octets HTML, 1 579 entrées, 63 113 références**. Ce sont des marges sur cet instantané, pas une durée de service garantie. La borne d'entrées reste à surveiller ; ne pas la relever automatiquement lorsque le catalogue grandit.

## Contrats et essai

- Régression réelle rouge puis verte : un corpus synthétique de 101 299 372 octets, réparti sous le plafond par page, doit être entièrement contrôlé avant FTP simulé.
- Borne exacte de 120 000 000 octets acceptée ; 120 000 001 refusés, sans transfert/annonce ni relèvement. Les tests utilisent de vrais fichiers et le vrai vérificateur, réseau et secrets interdits.
- **529 tests Python réussis**, suite complète en 289,141 s. Le premier lanceur borné à 240 s a expiré sans bilan ; log conservé, non compté comme réussite. Aucun timeout du code de production modifié.
- `python3 engine/run.py --essai --sans-redaction` dans une copie séparée : code 0, aucune rédaction payante, aucun transfert ni annonce. Les trois erreurs de flux tiers (Reddit et Usine Digitale) restent des erreurs de collecte, pas une collecte intégralement réussie.
- Les **76 fichiers de sceaux** de la copie d'essai restent identiques et le préfixe du journal est préservé (564 octets ajoutés seulement à la copie). Aucun `data/` de recette n'est repris dans le commit.

Chasse GitHub : [Lychee](https://github.com/lycheeverse/lychee/tree/f10ac2774dac100dfdbf014647487520a8ffe08d), API licence Apache-2.0, `LICENSE-APACHE` relu au SHA, dernier push observé le 30 novembre à 12:46:07 UTC. **Réemploi du vérificateur local déjà intégré**, pas d'installation ni copie de code tiers, pas de nouveau moteur.

Preuves privées : `crabe-chantiers/croissance/2026-12-02/` : `qualification.json`, les deux rapports complets `scan-*.json`, inventaire de build, rouge/vert, logs des deux tentatives de suite, `validation.json` et essai. La réception HTTPS et l'issue cloud sont consignées séparément après publication : une réussite de test ou un dispatch seul ne prouve pas la reprise en production.

## Livraison concurrente et consolidation

Pendant cette recette, le commit **`24cb9861a7cf200aab20ba9525ce1850d294ee02`** a livré indépendamment le même plafond de 120 Mo et deux tests de volume. Son moteur est conservé **strictement à l'identique**, commentaire inclus : aucun second relèvement. Le conflit de fixture est résolu en conservant ses scénarios et en donnant un nom distinct au cas supplémentaire de 120 000 001 octets. Les trois contrats supplémentaires de cette mission et cette note complètent donc le correctif voisin ; ils ne constituent pas une seconde fonctionnalité. Le résultat de 529 tests ci-dessus précède la combinaison ; **la suite combinée réussit ses 531 tests en 248,772 s**, avec les données sources inchangées. Décisions de conflit : commentaire du moteur remplacé par le correctif voisin déjà poussé (notre variante est devenue inutile) ; scénarios de tests disjoints conservés tous deux, collision du nom `liens-volume-depasse` évitée pour préserver son sens dans les tests voisins.

## Vérification indépendante du chantier site et issue cloud

**Contrôle du 2 décembre, après le run initial.** Le chantier site avait préparé le même réglage ; son push a été refusé après la livraison voisine. Candidat `b5f3a27` conservé privé, rebase annulé dans son seul worktree, aucun doublon poussé et aucun nouveau dispatch. Le moteur `24cb986` est conservé sans modification ; les contrats supplémentaires de `4d18887` restent distincts.

Recette indépendante sur **`f36c803e30585c4476adca1499ace430d6d3c66b`**, descendant du correctif avec données concurrentes sauvegardées : **528 tests Python réussis**, puis **deux builds de 5 635 fichiers strictement identiques**. Les **786 sources data/contenus** sont inchangées et comparées aux blobs Git exacts. Deux scans complets : **2 798 HTML / 8 442 entrées / 101 547 934 octets / 137 225 références**, dont **104 203 contrôlées et 33 022 exemptées**, zéro erreur ; réserve HTML **18 452 066 octets**. L'ancien plafond refuse encore ce même arbre. Ces 528 tests rejoués ne sont ni les 529 du candidat privé ni les 531 de la consolidation ci-dessus.

**Run [`46891648810`](https://github.com/mael-ctrl/openclaw-france-communaute/actions/runs/46891648810) : 528 tests cloud réussis, garde franchie puis 1 952 transferts réels journalisés ; annulation à 14:15:13 UTC, sauvegarde ignorée.** L'annotation GitHub confirme la limite officielle de **45 minutes**. Décompte borné au groupe du vrai pipeline, hors fixtures. Le blocage pré-FTP est levé sur ce code, mais **déploiement complet et persistance de l'état ne sont pas acquis** ; aucun événement de scan de ce run annoncé comme sauvegardé.

**HTTPS après l'annulation : 15 réponses conservées (10 × 200, 1 × 403 pour `/veille/`, 4 × 404 sur les six contenus récents sondés).** Marqueur identique aux deux bornes, toujours **02/12 02:03:23 UTC**, sitemap **580 articles contre 588** dans la base figée, huit chemins absents et aucun supplémentaire. Deux articles sondés sont présents ; un est identique octet pour octet au rendu de recette, l'autre porte le titre attendu mais diffère. **Publication partielle, pas rétablissement du catalogue** ; les autres corps ne sont pas déclarés conformes ni imputés à un SHA non sauvegardé.

Le successeur déjà demandé **`46892963801`**, sur `4d18887`, est en cours au contrôle de 14:17 UTC ; ascendance et identité du moteur vérifiées. Le suivre sans nouveau dispatch, puis exiger transfert, sauvegarde et nouvelle recette HTTPS. Les durées FTP, coordination et reprise Git restent le chantier opérationnel distinct : aucun délai ou cache expérimental activé pour obtenir un succès artificiel.

Preuves indépendantes : `crabe-chantiers/site/2026-12-02/preuves-distantes/` — suite, manifestes, scans, correspondance de 786 blobs, logs/annotations GitHub, captures HTTPS et comparaisons. Les premiers échecs et le candidat non publié sont conservés dans le même chantier, séparément des résultats distants.

## Limites de portée

Cette correction vise à rétablir les publications et leur signalement d'indexation, pas à garantir une hausse de trafic. Elle ne résout ni la concurrence local/cloud, ni les conflits du clone partagé, ni les délais FTP, ni la validité éditoriale des contenus. Aucun contournement du garde, changement de cadence, de workflow, de secret ou de budget monétaire.
