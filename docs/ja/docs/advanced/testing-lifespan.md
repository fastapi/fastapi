# Lifespan依存関係のテスト { #testing-lifespan-dependencies }

Lifespan依存関係を使用する*path operation*をテストするには、`with TestClient(app) as client` 内でリクエストを送信します。ブロックに入ると起動処理が実行され、ブロックを抜けるとクリーンアップ処理が実行されます。

例えば、[Lifespan依存関係](lifespan.md#share-an-http-client-across-requests)の `/version` と `/release-notes` は、どちらもGitHubを使用します。共有HTTPクライアントを一度オーバーライドすると、既知のリリースを使って両方のルートをオフラインでテストできます。

## 固定のGitHubレスポンスによるテスト { #test-with-a-fixed-github-response }

アプリのHTTPクライアントに、送信リクエストごとに `github_response()` を呼び出す `MockTransport` を設定します。この関数は、既知のバージョンとリリースノートを含むリリースを返します。

テストで `.main` からアプリをインポートできるように、空の `__init__.py` と以下の `test_main.py` を `main.py` と同じディレクトリに配置します。

{* ../../docs_src/events/github/test_main.py hl[7:9,14,20,22:25,27:29,31] *}

`uv run pytest` を実行します。FastAPIは起動時にLifespan依存関係を検索するため、テストでは `with TestClient(app)` **に入る前に** `app.dependency_overrides[github_client]` を設定します。ブロック内では、2つのリクエストがテスト用リリースからバージョンとリリースノートを読み取ります。ブロックを抜けると、共有HTTPクライアントが閉じられます。`finally` で[依存関係のオーバーライド](testing-dependencies.md)を削除すると、後続のテストのために元の依存関係が復元されます。

`FastAPI(lifespan=...)` にLifespanハンドラーを渡すアプリも、同じ `with TestClient(app)` パターンを使用します。
