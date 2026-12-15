# Sources de l'édition du 15 décembre 2026

Texte produit par IA ; voix synthétique. Le jour éditorial ne prouve pas l'heure de première publication.

## Périmètre et fraîcheur

Les huit dernières brèves ont été triées par `date_redac` décroissante à la révision `c80a09971d689f40adc41374e5bf22337159845a`. La plus récente est rédigée le **14 décembre à 07:59:30 UTC** ; aucune brève du 15 n'est présente dans cet instantané. Le script annonce donc explicitement une revue des 13 et 14 décembre, sans transformer ces sujets en annonces du jour. Les brèves historiques ne sont pas modifiées.

Le clone partagé étant en conflit, son `git pull --ff-only` a été refusé. La préparation utilise un worktree isolé de `origin/main`, où un second pull explicite a réussi sans changement de base. Aucune fusion des données ou réécriture des sceaux.

## Quatre sujets retenus

1. **Hermes Agent canary** — brève `1ebd4f5830d5392a` ; [note officielle du 14 décembre](https://github.com/NousResearch/hermes-agent/releases/tag/canary.20261214T070524Z-v1.0.3), relue via l'API GitHub le 15 décembre à partir de 17:33:39 UTC. `prerelease=true`, publication API le 14 à 07:49:15 UTC. Le texte officiel mentionne Arxiv, le refus d'un nouvel espace de travail Git lorsque le disque est presque plein (avec possibilité de passer outre), et les smokes DMG/ZIP arm64 et MSIX arm64/x64 réussis. L'audio ne présente pas ces déclarations du producteur comme nos tests indépendants et ne généralise pas les smokes à Linux.
2. **OpenClaw 2026.12.11** — brève `2cc5af48d4041abe` ; [release officielle](https://github.com/openclaw/openclaw/releases/tag/v2026.12.11), API `prerelease=false`, `published_at=2026-12-14T10:47:42Z` (distinct de `created_at` et de la date du flux). [Changelog au tag exact](https://raw.githubusercontent.com/openclaw/openclaw/v2026.12.11/CHANGELOG/2026.12.11.md) relu le 15. Le paragraphe « Highlights » décrit les permissions d'outils/médias de groupe liées au demandeur du tour courant et les notes vocales WhatsApp/Discord. L'extrait de la brève ne détaillait pas les changements ; cette relecture primaire le complète, sans modifier la brève et sans garantie de sécurité générale.
3. **Gemini CLI nightly** — brève `7cdeb4993328f2dc` ; [release du 13 décembre](https://github.com/google-gemini/gemini-cli/releases/tag/v0.75.0-nightly.20261213.g2ecf9dce4), `prerelease=true`, `published_at=2026-12-13T01:28:47Z`. Le corps de présentation se limite au [lien de comparaison avec la nightly du 12](https://github.com/google-gemini/gemini-cli/compare/v0.75.0-nightly.20261212.g2ecf9dce4...v0.75.0-nightly.20261213.g2ecf9dce4). La comparaison a aussi été conservée : des commits de version existent ; le script ne prétend donc ni zéro commit ni identité des paquets, seulement qu'une date de compilation ne prouve pas une nouvelle capacité.
4. **Data Act et contrats d'IA** — brève `78f7ebf157663f0e` ; [analyse d'ActuIA du 14 décembre, Stéphane Nachez](https://www.actuia.com/actualite/le-data-act-peut-sappliquer-aux-abonnements-dia-generative-des-entreprises/), corps HTTPS intégral relu le 15. Attribution au média, conditionnel maintenu pour l'applicabilité aux abonnements d'IA. Distinction frais de changement/pénalités de résiliation anticipée ; pas de conseil juridique individualisé. Liens primaires identifiés dans l'article : [règlement 2023/2854](https://eur-lex.europa.eu/eli/reg/2023/2854/oj) et [conditions additionnelles Mistral](https://legal.mistral.ai/terms/additional-terms), non revendiqués comme relus dans cette édition.

## Éléments non retenus

- Canon électromagnétique japonais (`4abc8ded758287ab`) : écarté de cette sélection centrée IA.
- Polestar/Muse (`a723a15f4b0071b7`) : non répété ; l'édition du 14 a déjà corrigé la confusion entre assistance à l'achat et logiciel embarqué.
- Correctif ponctuel OpenClaw (`75099909d702dbc3`) : non traité comme un cinquième sujet indépendant de la version complète.
- Langflow nightly (`6cca071ba7276de4`) : lecture API du tag exact en HTTP 404 lors de cette mission ; exclu plutôt qu'inventer son contenu ou conclure à la disparition définitive de la version.

## Limites de vérification

Le service d'extraction a répondu 403 sur son propre endpoint Firecrawl : cela ne démontre aucun blocage des éditeurs. Les sources retenues ont ensuite été lues directement en HTTPS strict et leurs corps/en-têtes/empreintes conservés dans le dossier privé du lot, avec la sélection et son SHA. Aucun nouveau dépôt ou code tiers adopté pour cette routine de contenu.

L'outro distingue l'objectif de chiffre d'affaires de l'engagement de reversement de **100 % des bénéfices** ; elle n'annonce aucun versement déjà effectué. Le script lié par l'index est le texte exact envoyé à la synthèse vocale.
