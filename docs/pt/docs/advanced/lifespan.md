# Dependências de Lifespan { #lifespan-dependencies }

Use `Depends(your_dependency, scope="lifespan")` para criar um recurso uma vez na inicialização e compartilhá-lo entre requests. Isso é uma **dependência de lifespan**. Seu valor permanece disponível durante todo o **lifespan** da aplicação, da inicialização ao encerramento.

Você pode escrever a dependência com `def` ou `async def`. Se o recurso não precisar de limpeza, retorne-o com `return`. Caso contrário, use `yield` para disponibilizá-lo e coloque a limpeza após o `yield`. O FastAPI executa essa limpeza no encerramento.

Alguns casos de uso incluem:

* Pools de conexões com bancos de dados.
* Clientes HTTP.
* Modelos de Aprendizado de Máquina.

## Compartilhe um cliente HTTP entre requests { #share-an-http-client-across-requests }

Suponha que você queira que um verificador de atualizações consulte a versão mais recente do FastAPI e que os usuários possam ler o que mudou. Você pode disponibilizar a versão como JSON em `/version` e as notas da versão como texto em `/release-notes`. Ambos precisam da versão mais recente do GitHub. Compartilhar um único cliente HTTP permite reutilizar conexões abertas com o GitHub.

Instale o cliente HTTP com `uv add httpx2`. Salve este exemplo como `main.py` e execute `uv run fastapi dev`.

{* ../../docs_src/events/github/main.py hl[17:18,21,24,30,34,39] *}

Abra [`/version`](http://127.0.0.1:8000/version) para ver a versão mais recente e, em seguida, [`/release-notes`](http://127.0.0.1:8000/release-notes) para ler sobre ela.

### Escolha o que executar na inicialização { #choose-what-runs-at-startup }

`Depends(github_client, scope="lifespan")` instrui o FastAPI a chamar `github_client()` uma vez na inicialização. O bloco `async with` abre o cliente, e `yield` o disponibiliza para os requests. No encerramento, a execução sai do bloco e fecha o cliente. Se você executar [múltiplos processos de trabalho](../deployment/server-workers.md), cada um terá seu próprio cliente.

Uma dependência de lifespan pode depender de outras dependências de lifespan. Aqui, `github_client()` precisa da URL da API do GitHub, então também declara `github_api_url` com `scope="lifespan"`. O FastAPI obtém a URL primeiro e a passa para `github_client()`.

Ambas as *operações de rota* declaram `get_latest_release()` por meio de `ReleaseDep`. Essa dependência regular usa o cliente compartilhado para buscar a versão a cada request, de modo que uma versão recém-publicada apareça sem reiniciar a aplicação.

Para testar ambas as rotas com uma versão conhecida, consulte [Testando Dependências de Lifespan](testing-lifespan.md).

### Execute uma dependência para toda a aplicação { #run-a-dependency-for-the-whole-application }

Às vezes, você quer executar uma tarefa na inicialização mesmo que nenhum endpoint precise do valor retornado. Por exemplo, o [tutorial de SQL](../tutorial/sql-databases.md#create-database-tables-on-startup) registra a função que cria as tabelas como uma dependência da aplicação.

```Python
app = FastAPI(dependencies=[Depends(create_db_and_tables, scope="lifespan")])
```

O FastAPI cria as tabelas antes de atender requests. Se a tarefa também precisar de limpeza, pode usar `yield` da mesma forma que `github_client()`.

Para acessar o banco de dados, você pode compartilhar um engine ou pool de conexões entre requests. Forneça a cada request sua própria [sessão de banco de dados](../tutorial/sql-databases.md#create-a-session-dependency) para que possa confirmar ou reverter sua própria transação.

## Routers incluídos e aplicações montadas { #included-routers-and-mounted-applications }

As rotas que você adiciona com `app.include_router()` pertencem à aplicação principal. Mesmo que apenas uma delas use uma dependência de lifespan, o FastAPI a inicializa quando a aplicação inicia.

Uma [subaplicação montada](sub-applications.md) tem seu próprio lifespan. Iniciar a aplicação principal executa apenas o lifespan dela.

## Use um gerenciador de contexto de lifespan { #use-a-lifespan-context-manager }

Para a lógica de inicialização e encerramento no FastAPI, recomenda-se usar [dependências de lifespan](#share-an-http-client-across-requests), conforme explicado acima. Elas permitem que suas *operações de rota* e outras dependências usem os recursos criados na inicialização por meio de `Depends()`.

O FastAPI também oferece suporte à interface de lifespan de nível mais baixo do Starlette. Se você já tem um manipulador de lifespan, ou se uma biblioteca fornece um, pode passar essa função diretamente para `FastAPI(lifespan=...)`. No exemplo abaixo, `@asynccontextmanager` permite escrever o manipulador como uma função assíncrona com `yield`.

{* ../../docs_src/events/tutorial003.py hl[13:19,22] *}

Neste exemplo, o código antes de `yield` disponibiliza o modelo para `/predict`. O código após `yield` remove os modelos quando a aplicação é encerrada.

Para converter este exemplo em uma dependência de lifespan, remova `@asynccontextmanager` e o parâmetro `app` não utilizado. Em seguida, registre a função como uma [dependência da aplicação](#run-a-dependency-for-the-whole-application).

## Eventos Alternativos (descontinuados) { #alternative-events-deprecated }

Os decoradores `@app.on_event("startup")` e `@app.on_event("shutdown")` estão descontinuados. Para mover a configuração e a limpeza de dois manipuladores de eventos para uma única dependência de lifespan, coloque a configuração antes de `yield` e a limpeza depois. Se você passar um manipulador de `lifespan` para `FastAPI()`, o FastAPI ignora os manipuladores de eventos descontinuados.

## Detalhes Técnicos { #technical-details }

A inicialização e o encerramento da aplicação fazem parte do [Protocolo de Lifespan do ASGI](https://asgi.readthedocs.io/en/latest/specs/lifespan.html). Você também pode ler mais sobre [manipuladores de lifespan no Starlette](https://starlette.dev/lifespan/).
