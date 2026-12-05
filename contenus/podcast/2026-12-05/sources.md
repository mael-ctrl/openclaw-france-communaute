# La Brève du Crabe — 5 décembre 2026

Texte produit par IA ; voix synthétique. Le jour éditorial ne documente pas l'heure de première publication.

## Corpus

Huit dernières brèves triées par `date_redac` décroissante, conservées dans `selection.json`, depuis le blob `data/breves.json` du commit **705bf595d89a5fb48c7c7f8fb9ccef5869ded528** ; lecture comparée au blob Git exact. Le pull du clone partagé a refusé les conflits préexistants. Un worktree isolé sur `origin/main` a réussi son pull `--ff-only`, sans résoudre les conflits ni réécrire les données ou sceaux du clone partagé.

## Quatre sujets retenus

Sources officielles reconsultées le 5 décembre 2026, corps conservés dans le chantier privé. Aucun logiciel évoqué n'a été installé ou testé pour cet épisode.

1. **Odyssey et les modèles du monde** — brève `679ac99442212e6d`, [entretien Decoder de The Verge](https://www.theverge.com/podcast/1049436/odyssey-ceo-oliver-cameron-ai-world-models-robotics-self-driving-cars-automation), daté du 5 décembre à 15:00 UTC. Entretien et introduction lus directement en HTTPS 200. Apprentissage par vidéo et anticipation des conséquences d'une action attribués à la vision d'Oliver Cameron ; aucune disponibilité de robots domestiques universels ni performance indépendante revendiquée. Les digressions de l'entretien, notamment les affirmations mathématiques, ne sont pas reprises.
2. **SGLang 1.0** — brève `e931ea669a2ec677`, [release officielle v1.0.0](https://github.com/sgl-project/sglang/releases/tag/v1.0.0), API GitHub : `prerelease=false`, `published_at=2026-12-04T22:25:32Z`. Publication du 4 décembre distinguée de la rédaction du 5 ; l'heure `date_source` de la brève reste différente de l'heure de l'objet GitHub. Refus des réglages non supportés limité aux cas corrigés, options dépréciées retirées, clé administrative dédiée, adaptation possible des commandes de démarrage. Serveur frontal Rust explicitement expérimental. Les gains chiffrés annoncés par les auteurs ne sont pas repris ni présentés comme une mesure indépendante.
3. **Correctif de compilation llama.cpp** — brève `9f99e04ea194cc43`, [release officielle b13016](https://github.com/ggml-org/llama.cpp/releases/tag/b13016), API : `prerelease=true`, `published_at=2026-12-05T16:19:37Z`. Déplacement des variables locales du produit scalaire `f8_e4m3` dans le garde d'architecture, pour corriger `-Werror=unused-variable` sur x86 sans AVX, régression introduite par #33714. Pas de nouveau modèle ni de gain général de performance déduit. Heure RSS non assimilée à la publication GitHub.
4. **Codex alpha** — brève `2b487144faeb286c`, [release officielle rust-v0.176.0-alpha.19](https://github.com/openai/codex/releases/tag/rust-v0.176.0-alpha.19), API : `prerelease=true`, `published_at=2026-12-05T17:07:45Z`, corps `Release 0.176.0-alpha.19`. Aucun changement fonctionnel documenté dans cette fiche relue ; aucune fonctionnalité inventée. L'horodatage de la brève/RSS précède celui de l'objet de release consulté : ces deux horodatages sont conservés sans en déduire une première publication certaine.

## Écartés et limites

Les trois autres brèves llama.cpp (Vega20, vecteurs de contrôle, découpage CPU) ne sont pas développées séparément. Le récapitulatif Numerama n'est pas repris ; l'affirmation de sa brève selon laquelle une IA aurait cassé les systèmes cryptographiques standards n'est pas validée ici.

Les quatre extractions Firecrawl ont reçu un 403 du **service d'extraction**. Lecture directe de The Verge et API officielle GitHub réussies ensuite ; ce refus ne démontre pas une panne des sites sources.

L'outro distingue l'objectif de **1 M€ de chiffre d'affaires en douze mois** de l'engagement de reverser **100 % des bénéfices** à des associations françaises loi 1901. Aucun objectif déjà atteint ou don déjà versé annoncé.

## Audio

**343 mots**, DeniseNeural français, débit `+8%`, Edge TTS 7.3.1 terminé avec code 0, sans repli. Durée `afinfo` : **130,824 secondes** ; **784 944 octets** ; décodage intégral FFmpeg réussi. SHA-256 : `26154b7a7debfdc6982582ef69028588e82957642d1735d753489abf826ee987`. Index augmenté sans modifier les épisodes précédents, script explicitement lié ; aucun `pubDate` fabriqué.

Réemploi du moteur podcast et de l'environnement Edge existants, sans nouveau code tiers ni dépendance. Métadonnées de `rany2/edge-tts` relues le 5 décembre : dernier push API `2026-12-05T12:05:44Z`, licence API `NOASSERTION` (classification non résolue, pas une absence de licence démontrée). Aucun code du dépôt amont copié ou mis à jour.
