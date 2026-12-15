# Dépendances de durée de vie { #lifespan-dependencies }

Utilisez `Depends(your_dependency, scope="lifespan")` pour créer une ressource une seule fois au démarrage et la partager entre les requêtes. Il s'agit d'une **dépendance de durée de vie**. Sa valeur reste disponible pendant toute la **durée de vie** de l'application, du démarrage à l'arrêt.

Vous pouvez écrire la dépendance avec `def` ou `async def`. Si la ressource ne nécessite aucun nettoyage, renvoyez-la avec `return`. Sinon, fournissez-la avec `yield` et placez le nettoyage après `yield`. FastAPI exécute ce nettoyage à l'arrêt.

Voici quelques cas d'utilisation :

* Pools de connexions à une base de données.
* Clients HTTP.
* Modèles de Machine Learning.

## Partager un client HTTP entre les requêtes { #share-an-http-client-across-requests }

Supposons que vous souhaitiez qu'un outil de vérification des mises à jour récupère la dernière version de FastAPI et que les utilisateurs puissent consulter les changements. Vous pouvez servir la version au format JSON sur `/version` et les notes de version sous forme de texte sur `/release-notes`. Les deux ont besoin de la dernière version publiée sur GitHub. Le partage d'un client HTTP leur permet de réutiliser les connexions ouvertes vers GitHub.

Installez le client HTTP avec `uv add httpx2`. Enregistrez cet exemple dans `main.py` et exécutez `uv run fastapi dev`.

{* ../../docs_src/events/github/main.py hl[17:18,21,24,30,34,39] *}

Ouvrez [`/version`](http://127.0.0.1:8000/version) pour voir la dernière version, puis [`/release-notes`](http://127.0.0.1:8000/release-notes) pour en savoir plus sur cette version.

### Choisir ce qui s'exécute au démarrage { #choose-what-runs-at-startup }

`Depends(github_client, scope="lifespan")` indique à FastAPI d'appeler `github_client()` une seule fois au démarrage. Le bloc `async with` ouvre le client, et `yield` le rend disponible pour les requêtes. À l'arrêt, l'exécution sort du bloc et ferme le client. Si vous exécutez [plusieurs processus workers](../deployment/server-workers.md), chaque worker dispose de son propre client.

Une dépendance de durée de vie peut elle-même dépendre d'autres dépendances de durée de vie. Ici, `github_client()` a besoin de l'URL de l'API GitHub, il déclare donc également `github_api_url` avec `scope="lifespan"`. FastAPI récupère d'abord l'URL et la transmet à `github_client()`.

Les deux *chemins d'accès* déclarent `get_latest_release()` via `ReleaseDep`. Cette dépendance classique utilise le client partagé pour récupérer la version à chaque requête, de sorte qu'une version nouvellement publiée apparaît sans redémarrer l'application.

Pour tester les deux routes avec une version connue, consultez [Tester les dépendances de durée de vie](testing-lifespan.md).

### Exécuter une dépendance pour toute l'application { #run-a-dependency-for-the-whole-application }

Parfois, vous souhaitez exécuter une tâche au démarrage même si aucun endpoint n'a besoin de sa valeur de retour. Par exemple, le [tutoriel SQL](../tutorial/sql-databases.md#create-database-tables-on-startup) enregistre la fonction qui crée les tables comme dépendance de l'application.

```Python
app = FastAPI(dependencies=[Depends(create_db_and_tables, scope="lifespan")])
```

FastAPI crée les tables avant de traiter les requêtes. Si la tâche nécessite également un nettoyage, elle peut utiliser `yield` de la même manière que `github_client()`.

Pour l'accès à la base de données, vous pouvez partager un moteur ou un pool de connexions entre les requêtes. Donnez à chaque requête sa propre [session de base de données](../tutorial/sql-databases.md#create-a-session-dependency) afin qu'elle puisse valider ou annuler sa propre transaction.

## Routeurs inclus et applications montées { #included-routers-and-mounted-applications }

Les routes que vous ajoutez avec `app.include_router()` appartiennent à l'application principale. Même si une seule de ces routes utilise une dépendance de durée de vie, FastAPI l'initialise au démarrage de l'application.

Une [sous-application montée](sub-applications.md) possède sa propre durée de vie. Le démarrage de l'application principale n'exécute que le cycle de vie de l'application principale.

## Utiliser un gestionnaire de contexte de durée de vie { #use-a-lifespan-context-manager }

Pour la logique de démarrage et d'arrêt dans FastAPI, il est recommandé d'utiliser les [dépendances de durée de vie](#share-an-http-client-across-requests), comme expliqué ci-dessus. Elles permettent à vos *chemins d'accès* et aux autres dépendances d'utiliser les ressources que vous créez au démarrage via `Depends()`.

FastAPI prend également en charge l'interface de durée de vie de plus bas niveau de Starlette. Si vous disposez déjà d'un gestionnaire de durée de vie, ou si une bibliothèque en fournit un, vous pouvez passer cette fonction directement à `FastAPI(lifespan=...)`. Dans l'exemple ci-dessous, `@asynccontextmanager` vous permet d'écrire le gestionnaire sous forme de fonction asynchrone avec `yield`.

{* ../../docs_src/events/tutorial003.py hl[13:19,22] *}

Dans cet exemple, le code avant `yield` rend le modèle disponible pour `/predict`. Le code après `yield` supprime les modèles à l'arrêt de l'application.

Pour convertir cet exemple en dépendance de durée de vie, supprimez `@asynccontextmanager` et le paramètre inutilisé `app`. Enregistrez ensuite la fonction comme [dépendance de l'application](#run-a-dependency-for-the-whole-application).

## Événements alternatifs (dépréciés) { #alternative-events-deprecated }

Les décorateurs `@app.on_event("startup")` et `@app.on_event("shutdown")` sont dépréciés. Pour déplacer l'initialisation et le nettoyage de deux gestionnaires d'événements vers une seule dépendance de durée de vie, placez l'initialisation avant `yield` et le nettoyage après. Si vous passez un gestionnaire `lifespan` à `FastAPI()`, FastAPI ignore les gestionnaires d'événements dépréciés.

## Détails techniques { #technical-details }

Le démarrage et l'arrêt de l'application font partie du [protocole de durée de vie ASGI](https://asgi.readthedocs.io/en/latest/specs/lifespan.html). Vous pouvez également en savoir plus sur les [gestionnaires de durée de vie dans Starlette](https://starlette.dev/lifespan/).
