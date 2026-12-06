# La Brève du Crabe — 6 décembre 2026

Texte produit par IA ; voix synthétique. Le jour éditorial ne prouve pas l'heure de première publication.

## Corpus

Les huit dernières brèves par `date_redac` décroissante sont conservées dans `selection.json`, depuis le blob `data/breves.json` du commit **3495629c596a1a4b10c43623f42fa84f8cf7a57d**. Sélection comparée au blob Git avec tri des instants ISO. Pull `--ff-only` du clone partagé refusé sur ses conflits préexistants ; fetch réussi puis worktree indépendant sur `origin/main`, dont le pull a réussi. Aucun conflit ni ancien sceau corrigé.

## Quatre sujets retenus

Sources consultées le 6 décembre 2026 ; corps conservés dans le chantier privé. Aucun logiciel évoqué n'a été installé ou testé pour cet épisode.

1. **Entreprises confiées à des IA** — brève `1dacc3ca6c5fbf48`, [Frandroid, 6 décembre](https://www.frandroid.com/culture-tech/intelligence-artificielle/3354559_claude-gpt-et-gemini-avaient-15-000-dollars-et-77-heures-pour-devenir-millionnaires), confrontée à la [publication primaire MMM-Bench d'Andon Labs](https://andonlabs.com/evals/mmm-bench). Expérience commencée le 30 novembre ; trois modèles, cinq entreprises chacun, 1 000 dollars par entreprise et 77 heures. Aucune entreprise bénéficiaire à cette échéance, onze ventes pour Claude, classement par profit remporté par GPT qui perd le moins. Ce résultat limité ne démontre pas une incapacité universelle des agents à produire des revenus. **Écart conservé :** Frandroid attribue 698 dollars à l'ensemble des douze ventes ; la source primaire attribue 697,91 dollars aux onze ventes de Claude et 128 dollars à Gemini, soit 825,91 dollars au total. Ces montants ne sont pas repris dans l'audio. La source primaire mentionne aussi une surveillance humaine et deux interventions d'acceptation de conditions : le script ne prétend donc pas à une absence absolue d'intervention humaine.
2. **Mélange d'experts** — brève `d7a079c4b86a683b`, [explication de Numerama, 6 décembre](https://www.numerama.com/tech/2392041-elle-fait-tourner-des-ia-geantes-sans-faire-exploser-la-facture-cest-quoi-une-mixture-of-experts.html), recoupée avec [Mixture of Experts Explained, Hugging Face, publié le 11 décembre 2023](https://huggingface.co/blog/moe). Routage vers certains sous-réseaux et distinction calcul/mémoire. Un article pédagogique publié aujourd'hui n'est pas le lancement de l'architecture. Aucun chiffre sur Amazon Ergo ni généralisation de performance repris.
3. **llama.cpp / Metal** — brève `9ba0f46421fb3ee3`, [préversion officielle b13030](https://github.com/ggml-org/llama.cpp/releases/tag/b13030), API GitHub : `prerelease=true`, `published_at=2026-12-06T13:51:59Z`. Prise en charge F8_E4M3 ; la note annonce l'exécution entièrement sur Metal de Qwen3.8-27B-NVFP4 et des gains mesurés par ses auteurs. Le script attribue ces essais, sans reprendre les débits ni les généraliser à tous les Mac. L'heure du flux dans la brève reste distincte de `published_at`.
4. **llama.cpp / Hexagon** — brève `fefa1c758a8bfda7`, [préversion officielle b13032](https://github.com/ggml-org/llama.cpp/releases/tag/b13032), API : `prerelease=true`, `published_at=2026-12-06T15:24:54Z`. [PR 33861](https://github.com/ggml-org/llama.cpp/pull/33861), fusionnée à `2026-12-06T14:53:36Z` : fusion d'opérations MUL_MAT successives partageant l'entrée d'activation avec des formats de quantification de poids différents. Le script ne prétend pas qu'il s'agit d'un nouveau modèle. L'horodatage de la brève/RSS n'est pas assimilé à celui de publication de l'objet GitHub.

Les quatre autres brèves (caméra Insta360, correctifs Metal/Vulkan, Codex alpha) ne sont pas développées. Les erreurs 403 initiales concernent le service d'extraction Firecrawl ; les deux articles ont ensuite été lus directement en HTTPS 200, sans désactiver TLS.

L'outro distingue l'objectif de **1 M€ de chiffre d'affaires en douze mois** de l'engagement de reverser **100 % des bénéfices** à des associations françaises loi 1901. Aucun objectif déjà atteint ni don déjà réalisé n'est annoncé.

## Audio et réemploi

**354 mots**, `fr-FR-DeniseNeural`, débit `+8%`, Edge TTS **7.3.1**, code 0 sans repli. Durée mesurée par `afinfo` : **130,560 secondes**, **783 360 octets**, mono 24 kHz / 48 kbit/s. Décodage intégral et identité build/HTTPS consignés séparément dans la recette, sans déduire une publication du seul code de génération.

Moteur podcast et environnement Edge existants réutilisés ; aucune nouvelle bibliothèque ou copie de code. [rany2/edge-tts](https://github.com/rany2/edge-tts), métadonnées relues : dernier push `2026-12-05T12:05:44Z`, API `NOASSERTION`. Le fichier LICENSE consulté précise **LGPLv3**, sauf `src/edge_tts/srt.py` sous **MIT** ; le CLI installé est simplement utilisé, non incorporé au média.
