# La Brève du Crabe — 8 décembre 2026

Texte produit par IA ; voix synthétique. Le jour éditorial ne documente pas l'heure de première publication.

## Corpus

Les huit dernières brèves sont conservées dans `selection.json`, triées par instant `date_redac` décroissant depuis le blob `data/breves.json` du commit **ca00c8c3c89e52ba6fc2bfd92f083b12f6453065**. Empreinte SHA-256 du blob : `4e39672aeb735e3fdac8863927107094a1f2888c3940c798cc82b5598c8fad2a`.

Pull `--ff-only` du clone partagé refusé sur ses conflits préexistants, code 128 ; fetch réussi puis worktree indépendant sur `origin/main`, dont le pull a réussi. Aucun conflit ni ancien sceau corrigé. La sélection est datée du 8 décembre à 07:09:51 UTC, jour réel de cette exécution ; pas d'édition du 7 antidatée.

## Quatre sujets retenus

Sources consultées le 8 décembre 2026 ; corps conservés dans le chantier privé. Aucun logiciel évoqué n'a été installé ou testé pour cet épisode.

1. **OpenClaw : continuité après redémarrage** — brève `8e90da4b035d6789`, [note officielle v2026.12.6-beta.2](https://github.com/openclaw/openclaw/releases/tag/v2026.12.6-beta.2). API GitHub : `prerelease=true`, `published_at=2026-12-08T05:37:21Z`. Suivis acquittés et résultats des agents enfants préservés, périmètre d'accès du demandeur initial conservé ; certificat TLS valide gardé si son remplaçant est incomplet, pas encore valide ou issu d'une autorité inattendue. Le script attribue ces annonces aux notes, sans garantie de disponibilité.
2. **llama.cpp : compatibilité de couches de sortie** — brève `fe7a8208f6c56def`, [préversion officielle b13065](https://github.com/ggml-org/llama.cpp/releases/tag/b13065). API : `prerelease=true`, `published_at=2026-12-08T05:40:16Z`. Note : « model, convert : support untied lm_head for command-r and cohere2 (#33896) ». La date de publication API est distinguée de celle du flux dans la brève. Aucune mesure de vitesse ou de qualité des réponses déduite.
3. **Multiply Labs : robotique et thérapie cellulaire** — brève `8d96a8a5c2915038`, [entretien Latent Space avec Fred Parietti, 7 décembre](https://latent.space/p/multiply/). Le lot destiné à un patient et l'automatisation de sa fabrication sont bien décrits. L'objectif de réduction du coût ne prouve pas une baisse du prix pour les patients ; le script ne reprend ni cible monétaire ni promesse clinique. Les encarts publicitaires présents sur la page ne sont pas utilisés comme sources de l'entretien.
4. **LLM : démonstration de fonctions déjà publiées** — brève `167af3b709aed319`, [Simon Willison, 7 décembre](https://simonwillison.net/2026/Dec/7/llm/). L'auteur date explicitement les deux fonctions de LLM 0.32 en août : affichage/journalisation des tokens de raisonnement et commande `llm openai endpoint`. La démonstration de décembre n'est pas présentée comme leur lancement ; `uvx` permet l'exécution sans installation préalable de LLM.

Les quatre autres brèves sont conservées mais non développées. La release OpenClaw `v2026.12.6-beta.3` a renvoyé **404** à l'API pendant cette revue : la source n'est pas traitée comme vérifiée et cette version n'est pas annoncée dans l'audio. Le correctif TUI, la sélection NeurIPS et la build Hermes canary ne sont pas utilisés.

Les erreurs 403 du premier essai concernaient le service d'extraction Firecrawl. Les pages Latent Space et Simon Willison ont ensuite été lues directement en HTTPS avec certificat vérifié.

L'outro distingue l'objectif de **1 M€ de chiffre d'affaires en douze mois** de l'engagement de reverser **100 % des bénéfices** à des associations françaises loi 1901. Aucun objectif déjà atteint ni versement déjà effectué n'est annoncé.

## Audio et réemploi

**370 mots**, `fr-FR-DeniseNeural`, débit `+8%`, Edge TTS **7.3.1**, code 0 sans repli. Durée mesurée par `afinfo` : **136,968 secondes**, **821 808 octets**, mono 24 kHz / 48 kbit/s. Décodage intégral FFmpeg réussi. SHA-256 : `ba160d689b95f61da29df86faecd5574f65ef2c727301acf1df448900f0232e1`. Ces contrôles ne prouvent pas à eux seuls la mise en ligne.

Moteur podcast et environnement Edge existants réutilisés, aucune bibliothèque ajoutée ni code amont incorporé. [rany2/edge-tts](https://github.com/rany2/edge-tts), HEAD consulté `20b70cec97efe37aa250457c5e0b39acf31b5f4c`, dernier push API `2026-12-05T12:05:44Z`. L'API indique `NOASSERTION` ; [LICENSE épinglée](https://github.com/rany2/edge-tts/blob/20b70cec97efe37aa250457c5e0b39acf31b5f4c/LICENSE) précise **LGPLv3**, sauf `src/edge_tts/srt.py` sous **MIT**. Le CLI déjà installé est utilisé comme outil externe.
