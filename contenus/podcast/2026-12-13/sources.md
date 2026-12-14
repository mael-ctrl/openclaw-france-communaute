# Sources de La Brève du Crabe — 2026-12-13

Texte produit par IA ; voix synthétique. Jour éditorial réel : 2026-12-13 (Europe/Paris), pas une édition rétrodatée au créneau prévu. Les huit brèves les plus récemment rédigées sont conservées dans `breves-snapshot.json`, lues au commit `f3eb7f74e4d435195a8ac75b71eab84c9ca915a8` ; tri par instant `date_redac`, sans changer leurs données. Trois sujets retenus, quatre notes officielles.

## Sources primaires consultées le 13 décembre 2026

- **Hermes Agent v1.0.3**, publication le **12 décembre 2026 à 20:35:40 UTC**, stable (`prerelease=false`) : https://github.com/NousResearch/hermes-agent/releases/tag/v1.0.3 . Les ~372 PR sont un décompte de l'éditeur, pas une mesure de qualité. Le problème de mise à jour Windows concerne les versions 1.0.0–1.0.2 ; la prise en charge automatique de l'arrêt de la passerelle commence avec 1.0.3. La note signale un test Desktop E2E Linux échoué et accepté lors de la publication : réserve ajoutée au script, brève historique conservée.
- **LiteLLM v1.113.4**, publication le **13 décembre à 04:22:53 UTC**, stable : https://github.com/BerriAI/litellm/releases/tag/v1.113.4 . Livraison du spend ledger par un seul pod à la fois, mode FIPS lié au build, jetons de session/état MCP scellés dans le module. Aucune certification ni audit indépendant revendiqués.
- **LiteLLM v1.108.31 LTS**, publication le **13 décembre à 02:52:44 UTC**, stable : https://github.com/BerriAI/litellm/releases/tag/v1.108.31 . Correction des marqueurs `prompt_cache_breakpoint` lorsque `drop_params` est activé pour les modèles OpenAI hébergés sur Bedrock. Branche distincte de 1.113.4. Horodatage GitHub distinct de celui du flux source.
- **Gemini CLI v0.75.0-nightly.20261213.g2ecf9dce4**, publication le **13 décembre à 01:28:47 UTC**, **préversion** : https://github.com/google-gemini/gemini-cli/releases/tag/v0.75.0-nightly.20261213.g2ecf9dce4 . La note consultée contient uniquement un lien de comparaison ; aucune nouveauté fonctionnelle déduite ni installation testée.

## Sélection et limites

Les trois brèves LiteLLM du relevé ne sont pas trois annonces indépendantes dans l'audio : 1.112.6, dont le thème du registre de dépenses recoupe 1.113.4, n'est pas reprise séparément. Langflow v1.15.0.dev4 et llama.cpp b13235 ne sont pas retenus : leurs endpoints de release ont répondu 404 au contrôle ; le service d'extraction a lui-même refusé la relecture (403), ce qui ne prouve pas une panne des pages GitHub. Le sujet Google/Mercor, au conditionnel, n'est pas retenu. Aucun ancien sujet n'est redaté.

L'objectif d'un million d'euros concerne le **chiffre d'affaires** ; l'engagement de reversement concerne **100 % des bénéfices**, pas 100 % du chiffre d'affaires. Aucun don déjà effectué ni objectif atteint n'est annoncé. Sources publiées par les éditeurs : pas des tests indépendants.
