# Qualification Artifacts P9 — préparation IA autonome

Cette arborescence est un **banc synthétique**, pas le moteur du média. `activation=false`, `github_transfer_qualified=false`, `retention_observed=false`. Aucun résultat loopback ne prouve un upload/download GitHub, une rétention, Linux, OVH ou FTP.

## Entrées et dépendances

- Workflow : `.github/workflows/qualification-artifacts.yml`, manuel `workflow_dispatch` seulement, deux jobs, aucun checkout ni appel du workflow média. Les répertoires propres à chaque job utilisent `github.workspace`, contexte autorisé dans `jobs.<job_id>.env` ; `runner.temp` y est refusé par GitHub avant exécution. Le workspace de runner reste vide de checkout et distinct du dépôt d’exploitation. Scripts embarqués identiques aux sources de ce dossier. L'addendum d'admission du 10 décembre refuse toute redirection des endpoints API de `cloud-check` avant transmission d'Authorization à une autre origine ; les deux copies embarquées et l'empreinte sont mises à jour ensemble. Le patch historique reste conservé séparément, inchangé.
- `cloud_harness.py`, `fixtures/fixture.py`, `candidate/` : producteur de micro-site et lecteur existants. Le sous-dossier `candidate/engine` n'est jamais importé par le média ; ses dépendances métier sont remplacées explicitement par la fixture. Ne pas déplacer ses fichiers dans `engine/` ou `outils/` du média.
- `collect.py` : acquisition GET de la tentative exacte, job producteur unique, une ancre horodatée puis ZIP brut. Dépôt et workflow fixes ; aucun « latest », dispatch ou téléversement.
- `after_run.py` : lecture hors réseau, contrôle ZIP/TAR/reçu/identité, aucune exécution du code restauré.
- `validate_workflow.py` : contrat statique JSON sous-ensemble YAML 1.2, paramètres des actions, Bash, sources embarquées et empreinte du workflow revue ; pas validation serveur GitHub.
- `delivery_guard.py` : contrôle ciblé des chemins/dépendances et patches d'addition, pas analyse de code hostile générale.
- `http_double.py` : serveur HTTP de recette exclusivement loopback, credential/IDs/signatures factices. Jamais une source d'identifiants de qualification réelle.
- `contracts/` : `action.yml`, licences MIT et pins des actions ; aucune dépendance Python externe, aucun exécutable upstream.

Python ≥3.9 (recette macOS 3.9.6). Bash est requis par la validation. Le collecteur réel futur exige `gh` déjà installé/configuré dans le **HOME courant** ; son environnement est réduit à HOME/GH_CONFIG_DIR/PATH/SSL_CERT_FILE, sans hériter de jeton/proxy. TLS stdlib conserve la vérification du certificat et du nom d’hôte : `SSL_CERT_FILE` explicite est respecté (chemin invalide refusé), sinon racines système ; le repli `/etc/ssl/cert.pem` n’est sélectionné que sur macOS s’il existe. L’environnement de `gh` ne fabrique pas de chemin de CA pour Linux. Le garde de remise reste strict sur tous les corps ; ses tests inspectent une projection des sources livrées, sans les `__pycache__` produits par les imports de la recette.

## Contrats locaux découvrables

Depuis la racine d'une copie dédiée, HOME et TMPDIR neufs. `TEST_OUT` existant **hors du dossier de code** est facultatif : sans cette variable, les tests utilisent des répertoires temporaires neufs sous TMPDIR et les nettoient.

```sh
python3 -B outils/qualification_artifacts/validate_workflow.py
python3 -B -m unittest discover -s tests -p 'test_p9_*.py' -v
```

Les tests écrivent sous `TEST_OUT` ou leurs temporaires, utilisent des doubles explicites et ne contactent jamais GitHub intentionnellement. La remise privée fournit `replay.py`, qui ajoute confinement OS, canaris, sortie neuve et application réelle du patch. La découverte unittest ordinaire ne requiert pas de variable privée ; ne pas assimiler cette CI à une qualification distante. Ces tests spécifiques ne changent pas le workflow média.

## Acquisition et lecture futures, seulement après autorisation distincte

Ne pas utiliser les IDs ni SHA des fixtures. Après un véritable run manuel approuvé et terminé, fournir RUN/ATTEMPT/SHA exacts. La destination est absolue, neuve, sans symlink, parent existant, **hors du dossier de l'outil**. Le collecteur ne demande plus d'écrire dans le code installé.

```sh
# TOOL = chemin de ce dossier ; CAPTURE et RESTORE = destinations neuves absolues.
: "${RUN:?}" "${ATTEMPT:?}" "${SHA:?}" "${TOOL:?}" "${CAPTURE:?}" "${RESTORE:?}"
python3 -B "$TOOL/collect.py" --run "$RUN" --attempt "$ATTEMPT" --sha "$SHA" \
  --out "$CAPTURE" --seconds 60 --max-bytes 12000000
# Poursuivre UNIQUEMENT si code 0 et result.json acquired=true, mêmes identités.
python3 -B "$TOOL/after_run.py" --anchor "$CAPTURE/anchor.json" \
  --artifact "$CAPTURE/artifact.json" --run "$CAPTURE/run-attempt.json" \
  --archive "$CAPTURE/artifact.zip" --expected-sha "$SHA" \
  --expected-run "$RUN" --expected-attempt "$ATTEMPT" --out "$RESTORE"
```

Jeton obtenu en mémoire par `gh auth token`, jamais affiché/argument CLI/persisté. Collecteur : 0 acquisition complète, 1 refus consigné, 2 refus CLI/destination. Un ZIP laissé après refus n'est pas admis. Budgets : API 1 Mo, journal 4 Mo, ZIP 2,1 Mo, total 12 Mo par défaut/24 Mo plafond, 60 s/120 s plafond. Sortie privée 0700, fichiers 0600. Aucun verrou contre un écrivain du même utilisateur ; arrêt brutal et disque plein restent des limites.

Rétention **demandée 1 jour**, non observée. Le SHA du ZIP de service est distinct du SHA du TAR. Les logs/API sont sous la même autorité GitHub, pas une ancre indépendante de ce service : conserver le canal acquis hors service. Un lecteur hors réseau ne prouve pas l'authenticité des captures fournies, et des booléens ne l'établissent jamais. Sans vrai contexte/journal/ancre autorisés, aucune qualification distante.

## Sources et licences

Les contrats proviennent de `actions/upload-artifact` à `cf430e030ddbb5b0abf93d22962f4752f3646cd9` et `actions/download-artifact` à `9000827ccba6bdab643e8b6fd33ac0654aef8333`, MIT conservée dans chaque dossier de contrats. Les sources TypeScript ont été lues, pas intégrées ni exécutées. Le workflow référence les actions à ces SHA complets ; leur exécution future reste une mission distincte. Sources Python du projet réemployées ; adaptations limitées à l'installation portable et aux gardes de remise, aucun nouveau moteur FTP.
