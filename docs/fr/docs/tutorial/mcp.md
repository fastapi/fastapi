# MCP - Model Context Protocol { #mcp-model-context-protocol }

Vous pouvez ajouter un **serveur MCP** à votre application **FastAPI**.

## Qu'est-ce que MCP ? { #what-is-mcp }

Le [Model Context Protocol (MCP)](https://modelcontextprotocol.io/docs/getting-started/intro) permet aux applications d'IA de découvrir et d'utiliser des **outils** fournis par un serveur.

Par exemple, si vous avez une boutique en ligne, vous pouvez transformer une fonction Python qui vérifie votre stock en un outil.

Un assistant IA (comme Codex/ChatGPT ou Claude) pourrait appeler cet outil pour répondre à une question comme « Avons-nous un plumbus en stock ? »

## Installer FastAPI avec la prise en charge de MCP { #install-fastapi-with-mcp-support }

Installez **FastAPI** avec l'extra `mcp` pour inclure [FastMCP](https://gofastmcp.com/).

<div class="termy">

```console
$ uv add "fastapi[standard,mcp]"

---> 100%
```

</div>

## Créer un serveur MCP { #create-an-mcp-server }

Créez un fichier `main.py` avec le code suivant.

{* ../../docs_src/mcp_/tutorial001.py hl[4,9] *}

`app.mcp()` crée un serveur **FastMCP** à l'adresse `/mcp`.

Le décorateur `@mcp.tool` rend `get_stock` disponible en tant qu'outil. FastMCP utilise la docstring et les annotations de type de la fonction pour indiquer aux clients ce que fait l'outil et quels arguments il accepte.

## Faire un essai { #try-it-out }

Exécutez votre application comme d'habitude.

<div class="termy">

```console
$ uv run fastapi dev
```

</div>

Connectez un client MCP à `http://127.0.0.1:8000/mcp` en utilisant **Streamable HTTP**.

Vous pouvez faire un essai avec la [CLI de FastMCP](https://gofastmcp.com/docs/cli/client). Ouvrez un autre terminal dans le même répertoire et listez les outils disponibles.

<div class="termy">

```console
$ uv run fastmcp list http://127.0.0.1:8000/mcp

Tools (1)

  get_stock(item: str) -> int
    Get the number of units of an item in stock.
```

</div>

Appelez maintenant `get_stock` avec `item=plumbus`.

<div class="termy">

```console
$ uv run fastmcp call http://127.0.0.1:8000/mcp get_stock item=plumbus

{
  "result": 5
}
```

</div>

## Utiliser la même fonction dans votre API { #use-the-same-function-in-your-api }

Pour les fonctions simples qui n'utilisent pas de dépendances, vous pouvez utiliser la même fonction comme outil MCP et comme *fonction de chemin d'accès*.

Dans cet exemple, nous ajoutons `@app.get()` à `get_stock` et modifions le chemin du serveur MCP avec `app.mcp("/assistant")`.

{* ../../docs_src/mcp_/tutorial002.py hl[4,9:10] *}

Vous pouvez maintenant ouvrir [http://127.0.0.1:8000/items/plumbus/stock](http://127.0.0.1:8000/items/plumbus/stock) dans votre navigateur et voir `5`.

Pour appeler l'outil depuis votre client MCP, utilisez la nouvelle URL `http://127.0.0.1:8000/assistant`.

Le *chemin d'accès* apparaît dans les [documents interactifs de l'API](http://127.0.0.1:8000/docs). Les clients MCP découvrent l'outil directement auprès du serveur MCP.

## Dépendances et authentification { #dependencies-and-authentication }

/// warning | Alertes

Par défaut, toute personne pouvant accéder au serveur MCP peut appeler ses outils.

Les dépendances FastAPI, y compris les [dépendances globales](dependencies/global-dependencies.md), **ne s'appliquent pas aux outils MCP**. Par exemple, même si vous exigez une authentification pour `GET /items/{item}/stock` à l'aide d'une dépendance FastAPI, l'outil `get_stock` reste accessible aux clients MCP.

Si vous déclarez un paramètre uniquement avec `Depends()` de FastAPI, FastMCP pourrait l'exposer comme un argument que le client MCP peut fournir. Cela pourrait par exemple se produire avec une dépendance qui [récupère l'utilisateur actuel](security/get-current-user.md).

///

Pour protéger votre serveur MCP, passez un [fournisseur d'authentification FastMCP](https://gofastmcp.com/docs/servers/auth/authentication) lors de sa création avec `app.mcp(auth=...)`.

### Utiliser la même fonction de dépendance { #use-the-same-dependency-function }

[FastMCP possède son propre `Depends()`](https://gofastmcp.com/docs/servers/dependency-injection). Vous pouvez l'importer sous le nom `MCPDepends` et l'utiliser avec `Depends()` de FastAPI dans le même type `Annotated`.

Par exemple, vous pouvez récupérer l'inventaire de votre boutique à partir d'une dépendance appelée `get_inventory()`.

{* ../../docs_src/mcp_/tutorial003.py hl[3:4,14:18,23] *}

Lorsque vous appelez le *chemin d'accès*, FastAPI utilise `Depends(get_inventory)`. Lorsque vous appelez l'outil, FastMCP utilise `MCPDepends(get_inventory)`.

Dans les deux cas, le client fournit uniquement `item`. La valeur de retour de `get_inventory()` est transmise au paramètre `stock`.

Si votre dépendance possède des [sous-dépendances](dependencies/sub-dependencies.md), assurez-vous que FastAPI et FastMCP peuvent également les résoudre.

## En savoir plus { #learn-more }

Vous pouvez utiliser le serveur renvoyé par `app.mcp()` pour ajouter d'autres fonctionnalités MCP, comme des **ressources** et des **prompts**. Pour en savoir plus, consultez la [documentation de FastMCP](https://gofastmcp.com/docs/servers/server).

## Déployer votre application { #deploy-your-app }

Vous pouvez [déployer votre application **FastAPI**](../deployment/index.md), y compris son serveur MCP, comme n'importe quelle autre application FastAPI.

Si vous déployez votre application sur un domaine public, définissez `FASTAPI_PUBLIC_URL` sur l'URL publique de votre application, par exemple `https://api.example.com`. Cela permet à FastMCP d'accepter les requêtes destinées à cet hôte.

Si vous déployez sur [FastAPI Cloud](../deployment/fastapicloud.md), `FASTAPI_PUBLIC_URL` est définie automatiquement pour vous.
