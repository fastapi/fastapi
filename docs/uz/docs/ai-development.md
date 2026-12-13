# AI bilan dastur yaratiş { #develop-with-ai }

FastAPI ning Python paketi tarkibida rasmiy **agent skill** bor. Undagi körsatmalar loyihangizda örnatilgan FastAPI versiyasiga mos keladi.

## Skill ni örnatiş { #install-the-skill }

[FastAPI ni örnatgaç](tutorial/index.md#install-fastapi), loyiha katalogida [Library Skills](https://library-skills.io/use/) dasturini işga tuşiring:

```bash
uvx library-skills
```

FastAPI skill ni tanlang. Codex va aksariyat agentlar uçun `.agents/skills`, Claude Code uçun esa `.claude/skills` ni belgilang. Ikkalasini ham tanlaş mumkin.

Şundan keyin agent FastAPI kodi bilan işlaganda skill dan avtomatik foydalana oladi.

### Savollarsiz örnatiş { #install-without-prompts }

Agent yoki script orqali örnatayotganda FastAPI skill ni quyidagi buyruq bilan tanlang:

```bash
uvx library-skills install --skill fastapi --yes
```

Claude Code uçun skill `.claude/skills` katalogiga ham örnatilişi kerak bölsa, `--claude` opsiyasini qöşing:

```bash
uvx library-skills install --skill fastapi --yes --claude
```

## Ilovani sozlaş { #configure-your-app }

FastAPI vositalari ilovangizni topa olişi uçun [entrypoint](fastapi-cli.md#configure-the-app-entrypoint-in-pyproject-toml) ni `pyproject.toml` faylida körsating:

```toml
[tool.fastapi]
entrypoint = "main:app"
```

Özingizdagi modul va özgaruvçi nomini yozing. Bu yerda `main:app` yozuvi `main.py` modulidagi `app` obyektini bildiradi.

## Ilovani işga tuşiriş { #run-your-app }

Mahalliy kompyuterda dastur yaratişda [FastAPI CLI](fastapi-cli.md) dan foydalaning:

```bash
uv run fastapi dev
```

Production uçun `uv run fastapi run` buyruğini işlating.

## SDK yaratiş { #generate-an-sdk }

Frontend va API client yoziş uçun [SDK yaratiş](advanced/generate-clients.md) bölimiga qarang.

## Ilovani joylaştiriş { #deploy-your-app }

Ilovani FastAPI jamoasining rasmiy deployment platformasi — [FastAPI Cloud](deployment/fastapicloud.md) orqali joylaştiriş uçun quyidagi buyruqni bajaring:

```bash
uv run fastapi deploy
```

Ilovani boşqa cloud provider yoki öz serveringizga [qölda joylaştiriş](deployment/manually.md) ham mumkin.

## Agent pluginlari { #agent-plugins }

[Codex va Claude Code uçun FastAPI Cloud pluginlari](https://fastapicloud.com/docs/other-resources/coding-agent-plugins/) loyiha yaratiş hamda dependency bilan keladigan library skill lardan foydalaniş böyiça körsatmalarni öz içiga oladi. Ular FastAPI Cloud dan foydalanmaydigan loyihalarga ham qöl keladi.

Pluginlarda FastAPI Cloud orqali deployment, loglar va environment variable bilan işlaş ham yoritilgan.
