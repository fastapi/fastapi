# lifespan依存関係 { #lifespan-dependencies }

`Depends(your_dependency, scope="lifespan")` を使うと、起動時に一度だけリソースを作成し、リクエスト間で共有できます。これが **lifespan依存関係** です。その値は、起動からシャットダウンまで、アプリケーションの **lifespan** 全体を通して利用できます。

依存関係は `def` または `async def` で記述できます。リソースのクリーンアップが不要な場合は、`return` で返します。必要な場合は、`yield` で渡し、その後にクリーンアップ処理を記述します。FastAPIはシャットダウン時にそのクリーンアップ処理を実行します。

用途には次のようなものがあります:

* データベース接続プール。
* HTTPクライアント。
* 機械学習モデル。

## リクエスト間でのHTTPクライアントの共有 { #share-an-http-client-across-requests }

更新チェッカーでFastAPIの最新バージョンを取得し、ユーザーが変更内容を読めるようにしたいとします。`/version` でバージョンをJSONとして、`/release-notes` でリリースノートをテキストとして提供できます。どちらもGitHubから最新リリースを取得する必要があります。1つのHTTPクライアントを共有することで、GitHubへの既存の接続を再利用できます。

`uv add httpx2` でHTTPクライアントをインストールします。この例を `main.py` として保存し、`uv run fastapi dev` を実行してください。

{* ../../docs_src/events/github/main.py hl[17:18,21,24,30,34,39] *}

[`/version`](http://127.0.0.1:8000/version) を開いて最新バージョンを確認し、次に [`/release-notes`](http://127.0.0.1:8000/release-notes) を開いてそのリリースについて読んでみてください。

### 起動時に実行する処理の選択 { #choose-what-runs-at-startup }

`Depends(github_client, scope="lifespan")` は、起動時に一度だけ `github_client()` を呼び出すようFastAPIに指示します。`async with` ブロックがクライアントを開き、`yield` によってリクエストで利用できるようにします。シャットダウン時にブロックを抜け、クライアントを閉じます。[複数のワーカープロセス](../deployment/server-workers.md)を実行する場合、各ワーカーは独自のクライアントを持ちます。

lifespan依存関係自体が、他のlifespan依存関係に依存することもできます。ここでは、`github_client()` にGitHub APIのURLが必要なので、`github_api_url` も `scope="lifespan"` で宣言しています。FastAPIは最初にURLを取得し、それを `github_client()` に渡します。

両方の *path operation* は、`ReleaseDep` を通して `get_latest_release()` を宣言しています。この通常の依存関係は、共有クライアントを使ってリクエストごとにリリースを取得するため、アプリケーションを再起動しなくても新しく公開されたバージョンが表示されます。

既知のリリースを使って両方のルートをテストする方法については、[lifespan依存関係のテスト](testing-lifespan.md)を参照してください。

### アプリケーション全体での依存関係の実行 { #run-a-dependency-for-the-whole-application }

どのエンドポイントも戻り値を必要としない場合でも、起動時にタスクを実行したいことがあります。例えば、[SQLチュートリアル](../tutorial/sql-databases.md#create-database-tables-on-startup)では、テーブルを作成する関数をアプリケーションの依存関係として登録しています。

```Python
app = FastAPI(dependencies=[Depends(create_db_and_tables, scope="lifespan")])
```

FastAPIはリクエストの処理を開始する前にテーブルを作成します。タスクにクリーンアップも必要な場合は、`github_client()` と同じように `yield` を使えます。

データベースへのアクセスでは、エンジンや接続プールをリクエスト間で共有できます。各リクエストが自身のトランザクションをコミットまたはロールバックできるように、それぞれに独自の[データベースセッション](../tutorial/sql-databases.md#create-a-session-dependency)を用意してください。

## インクルードされたルーターとマウントされたアプリケーション { #included-routers-and-mounted-applications }

`app.include_router()` で追加したルートは、メインアプリケーションに属します。それらのルートのうち1つだけがlifespan依存関係を使用する場合でも、FastAPIはアプリケーションの起動時にその依存関係を初期化します。

[マウントされたサブアプリケーション](sub-applications.md)には、独自のlifespanがあります。メインアプリケーションを起動しても、実行されるのはメインアプリケーションのlifespanだけです。

## lifespanコンテキストマネージャーの使用 { #use-a-lifespan-context-manager }

FastAPIでの起動およびシャットダウンの処理には、上で説明した [lifespan依存関係](#share-an-http-client-across-requests)の使用を推奨します。これにより、*path operation* や他の依存関係から、起動時に作成したリソースを `Depends()` を通して利用できます。

FastAPIは、Starletteの低レベルなlifespanインターフェースもサポートしています。既存のlifespanハンドラーがある場合や、ライブラリが提供している場合は、その関数を `FastAPI(lifespan=...)` に直接渡せます。以下の例では、`@asynccontextmanager` によって、`yield` を使う非同期関数としてハンドラーを記述できます。

{* ../../docs_src/events/tutorial003.py hl[13:19,22] *}

この例では、`yield` より前のコードが、`/predict` でモデルを利用できるようにします。`yield` より後のコードは、アプリケーションのシャットダウン時にモデルをクリアします。

この例をlifespan依存関係に変換するには、`@asynccontextmanager` と未使用の `app` パラメータを削除します。その後、この関数を[アプリケーションの依存関係](#run-a-dependency-for-the-whole-application)として登録します。

## 代替のイベント（非推奨） { #alternative-events-deprecated }

`@app.on_event("startup")` と `@app.on_event("shutdown")` デコレーターは非推奨です。2つのイベントハンドラーに分かれたセットアップとクリーンアップを1つのlifespan依存関係に移すには、セットアップを `yield` より前に、クリーンアップをその後に配置します。`FastAPI()` に `lifespan` ハンドラーを渡すと、FastAPIは非推奨のイベントハンドラーをスキップします。

## 技術詳細 { #technical-details }

アプリケーションの起動とシャットダウンは、[ASGI Lifespan Protocol](https://asgi.readthedocs.io/en/latest/specs/lifespan.html)の一部です。[Starletteのlifespanハンドラー](https://starlette.dev/lifespan/)についても詳しく読むことができます。
