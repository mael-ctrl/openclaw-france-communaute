# Sources de l'édition du 9 décembre 2026

Revue réalisée par IA, voix synthétique. Huit brèves les plus récentes par instant `date_redac`, lues au SHA `7c1db6bb995f2afacb30a9fbc9144829dbc2df1d` ; quatre sujets retenus après lecture des sources primaires. Les JSON historiques ne sont pas modifiés. Le jour éditorial ne documente pas la première publication.

## Sujets retenus

1. **Pydantic AI**, brève `b24653a543628e34` : [release v1.107.12](https://github.com/pydantic/pydantic-ai/releases/tag/v1.107.12), `published_at=2026-12-09T00:09:35Z`, `prerelease=false`, et [avis officiel GHSA-hhg5-78fg-8wp7](https://github.com/pydantic/pydantic-ai/security/advisories/GHSA-hhg5-78fg-8wp7), publié à 03:10:41 UTC. Gravité moyenne ; fichiers du stockage du fournisseur lus avec les identifiants de l'application à partir d'une URL soumise par le client. Correctifs 1.107.12 et 2.80.0 pour pydantic-ai/pydantic-ai-slim. Les plages affectées ne couvrent pas toutes les versions. Le script ne prétend pas avoir testé les correctifs ni toutes les installations ; il renvoie à l'avis exact. Le sous-paquet pydantic-ai-harness a son propre correctif 0.80.0, non développé à l'oral.
2. **llama.cpp**, brève `e73d59494e36fd06` : [b13091](https://github.com/ggml-org/llama.cpp/releases/tag/b13091), `published_at=2026-12-09T03:57:17Z`, `prerelease=true`. Note : « server : keep a stop request made while the model loads (#33901) ». Portée limitée à la conservation de la demande d'arrêt ; aucun gain de vitesse annoncé ni installation effectuée.
3. **Langflow**, brève `1d6eda16cb945acd` : [v1.14.0](https://github.com/langflow-ai/langflow/releases/tag/v1.14.0), `published_at=2026-12-08T23:48:04Z` (9 décembre à Paris), `prerelease=false`. Retrait du composant `ext:altk:ALTKAgentComponent@official`, remplacement manuel par Agent, reconfiguration, reconnexion et test. La validation des outils et la réflexion post-outil ne sont pas reproduites automatiquement. La note complète comporte aussi d'autres changements ; ce n'est pas un inventaire exhaustif de la release.
4. **LangChain**, brève `a269052420ccc449` : [The Citizen Evaluator: the missing half of the Citizen Developer](https://www.langchain.com/blog/citizen-evaluator-developer), par Joel Johnson. **La page affiche le 4 décembre 2026**, tandis que la brève porte une date source du 9. L'audio conserve explicitement le 4 décembre et parle d'une reprise par la veille, pas d'une annonce du jour. SME signifie ici *subject matter expert* (expert métier), et non PME : le script ne reprend pas cette ambiguïté du résumé. Proposition d'un éditeur qui promeut ses outils, pas résultat indépendant d'efficacité. Le prestataire d'extraction a répondu 403 ; lecture HTTPS directe TLS strict réussie, HTML conservé.

## Sélection non retenue

- `4d199603824e5b4c` : autre préversion llama.cpp ; ne pas multiplier les sujets du même outil.
- `42259068c4967258` : nightly Langflow, non retenue au profit de la note stable explicite.
- `f23b54f7dc1a0ed4` : Microsoft/TechCrunch, non retenue et non présentée comme vérifiée.
- `d9fe914f37395045` : Codex alpha, non retenue ; aucune fonctionnalité déduite d'un numéro.

L'outro distingue l'objectif de chiffre d'affaires et l'engagement de reversement de 100 % des **bénéfices**, sans annoncer de dons réalisés. Les captures des sources, les retours API et les journaux techniques sont conservés dans le lot privé `crabe-chantiers/podcast/2026-12-09-1830/`.
