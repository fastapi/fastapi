# Verificação Estrita de Content-Type { #strict-content-type-checking }

Por padrão, o **FastAPI** interpreta o corpo de uma requisição como JSON somente quando o cabeçalho `Content-Type` indica JSON, por exemplo `application/json`.

/// warning | Tipo `Json` do Pydantic

Evite usar o tipo `Json` do Pydantic para dados de requisição.

Para um corpo de requisição JSON, declare diretamente o tipo esperado, por exemplo `Item`. Não envolva o tipo do corpo em `Json[Item]` do Pydantic.

Esse tipo instrui o Pydantic a decodificar JSON a partir de uma string ou bytes durante a validação. Um endpoint declarado dessa forma pode aceitar JSON enviado como `text/plain` mesmo com `strict_content_type=True`.

Um navegador pode enviar uma requisição de texto simples entre origens sem um preflight de CORS. O endpoint pode alterar o estado mesmo que o navegador impeça a página que enviou a requisição de ler a resposta.

///

## Risco de CSRF { #csrf-risk }

A verificação estrita de content-type ajuda a proteger endpoints JSON contra **cross-site request forgery (CSRF)** quando uma aplicação é executada em `localhost` ou em uma rede interna e confia nas requisições dessa rede sem autenticação.

## Exemplo de Ataque { #example-attack }

Imagine que você desenvolve uma forma de executar um agente de IA local.

Ele fornece uma API em

```
http://localhost:8000/v1/agents/multivac
```

Há também um frontend em

```
http://localhost:8000
```

/// tip | Dica

Observe que ambos têm o mesmo host.

///

Usando o frontend, você pode fazer o agente de IA executar ações em seu nome.

Como está em execução **localmente** e não na Internet aberta, você decide **não configurar autenticação**, confiando apenas no acesso à rede local.

Então um de seus usuários poderia instalá-lo e executá-lo localmente.

Em seguida, poderia abrir um site malicioso, por exemplo:

```
https://evilhackers.example.com
```

E esse site malicioso envia requisições usando `fetch()` com um corpo `Blob` para a API local em

```
http://localhost:8000/v1/agents/multivac
```

Neste exemplo, a requisição não tem um cabeçalho `Content-Type` nem outros cabeçalhos que acionariam um preflight de CORS. A API local aceita requisições sem credenciais porque confia no acesso pela rede local.

Então o site malicioso poderia fazer o agente de IA local enviar mensagens raivosas ao ex-chefe do usuário... ou pior. 😅

## Internet Aberta { #open-internet }

Se sua aplicação está na Internet aberta, você não “confiaria na rede” nem deixaria qualquer pessoa enviar requisições privilegiadas sem autenticação.

Atacantes poderiam simplesmente executar um script para enviar requisições à sua API, sem necessidade de interação do navegador, então você provavelmente já está protegendo quaisquer endpoints privilegiados.

O exemplo acima depende de a rede local ser a única proteção da aplicação.

## Permitindo Requisições sem Content-Type { #allowing-requests-without-content-type }

Se você precisa dar suporte a clientes que não enviam um cabeçalho `Content-Type`, você pode desativar a verificação estrita definindo `strict_content_type=False`:

{* ../../docs_src/strict_content_type/tutorial001.py hl[4] *}

Com essa configuração, requisições sem um cabeçalho `Content-Type` terão o corpo interpretado como JSON, o mesmo comportamento das versões mais antigas do FastAPI.

/// note | Nota

Esse comportamento e configuração foram adicionados no FastAPI 0.132.0.

///
