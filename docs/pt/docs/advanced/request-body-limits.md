# Limites do Corpo do Request { #request-body-limits }

Imagine que sua aplicação recebe pequenos requests JSON, mas você também quer permitir que os usuários enviem arquivos maiores.

Você pode definir `max_body_size` em bytes ao criar sua aplicação `FastAPI`. Depois, pode definir um limite diferente para um `APIRouter` ou para uma única *operação de rota*.

{* ../../docs_src/request_body_limits/tutorial001.py hl[3:4,17] *}

* `POST /items` usa o limite da aplicação de 1 MiB (`1024 * 1024` bytes).
* `POST /uploads/` usa o limite do router de 100 MiB.
* `POST /uploads/small` tem seu próprio limite de 10 MiB.

## O que conta para o limite? { #what-counts-toward-the-limit }

O limite se aplica ao **corpo inteiro do request**. Se você enviar dois arquivos no mesmo request, ambos os arquivos, quaisquer campos de formulário e os bytes usados para codificar o formulário multipart contam para esse único limite. A URL e os cabeçalhos do request ficam fora do corpo.

O **FastAPI** conta os bytes que lê, mesmo que o cliente envie o corpo em partes sem um cabeçalho `Content-Length`. Se uma leitura exceder o limite, o FastAPI para de ler e retorna uma response HTTP **413 Content Too Large**, caso a response ainda não tenha sido iniciada.

Se sua *operação de rota* lê o corpo por conta própria, ela pode começar a executar antes que o FastAPI saiba o tamanho total. Por exemplo, se você estiver gravando um upload em um arquivo temporário à medida que os dados chegam, termine a leitura antes de publicar o arquivo.

Com [`UploadFile`](../tutorial/request-files.md#file-parameters-with-uploadfile), um arquivo pode passar da memória para o disco à medida que cresce. Seu conteúdo continua contando para o mesmo limite.

## Defina um padrão para um router { #set-a-default-for-a-router }

Você também pode passar `max_body_size` para `include_router()`. O router incluído usa esse padrão, a menos que declare seu próprio limite. Uma *operação de rota* sempre pode declarar um limite próprio, menor ou maior.

Se você deixar `max_body_size` com seu valor padrão de `None`, ele herda o limite do router ou da aplicação que o contém. Aplicações montadas herdam o limite da aplicação principal da mesma forma. Se você não definir um limite em nenhum lugar, o FastAPI deixa o tamanho do corpo ilimitado. Use um número inteiro positivo para a quantidade de bytes, ou `0` para permitir apenas um corpo vazio.

/// note | Middleware que lê o corpo

Se seu middleware lê o corpo antes de o FastAPI selecionar uma *operação de rota*, o limite da aplicação se aplica a essa leitura. No exemplo acima, um middleware que chama `await request.body()` rejeitaria um upload de 2 MiB antes que ele chegasse ao router que permite 100 MiB.

Se o middleware passa o request para uma aplicação montada, o limite dessa aplicação também se aplica aos bytes já lidos.

Se seu middleware precisa ler esses uploads, defina um limite suficientemente grande na aplicação e limites menores nas *operações de rota* que precisarem deles.

///

## Defina limites para campos de formulário e arquivos { #set-limits-for-form-fields-and-files }

Você pode definir limites para campos de formulário e arquivos na configuração `form_limits`.

Cada configuração é herdada de forma independente, então você pode sobrescrever apenas os limites necessários na aplicação, em um router, em `include_router()` ou em uma única *operação de rota*.

{* ../../docs_src/request_body_limits/tutorial002.py hl[5,13] *}

* `max_fields` define o número máximo de campos de texto. O padrão é 1.000.
* `max_files` define o número máximo de arquivos em um formulário multipart. O padrão é 1.000.
* `max_part_size` define o tamanho máximo em bytes de cada campo de texto. O padrão é 1 MiB. Para formulários codificados em URL, o Starlette conta o nome e o valor codificados juntos.

O FastAPI passa essas configurações para o Starlette quando ele analisa um request para um parâmetro `Form`, `File` ou `UploadFile`, incluindo parâmetros em dependências. Exceder um limite do analisador retorna HTTP 400. Use `max_body_size` para limitar o request inteiro, incluindo o conteúdo dos arquivos enviados.

Se você analisar um formulário por conta própria, passe seus limites na primeira chamada a `request.form()`. O Starlette armazena em cache o formulário analisado nesse request.
