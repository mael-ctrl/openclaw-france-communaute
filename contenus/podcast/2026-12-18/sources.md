# La Brève du Crabe — édition du 18 décembre 2026

Texte produit par IA et voix synthétique. Trois sujets, issus des huit brèves les plus récemment rédigées, triées par `date_redac` décroissante au commit **`392963997206333d805f56e6b35eb9f67b146794`**. La sélection conservée a été comparée au blob Git exact, pas au fichier conflictuel du clone partagé.

## Sources reprises et requalifiées

### Hermes Agent — candidat, pas annonce de version stable

- Brève `1ab0774737c9192f`, rédaction `2026-12-18T06:20:09+00:00` : [tag rc.1-v1.0.7](https://github.com/NousResearch/hermes-agent/releases/tag/rc.1-v1.0.7).
- Relecture le 18 décembre : la page HTML répond 200 et affiche un tag, ses métadonnées et deux archives source ; l'API **releases/tags** répond 404. Ce dernier statut ne prouve donc pas l'absence du tag ni une panne générale.
- La référence Git pointe vers le tag annoté `08d739a247b899f80c5564e0f4403ae4e9acf78d`, daté du 18 à `05:17:31Z`, qui vise le commit `364f6582025d4c9c85690e1030924699f175b02d`.
- Message exact consulté : `attempt: 1`, `autopublish: false`, `version: 1.0.7`, liste de lanes de préparation. Ce n'est pas un catalogue fonctionnel ni une preuve que les lanes ont réussi. L'audio parle d'un **tag de version candidate**, sans promettre de nouveautés, de stabilité ou de performance.

### LiteLLM — deux branches regroupées en un sujet

- Brèves `38ab5de22b3e0a2c` et `ec3bf114255ce4e4`, rédigées le 18 à `06:19:35Z` et `06:19:21Z`.
- Notes officielles complètes : [v1.113.7](https://github.com/BerriAI/litellm/releases/tag/v1.113.7) et [v1.114.1](https://github.com/BerriAI/litellm/releases/tag/v1.114.1), publiées à `04:55:30Z` et `05:02:38Z` selon l'API ; `prerelease: false` dans les deux cas. Les dates du flux correspondent aux mises à jour des notes et ne remplacent pas ces dates de publication.
- Les ajustements MCP/OAuth sont conditionnels : hôte interne du fournisseur d'identité à autoriser, URL finales en cas de redirection. Les notes préviennent explicitement que `user_url_validation: false` désactive **tous** les contrôles d'URL sortantes. L'audio conserve cet avertissement au lieu d'en faire une recommandation générale.
- La commande Cosign est documentée ; aucune vérification effective d'image par notre rédaction n'est revendiquée. Les totaux hétérogènes « PR/fixed/changed » ne sont pas additionnés ni répétés dans l'audio.

### llama.cpp — nouvelle opération OpenCL, pas accélération universelle

- Brève `5eee7a5b85329bea`, rédigée le 18 à `06:19:14Z` : [tag b13451](https://github.com/ggml-org/llama.cpp/releases/tag/b13451).
- Page HTML 200 ; API **releases/tags** 404, mais référence Git existante vers [`df43bd8d62eccb382dadfbbe89534d10c8e5f7d3`](https://github.com/ggml-org/llama.cpp/commit/df43bd8d62eccb382dadfbbe89534d10c8e5f7d3), commit du 18 à `06:00:03Z`.
- [PR #32210](https://github.com/ggml-org/llama.cpp/pull/32210) relue : fermée et fusionnée le 18 à `06:00:04Z`, même commit. Ajout générique CONV_3D OpenCL, distinct d'une optimisation GMEM spécialisée décrite comme future. L'audio ne transforme pas les tests rapportés sur Qualcomm Adreno X2-90 en mesure indépendante ou en compatibilité/performance universelle.
- La mention « No functional change » concerne la clarification de conversions, pas l'ajout entier de CONV_3D ; aucune reprise de cette généralisation ambiguë de la brève.

## Autres entrées lues, non retenues

- `84191c8acbfbf8f2`, `2026-12-18T06:19:06Z` — [offre TV Samsung / Frandroid](https://www.frandroid.com/bons-plans/3368863_le-meilleur-tv-oled-de-lannee-cest-lui-note-10-10-le-samsung-65s99h-est-1-300-e-moins-cher) : bon plan matériel, hors angle IA choisi ; prix non requalifié.
- `4abc8ded758287ab`, `2026-12-14T07:59:30Z` — [canon électromagnétique / Journal du Geek](https://www.journaldugeek.com/2026/12/14/le-japon-fait-tirer-dix-fois-de-suite-son-canon-electromagnetique/) : ancien sujet et hors angle choisi.
- `78f7ebf157663f0e`, `2026-12-14T07:59:28Z` — [Data Act / ActuIA](https://www.actuia.com/actualite/le-data-act-peut-sappliquer-aux-abonnements-dia-generative-des-entreprises/) : ancien sujet déjà traité ; extraction tierce indisponible, non repris aujourd'hui.
- `a723a15f4b0071b7`, `2026-12-14T07:59:20Z` — [Polestar et Muse / Frandroid](https://www.frandroid.com/marques/polestar/3363325_malgre-sa-fidelite-a-google-polestar-sallie-a-muse-lagent-ia-de-meta-voici-les-pays-et-les-fonctions-retenus) : ancien sujet déjà traité, non requalifié aujourd'hui.

## Fabrication et limites

Script : **330 mots** par découpage sur espaces. Edge TTS `fr-FR-DeniseNeural`, débit `+8%`, retour 0 ; durée `afinfo` **130,440 secondes**, **782 640 octets**, mono 24 kHz. Aucun repli vocal nécessaire. Texte et audio portent le jour éditorial du 18 ; aucune heure de première publication n'est inventée dans le RSS.

L'outro distingue l'objectif de chiffre d'affaires en douze mois du reversement de 100 % des **bénéfices**. Il ne présente pas l'engagement comme des dons déjà effectués. Aucune soumission à un annuaire ni audience mesurée n'est impliquée.

Les réponses primaires et les premières erreurs sont conservées dans le dossier privé de recette daté. Les erreurs 403 de l'extracteur tiers ne sont pas attribuées à GitHub : les pages GitHub ont été relues directement en HTTPS strict.
