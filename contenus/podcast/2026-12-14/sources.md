# Sources de La Brève du Crabe — 14 décembre 2026

Texte produit par IA, voix synthétique. Huit dernières brèves lues, triées par `date_redac` décroissante, depuis le blob de `data/breves.json` au commit **`0d8a348504cbf1ff79344d9cc1f9067380334595`**. Sélection conservée dans `breves-snapshot.json`. Quatre sujets retenus ; les brèves historiques ne sont pas réécrites par cette édition.

## 1. Data Act et abonnements IA

- Brève `78f7ebf157663f0e`, rédaction du 14 décembre à 07:59:28 UTC.
- [ActuIA, article du 14 décembre](https://www.actuia.com/actualite/le-data-act-peut-sappliquer-aux-abonnements-dia-generative-des-entreprises/), corps relu en HTTPS le 14 décembre.
- [Conditions additionnelles Mistral](https://legal.mistral.ai/terms/additional-terms), version affichée du 25 septembre 2026, relue : section « Additional Terms for switching and deletion », périmètre UE et contrats à partir du 12 septembre 2025, préavis de deux mois, frais de changement pour demandes antérieures au 12 janvier 2027, pénalités de résiliation anticipée distinctes (4.2.3).
- Le script garde conditionnelle l'application à l'ensemble des abonnements IA : aucune conclusion juridique générale. L'échéance du 12 janvier 2027 est celle rapportée par ActuIA ; le texte EUR-Lex a renvoyé un corps vide (HTTP 202) à deux URL lors de cette lecture, donc pas de relecture intégrale du règlement revendiquée.

## 2. Polestar et Muse : parcours d'achat, pas logiciel embarqué

- Brève `a723a15f4b0071b7`, rédaction du 14 à 07:59:20 UTC.
- [Frandroid, article du 14 décembre à 08:28](https://www.frandroid.com/marques/polestar/3363325_malgre-sa-fidelite-a-google-polestar-sallie-a-muse-lagent-ia-de-meta-voici-les-pays-et-les-fonctions-retenus), corps relu le 14.
- **Correction explicite dans l'audio** : malgré le titre/résumé de la brève, le corps de Frandroid précise que Muse ne s'installe pas dans les voitures ; le partenariat concerne découverte, comparaison et réservation d'essai. Annonce du 11 décembre, Suède/Norvège/Danemark/Royaume-Uni ; pas de connecteur France annoncé.
- Le [communiqué Polestar lié par Frandroid](https://media.polestar.com/releases/1032?lang=ww_WW) a livré seulement l'enveloppe JavaScript, pas son corps éditorial. Le script attribue donc l'information à Frandroid, sans prétendre avoir relu le communiqué primaire ou essayé le service. Un HTTP 200 ne valide pas le contenu manquant.

## 3. Hermes Agent : canary, pas stable

- Brève `1ebd4f5830d5392a`, rédaction du 14 à 07:59:12 UTC.
- [Release officielle canary.20261214T070524Z-v1.0.3](https://github.com/NousResearch/hermes-agent/releases/tag/canary.20261214T070524Z-v1.0.3), API GitHub relue le 14 : `prerelease=true`, `published_at=2026-12-14T07:49:15Z`.
- Métadonnées Arxiv compactes et identifiants manquants dans les lots ; tests natifs d'installation/conversation marqués « Passed » pour macOS DMG+ZIP arm64 et Windows MSIX arm64/x64. Le tableau relu ne donne pas de téléchargement Linux ; ce point du résumé matinal n'est pas repris. Ce sont les résultats annoncés par l'éditeur, pas notre recette multi-OS.

## 4. OpenClaw : note de version actualisée

- Brève `2cc5af48d4041abe`, rédaction du 14 à 07:59:07 UTC.
- [Release officielle v2026.12.11](https://github.com/openclaw/openclaw/releases/tag/v2026.12.11), API relue le 14 : `prerelease=false`, `published_at=2026-12-14T10:47:42Z` à cette consultation. Cet horodatage n'est pas celui du flux matinal (`07:57:41+00:00`) : les deux observations sont conservées sans déduire une première publication.
- [Changelog attaché au tag](https://raw.githubusercontent.com/openclaw/openclaw/v2026.12.11/CHANGELOG/2026.12.11.md), relu : reprise après interruptions et améliorations de mise à jour Linux/Windows dans les highlights. Contrairement à l'extrait du matin, la note complète fournit désormais ces détails. Pas de test indépendant du logiciel revendiqué.
- La release provisoire de l'autre brève OpenClaw (`75099909d702dbc3`, tag `release-publish/bb5468488f32-1797235042`) renvoie 404 par l'API : elle n'est pas utilisée pour affirmer qu'un correctif précis figure dans la stable.

## Périmètre et traçabilité

Les quatre sujets sont liés aux huit brèves du snapshot, dont six rédigées le 14 et deux le 13. Le canon électromagnétique, les préversions Langflow/Gemini CLI et le tag OpenClaw provisoire ne sont pas retenus. Les échecs de l'extracteur Firecrawl (403) ne sont pas assimilés à des refus des sites : ActuIA et Frandroid ont été relus directement en HTTPS strict. Un premier extracteur local dépendant de BeautifulSoup indisponible a été remplacé par une extraction stdlib, sans installation.

Le jour éditorial n'est pas une date de première publication. L'outro distingue l'objectif de chiffre d'affaires et l'engagement de reverser **100 % des bénéfices**, sans affirmer des dons déjà réalisés. Captures originales, métadonnées et logs techniques conservés hors dépôt dans le lot privé daté de production.
