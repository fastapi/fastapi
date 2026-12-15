# Tester les dépendances de lifespan { #testing-lifespan-dependencies }

Pour tester un *chemin d'accès* qui utilise une dépendance de lifespan, effectuez la requête à l'intérieur de `with TestClient(app) as client`. L'entrée dans le bloc exécute le démarrage. La sortie exécute le nettoyage.

Par exemple, `/version` et `/release-notes`, présentés dans [Dépendances de lifespan](lifespan.md#share-an-http-client-across-requests), utilisent tous deux GitHub. Remplacez une seule fois le client HTTP partagé pour tester les deux routes hors ligne avec une version publiée connue.

## Tester avec une réponse GitHub fixe { #test-with-a-fixed-github-response }

Attribuez au client HTTP de l'application un `MockTransport` qui appelle `github_response()` pour chaque requête sortante. La fonction renvoie une version publiée dont le numéro de version et les notes de version sont connus.

Placez un fichier `__init__.py` vide et le fichier `test_main.py` suivant à côté de `main.py` afin que le test puisse importer l'application depuis `.main`.

{* ../../docs_src/events/github/test_main.py hl[7:9,14,20,22:25,27:29,31] *}

Exécutez `uv run pytest`. FastAPI recherche les dépendances de lifespan au démarrage, donc le test définit `app.dependency_overrides[github_client]` **avant d'entrer dans** `with TestClient(app)`. À l'intérieur du bloc, les deux requêtes lisent le numéro et les notes de version de la version publiée utilisée pour le test. La sortie du bloc ferme le client HTTP partagé. La suppression du [remplacement de dépendance](testing-dependencies.md) dans `finally` rétablit la dépendance d'origine pour les tests suivants.

Les applications qui passent un gestionnaire de lifespan à `FastAPI(lifespan=...)` utilisent le même modèle `with TestClient(app)`.
