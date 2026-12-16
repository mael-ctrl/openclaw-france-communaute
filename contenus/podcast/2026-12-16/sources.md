# Sources de l'édition du 16 décembre 2026

Revue de trois sujets parmi les huit brèves les plus récemment rédigées, triées par `date_redac`. Les dernières brèves de cette sélection sont datées du **14 décembre**, pas du 16 : l'introduction le dit explicitement. Les huit entrées et le SHA exact du blob lu sont conservés dans `breves-snapshot.json`. Aucune brève historique n'est réécrite.

## Data Act — analyse rapportée, pas avis juridique

- Brève `78f7ebf157663f0e`, source ActuIA du 14 décembre : https://www.actuia.com/actualite/le-data-act-peut-sappliquer-aux-abonnements-dia-generative-des-entreprises/
- Article intégral relu en HTTPS strict le 16 décembre ; copie privée conservée. L'API d'extraction a répondu 403, mais la lecture directe de l'article a répondu 200 et livré le texte. Ce n'était pas la preuve d'un blocage du site.
- Distinguer application possible aux contrats d'IA, frais de changement à partir du 12 janvier 2027, pénalités de résiliation anticipée et périmètre des clauses Mistral. Le script attribue l'analyse à ActuIA, ne promet ni application universelle ni sortie gratuite. Pas de nouvelle validation juridique indépendante.

## Hermes Agent — préversion et tests annoncés par l'éditeur

- Brève `1ebd4f5830d5392a` ; note officielle : https://github.com/NousResearch/hermes-agent/releases/tag/canary.20261214T070524Z-v1.0.3
- API officielle relue le 16 décembre : `prerelease=true`, `published_at=2026-12-14T07:49:15Z`.
- Note consultée : affichage compact des métadonnées Arxiv et signalement des identifiants absents ; tests d'installation/conversation marqués Passed pour macOS arm64 et Windows arm64/x64. Le script attribue les tests au projet, sans prétendre les avoir exécutés. Linux n'est pas annoncé comme téléchargement vérifié dans cet épisode.

## OpenClaw — actualisation de la note initialement sommaire

- Brève `2cc5af48d4041abe` ; release : https://github.com/openclaw/openclaw/releases/tag/v2026.12.11
- API officielle relue le 16 décembre : `prerelease=false`, `published_at=2026-12-14T10:47:42Z` ; cette valeur est distincte de `date_source=2026-12-14T07:57:41+00:00` dans la brève. Aucune date source réécrite.
- Changelog réellement relu : https://raw.githubusercontent.com/openclaw/openclaw/v2026.12.11/CHANGELOG/2026.12.11.md
- Passages Highlights : récupération des échanges après redémarrage de passerelle, réponses interrompues, respect du tag Git demandé lors d'une mise à jour. Correctifs annoncés par les mainteneurs, pas recette de stabilité réalisée par le média.
- La note désormais disponible est plus complète que l'extrait matinal de la brève ; le script précise cette actualisation plutôt que répéter que les changements sont inconnus.

## Autres entrées de la sélection

Canon électromagnétique, Polestar/Muse, correctif Linux OpenClaw, Langflow nightly et Gemini CLI nightly non retenus. Le lien de release du correctif Linux retourne 404 à la lecture API du 16 ; aucun contenu inventé pour le remplacer. Polestar n'est pas présenté comme agent embarqué à partir de son seul titre.

## Fabrication et limites

Texte produit par IA, voix synthétique déclarée. Mission : objectif d'un million d'euros de chiffre d'affaires en douze mois, engagement sur **100 % des bénéfices** reversés aux associations françaises loi 1901 ; aucun versement déjà effectué annoncé.

Réemploi du moteur podcast existant, sans nouveau code de production. `rany2/edge-tts` réexaminé : dernier push API observé `2026-12-08T14:40:33Z`, licence du dépôt LGPLv3 sauf `src/edge_tts/srt.py` sous MIT (classification API NOASSERTION). CLI 7.3.1 déjà installé utilisé, aucun code amont copié. Tentative Denise `+8%` bornée à 150 secondes : expiration du lanceur (code 124), pas d'erreur HTTP 403 établie ; fichier partiel conservé hors des assets. Repli autorisé Amélie, 190 mots/min, conversion MP3 96 kbit/s. Durée mesurée : **120,320 secondes**, décodage intégral FFmpeg réussi. Script : **365 mots**.
