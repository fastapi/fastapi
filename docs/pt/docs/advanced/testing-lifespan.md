# Testando Dependências de Lifespan { #testing-lifespan-dependencies }

Para testar uma *operação de rota* que usa uma dependência de lifespan, faça o request dentro de `with TestClient(app) as client`. Entrar no bloco executa a inicialização. Sair dele executa a limpeza.

Por exemplo, `/version` e `/release-notes` de [Dependências de Lifespan](lifespan.md#share-an-http-client-across-requests) usam o GitHub. Substitua o cliente HTTP compartilhado uma única vez para testar ambas as rotas offline com uma versão conhecida.

## Teste com uma response fixa do GitHub { #test-with-a-fixed-github-response }

Configure o cliente HTTP da aplicação com um `MockTransport` que chama `github_response()` para cada request de saída. A função retorna uma versão conhecida e suas notas de lançamento.

Coloque um `__init__.py` vazio e o seguinte `test_main.py` no mesmo diretório de `main.py` para que o teste possa importar a aplicação de `.main`.

{* ../../docs_src/events/github/test_main.py hl[7:9,14,20,22:25,27:29,31] *}

Execute `uv run pytest`. O FastAPI consulta as dependências de lifespan na inicialização, por isso o teste define `app.dependency_overrides[github_client]` **antes de entrar** em `with TestClient(app)`. Dentro do bloco, os dois requests leem a versão e as notas do lançamento de teste. Sair do bloco fecha o cliente HTTP compartilhado. Remover a [substituição da dependência](testing-dependencies.md) em `finally` restaura a dependência original para testes posteriores.

Aplicações que passam um manipulador de lifespan para `FastAPI(lifespan=...)` usam o mesmo padrão `with TestClient(app)`.
