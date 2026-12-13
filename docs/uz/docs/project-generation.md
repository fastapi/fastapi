# Full Stack FastAPI Template { #full-stack-fastapi-template }

Template odatda oldindan sozlangan böladi, lekin uni loyihangiz talablariga moslab özgartira olasiz. Şuning uçun u yangi loyihani boşlaşga qulay. 🏁

Bu template da dastlabki sozlamalarning katta qismi, xavfsizlik, database va bir neçta API endpoint tayyor.

GitHub repository: [Full Stack FastAPI Template](https://github.com/fastapi/full-stack-fastapi-template)

## Full Stack FastAPI Template texnologiyalari va imkoniyatlari { #full-stack-fastapi-template-technology-stack-and-features }

- ⚡ Python backend API uçun [**FastAPI**](https://fastapi.tiangolo.com/uz).
  - 🧰 Python orqali SQL database bilan işlaş uçun [SQLModel](https://sqlmodel.tiangolo.com) (ORM).
  - 🔍 Data validation va sozlamalarni boşqariş uçun FastAPI foydalanadigan [Pydantic](https://pydantic.dev/docs/).
  - 💾 SQL database sifatida [PostgreSQL](https://www.postgresql.org).
- 🚀 Frontend uçun [React](https://react.dev).
  - 💃 TypeScript, hook, Vite va zamonaviy frontend stack ning boşqa qismlari.
  - 🎨 Frontend componentlari uçun [Tailwind CSS](https://tailwindcss.com) va [shadcn/ui](https://ui.shadcn.com).
  - 🤖 Avtomatik yaratiladigan frontend client.
  - 🧪 End-to-end testlar uçun [Playwright](https://playwright.dev).
  - 🦇 Qoronği rejim.
- 🐋 Dastur yaratiş va production muhitlari uçun [Docker Compose](https://www.docker.com).
- 🔒 Parollar uçun xavfsiz hashing avvaldan yoqilgan.
- 🔑 JWT (JSON Web Token) orqali authentication.
- 📫 Email orqali parolni tiklaş.
- ✅ [Pytest](https://pytest.org) bilan testlar.
- 📞 Reverse proxy va load balancer sifatida [Traefik](https://traefik.io).
- 🚢 Docker Compose orqali deployment böyiça körsatmalar, jumladan HTTPS sertifikatlarini avtomatik oliş uçun frontend Traefik proxy ni sozlaş.
- 🏭 GitHub Actions asosidagi CI (continuous integration) va CD (continuous deployment).
